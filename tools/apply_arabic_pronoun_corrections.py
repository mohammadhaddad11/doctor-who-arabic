"""Apply a reviewed correction manifest by exact cue and original file hash."""
from argparse import ArgumentParser
from collections import defaultdict
from hashlib import sha256
from pathlib import Path
import json
import os
import re
import tempfile

from audit_arabic_pronouns import MOVIE, ROOT, TIMING, production_scope, time_ms

BOM = b"\xef\xbb\xbf"
BIDI = re.compile(r"[\u061c\u200e\u200f\u202a-\u202e\u2066-\u2069]")
LINES = re.compile(rb"([^\r\n]*)(\r\n|\n|\r|$)")


def digest(data):
    return sha256(data).hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def parse(data):
    # Work with individual byte spans so separators, numbering and metadata remain verbatim.
    offset = len(BOM) if data.startswith(BOM) else 0
    data.decode("utf-8-sig", errors="strict")
    lines = [m for m in LINES.finditer(data, offset) if m.end() > m.start()]
    cues = {}
    index = 0
    last = 0
    while index < len(lines):
        if not lines[index][1].strip():
            index += 1
            continue
        header = lines[index][1]
        require(header.isdigit() and index + 2 < len(lines), f"Invalid SRT cue header at line {index + 1}")
        cue = int(header)
        timing = TIMING.fullmatch(lines[index + 1][1].decode("utf-8"))
        require(timing is not None and cue > last, f"Invalid SRT timing or order at cue {cue}")
        require(time_ms(timing[1]) < time_ms(timing[2]), f"Invalid time interval at cue {cue}")
        last = cue
        index += 2
        start = index
        while index < len(lines) and lines[index][1].strip():
            index += 1
        require(index > start, f"Empty SRT cue {cue}")
        cues[cue] = (timing.groups(), lines[start:index])
    return cues


def reviewed_bytes(original, corrections):
    cues = parse(original)
    changes = []
    seen = set()
    for item in corrections:
        number = item["cue"]
        require(number in cues and number not in seen, f"Missing or duplicate cue {number}")
        seen.add(number)
        timing, lines = cues[number]
        require(timing == (item["start"], item["end"]), f"Timestamp mismatch at cue {number}")
        before, after = item["before"].split("\n"), item["after"].split("\n")
        require([m[1].decode("utf-8") for m in lines] == before, f"Original text mismatch at cue {number}")
        require(before != after and len(before) == len(after), f"Invalid correction segmentation at cue {number}")
        for line, old, new in zip(lines, before, after, strict=True):
            require(new.strip() and "\r" not in new and "\ufeff" not in new, f"Invalid text at cue {number}")
            require(BIDI.findall(old) == BIDI.findall(new), f"BiDi marks changed at cue {number}")
            if old != new:
                changes.append((line.start(1), line.end(1), new.encode("utf-8")))
    result = original
    for start, end, replacement in sorted(changes, reverse=True):
        result = result[:start] + replacement + result[end:]
    fixed = parse(result)
    require(fixed.keys() == cues.keys(), "Cue numbering or count changed")
    require(original.startswith(BOM) == result.startswith(BOM), "Byte-order mark changed")
    require(re.findall(rb"\r\n|[\r\n]", original) == re.findall(rb"\r\n|[\r\n]", result), "Line endings changed")
    actual = set()
    for number, (timing, lines) in cues.items():
        new_timing, new_lines = fixed[number]
        require(timing == new_timing and len(lines) == len(new_lines), f"Structure changed at cue {number}")
        if [line.group() for line in lines] != [line.group() for line in new_lines]:
            actual.add(number)
    require(actual == seen, "Unexpected set of changed cues")
    return result


def atomic_write(path, data):
    fd, name = tempfile.mkstemp(prefix=path.name + ".", suffix=".tmp", dir=path.parent)
    try:
        with os.fdopen(fd, "wb") as file:
            file.write(data)
        os.replace(name, path)
    finally:
        Path(name).unlink(missing_ok=True)


def main():
    ap = ArgumentParser(description=__doc__)
    ap.add_argument("manifest", type=Path)
    modes = ap.add_mutually_exclusive_group(required=True)
    modes.add_argument("--stage", action="store_true", help="back up original bytes and stage reviewed output")
    modes.add_argument("--apply", action="store_true", help="apply a previously staged batch")
    modes.add_argument("--verify", action="store_true", help="verify production against the original and manifest")
    args = ap.parse_args()
    manifest = json.loads(args.manifest.read_text(encoding="utf-8-sig"))
    backup_root = ROOT / ".recovery-backups" / manifest["backupId"]
    require(backup_root.parent == ROOT / ".recovery-backups" and backup_root.resolve() == backup_root,
            "Unsafe backup directory")
    scope = {ep: file for ep, file, _ in production_scope({item["episodeId"] for item in manifest["approved"]})}
    movie_cues = {}
    if any(item["episodeId"] == MOVIE for item in manifest["approved"]):
        reference = manifest["movieReference"]
        reference_file = ROOT / reference["file"]
        require(reference_file.resolve().is_relative_to(ROOT) and
                digest(reference_file.read_bytes()) == reference["sha256"], "Movie exact English evidence changed")
        evidence = json.loads(reference_file.read_text(encoding="utf-8"))
        require(evidence["source"] == reference["source"] and evidence["track"] == reference["track"] and
                evidence["codec"] == "S_TEXT/UTF8" and evidence["language"] == "en",
                "Movie evidence source or track changed")
        movie_cues = {row["cue"]: row for row in evidence["cues"]}
    groups = defaultdict(list)
    for item in manifest["approved"]:
        require(item["decision"] == "approved" and scope.get(item["episodeId"]) == item["file"],
                f"Unapproved or out-of-scope finding {item['id']}")
        if item["episodeId"] == MOVIE:
            exact = movie_cues.get(item["cue"])
            require(exact and abs(exact["startMs"] - time_ms(item["start"])) <= 10 and
                    abs(exact["endMs"] - time_ms(item["end"])) <= 10,
                    f"Exact movie evidence does not match {item['id']}")
        groups[item["file"]].append(item)
    for name, expected in manifest["mappingHashes"].items():
        require(digest((ROOT / name).read_bytes()) == expected, f"Mapping changed: {name}")
    plans = []
    for file, items in sorted(groups.items()):
        dest = ROOT / file
        backup = backup_root / "original" / file
        stage = backup_root / "staged" / file
        current = dest.read_bytes()
        original = current if args.stage else backup.read_bytes()
        require(dest.resolve() == dest and digest(original) == manifest["originalHashes"][file],
                f"Original file or path mismatch: {file}")
        result = reviewed_bytes(original, items)
        if args.verify:
            require(current == result, f"Production differs from approved correction bytes: {file}")
        elif args.apply:
            require(current == original and stage.read_bytes() == result, f"Staged or production bytes changed: {file}")
        plans.append((dest, backup, stage, original, result, len(items)))
    if args.stage:
        backup_root.mkdir()
        for _, backup, stage, original, result, _ in plans:
            backup.parent.mkdir(parents=True, exist_ok=True)
            stage.parent.mkdir(parents=True, exist_ok=True)
            backup.write_bytes(original)
            stage.write_bytes(result)
    if args.apply:
        written = []
        try:
            for dest, _, _, original, result, _ in plans:
                require(dest.read_bytes() == original, f"Production changed since preflight: {dest}")
                atomic_write(dest, result)
                written.append((dest, original, result))
            for dest, _, _, _, result, _ in plans:
                require(dest.read_bytes() == result, f"Verification failed after writing: {dest}")
        except Exception:
            for dest, original, result in reversed(written):
                if dest.read_bytes() == result:
                    atomic_write(dest, original)
            raise
    print(json.dumps({"files": len(plans), "cues": sum(item[-1] for item in plans),
                      "backup": str(backup_root),
                      "results": {dest.relative_to(ROOT).as_posix(): digest(result)
                                  for dest, _, _, _, result, _ in plans}}, indent=2))


if __name__ == "__main__":
    main()
