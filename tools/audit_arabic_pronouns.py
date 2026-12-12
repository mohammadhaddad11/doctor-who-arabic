"""Local bilingual cue screening and compact, resumable review batches."""
from argparse import ArgumentParser
from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict
from dataclasses import dataclass
from difflib import SequenceMatcher
from hashlib import sha256
from html.parser import HTMLParser
from pathlib import Path
from random import Random
import json
import re
import subprocess
import time
import unicodedata

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / ".subtitle-audit-cache/pronoun-hybrid"
REPORT = ROOT / "audit/arabic-pronoun-audit.json"
MOVIE = "doctor-who-movie-1996"
TIMING = re.compile(r"(\d\d:\d\d:\d\d[,.]\d\d\d)\s*-->\s*(\d\d:\d\d:\d\d[,.]\d\d\d)")
AR_WORD = re.compile(r"[ء-ي]+")
EN_WORD = re.compile(r"[a-z0-9]+")
GENDERS = {
    "f": "ROSE|JACKIE|JABE|CASSANDRA|RAFFALO|GWYNETH|HARRIET|MARGARET|SATO|TOSHIKO|NANCY|LYNDA|SARAH|SARAH JANE|MICHELLE|REINETTE|MADAME DE POMPADOUR|ADEOLA|YVONNE|CHLOE|TRISH|DONNA|SYLVIA|NAN|GRACE|MIRANDA|CURTIS|GWINNET|JENNIFER|SALLY|SUKI|CATHICA|SHAREEN|RITA-ANNE|MARY|ISOBEL|DITA|IDA|CHAN THO|VALERIE|URSULA|LOUISE|ANGELICA|QUEEN VICTORIA",
    "m": "DOCTOR|MICKEY|RICKY|STEWARD|DICKENS|SNEED|REDPATH|GANESH|GREEN|ASQUITH|CHARLES|ADAM|JACK|CLIVE|PETE|VAN STATTEN|HENRY|ELTON|KENNY|FINCH|LUMIC|ALT PETE|JOHN LUMIC|TOBY|DANNY|JEFFERSON|ZACH|LANCE|GEOFF|MASTER|BRUCE|LEE|CHANG LEE|GARETH|PETE TYLER|CAPTAIN JACK|MOXX",
}
GENDER = {label.upper(): gender for gender, labels in GENDERS.items() for label in labels.split("|")}
AR_NAMES = dict(zip(
    "doctor rose jackie mickey ricky cassandra gwyneth dickens harriet ganesh nancy jack donna grace lee master jabe raffalo".split(),
    "دكتور روز جاكي ميكي ريكي كاسندرا غوينيث ديكنز هارييت غانيش نانسي جاك دونا غريس لي ماستر جيب ريفالو".split(),
))
POSSESSIVE = re.compile(r"^(?:[وفب]?(?:ل|من|مع|على|إلى|عن|عند|حول|بعد|قبل|دون|كأن|إن|أن)?)(?:كم|كن|كما|هما|هم|هن|ها|ني|ك)$")
ADJECTIVES = re.compile(r"^(?:[وفل])?(?:(?:م[تسن]?[ء-ي]{3,})|[ء-ي]ا[ء-ي]{2,3}|[ء-ي]{2}ي[ء-ي]{1,2}|أ[ء-ي]{3,4})(?:ة|ان|ين|ون)?$")
FEM_VERB = re.compile(r"^[ت][ء-ي]{2,}(?:ين|ي)$")
PLURAL_VERB = re.compile(r"^[تبي][ء-ي]{2,}(?:ون|ن|وا)$")
DUAL_VERB = re.compile(r"^[تي][ء-ي]{2,}(?:ان|ا)$")
COMMAND = re.compile(r"^(?:[وف])?(?:[اأإ][ء-ي]{2,}|(?:دع|عد|قل|خذ|ضع|قف|نم|قم|هيا|كف|ابق|تعال|صه)[ء-ي]{0,4})$")
EN_FIRST = re.compile(r"\bi\s+(?:am|m|was|feel|look|seem|got|have|can|need|want)|\b(?:im|ive|id|myself)\b")
EN_SECOND = re.compile(r"\b(?:you|your|yours|yourself|yourselves|youve|youre|youll|youd|ya)\b")
EN_THIRD = re.compile(r"\b(?:he|she|her|him|hers|his|hes|shes|himself|herself)\b")
EN_NUMBER = re.compile(r"\b(?:both|either|neither|two|twice|three|pair|yourselves|all of you|you lot)\b")
EN_COMMAND = re.compile(r"^(?:please\s+)?(?:look|go|come|take|get|give|let|wait|keep|run|hold|stay|stop|tell|leave|stand|step|turn|listen|move|open|close|help|follow|hurry|find|put|watch|bring|try|make|say|do|dont|remember|show|sit|shut|walk|send|ask|be|excuse|trust)\b")


@dataclass(frozen=True)
class Cue:
    number: int
    start: str
    end: str
    text: str

    @property
    def millis(self):
        return time_ms(self.start), time_ms(self.end)


def time_ms(value):
    hours, minutes, seconds, millis = map(int, re.split("[:,.]", value))
    return ((hours * 60 + minutes) * 60 + seconds) * 1000 + millis


def read_srt(file):
    if not file.is_file():
        return []
    cues = []
    for block in re.split(r"\n[ \t]*\n", file.read_text(encoding="utf-8-sig").strip()):
        lines = block.splitlines()
        if len(lines) < 3 or not lines[0].strip().isdigit() or not (timing := TIMING.match(lines[1])):
            raise ValueError(f"Invalid subtitle block in {file}: {lines[:2]}")
        cues.append(Cue(int(lines[0]), *timing.groups(), "\n".join(lines[2:])))
    if any(a.number >= b.number or a.millis[0] > b.millis[0] for a, b in zip(cues, cues[1:])):
        raise ValueError(f"Non-sequential cue numbers or start times in {file}")
    return cues


def read_json(path, default):
    return json.loads(path.read_text(encoding="utf-8-sig")) if path.is_file() else default


def write_json(path, value, *, compact=True):
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(".tmp")
    temp.write_text(json.dumps(value, ensure_ascii=False, separators=(",", ":") if compact else None,
                               indent=None if compact else 2) + "\n", encoding="utf-8", newline="\n")
    temp.replace(path)


def fingerprint(path):
    return sha256(path.read_bytes()).hexdigest() if path.is_file() else None


def production_scope(selected=None):
    # Use the same episode inventory and movie mapping as the application.
    js = """const lib = require('./contentLibrary').createContentLibrary({});
const ids = require('./episodeData');
console.log(JSON.stringify({ids, movie: lib.getMovieById('doctor-who-movie-1996').arabicImprovedSubtitle}));"""
    data = json.loads(subprocess.check_output(["node", "-e", js], cwd=ROOT, encoding="utf-8"))
    mapping = read_json(ROOT / "arabicImprovedSubtitles.json", {})
    for episode in data["ids"]:
        key = f"S{episode['season']:02}E{episode['episode']:02}"
        if (selected and key not in selected) or (not selected and episode["season"] not in (1, 2)):
            continue
        filename = mapping.get(key)
        if isinstance(filename, dict):
            filename = filename.get("filename")
        english = f".subtitle-audit-cache/english/{episode['subtitleUrl'].split('/')[-1]}"
        yield key, f"ar-improved/{Path(filename).name}" if filename else None, english
    if not selected or MOVIE in selected:
        yield MOVIE, f"movie-subtitles/{Path(data['movie']).name}", (
            ".subtitle-audit-cache/pronoun-hybrid/references/movie-alternate.en.srt"
        )


def clean(text):
    return re.sub(r"<[^>]+>|[\u200e\u200f\u202a-\u202e]", "", text)


def english(text):
    text = re.sub(r"\[[^\]]*\]|\([^)]*\)", " ", clean(text))
    text = re.sub(r"^\s*[A-Z][A-Z .'-]+:\s*", "", text, flags=re.M)
    return EN_WORD.findall(re.sub(r"[’‘']", "", text.lower()))


def arabic(text):
    return "".join(char for char in clean(text) if unicodedata.category(char) != "Mn").translate(
        str.maketrans("أإآى٠١٢٣٤٥٦٧٨٩", "اااي0123456789")
    )


def fingerprint_word(word):
    value = 2166136261
    for char in word:
        value = ((value ^ ord(char)) * 16777619) & 0xffffffff
    return value


class TranscriptHTML(HTMLParser):
    def __init__(self):
        super().__init__()
        self.chunks = []

    def handle_starttag(self, tag, attrs):
        if tag in {"br", "p", "div", "tr"}:
            self.chunks.append("\n")

    def handle_data(self, data):
        self.chunks.append(data)


def import_transcript(episode, path, url):
    contents = Path(path).read_bytes()
    try:
        text = contents.decode("utf-8-sig")
    except UnicodeDecodeError:
        text = contents.decode("cp1252", errors="replace")
    if re.search(r"<html[ >]", text, re.I):
        html = TranscriptHTML()
        html.feed(text)
        text = "".join(html.chunks)
    row_pattern = re.compile(r"^([A-Z][A-Z0-9 .'/&-]{0,43}?)(?:\s*(?:\([^)]*\)|\[[^\]]*\]))*\s*:\s*(.*)$")
    rows = []
    scene, previous_line = 0, -1
    lines = text.splitlines()
    for offset, value in enumerate(lines):
        numbered = re.match(r"^L(\d+): ?(.*)$", value)
        line = int(numbered[1]) if numbered else offset
        content = numbered[2] if numbered else value.strip()
        if line > previous_line + 1:
            scene += 1
        previous_line = line
        label = row_pattern.match(content)
        if label:
            content = label[2]
            spoken = re.split(r"\[[A-Z][^\]]*\]", content, maxsplit=1)[0]
            words = [fingerprint_word(word) for word in english(spoken)]
            if words:
                rows.append([line, label[1].strip(), scene, words])
        if re.search(r"\[[A-Z][^\]]{2,}\]", content):
            scene += 1
    if not rows:
        raise ValueError(f"No speaker-labelled dialogue in {path}")
    write_json(CACHE / "references" / f"{episode}.json", {
        "source": url, "totalLines": len(lines), "linesRetrieved": len(lines), "rows": rows,
    })


def speaker_segments(text):
    return [segment.strip() for segment in re.split(r"(?:^|\n)\s*[-–—]\s*", text) if segment.strip()]


def lexical_anchors(ar_text, words):
    normalized = arabic(ar_text)
    arabic_words = set(AR_WORD.findall(normalized))
    names = {name for name, transliteration in AR_NAMES.items() if arabic(transliteration) in arabic_words}
    # 'Lee' is Arabic لي and so cannot be used as an Arabic lexical anchor.
    names.discard("lee")
    numbers = set(re.findall(r"\d+", normalized))
    return (names | numbers).intersection(words)


def english_links(ar_cues, en_cues, movie, anchor_pairs):
    exact = defaultdict(list)
    for index, cue in enumerate(en_cues):
        exact[cue.millis].append(index)
    starts = [cue.millis[0] for cue in en_cues]
    words = [set(english(cue.text)) for cue in en_cues]
    anchors = sorted((time_ms(a), time_ms(b)) for a, b in anchor_pairs)
    for cue in ar_cues:
        start, end = cue.millis
        if exact[start, end] and not movie:
            yield exact[start, end], "exact_time"
            continue
        if anchors:
            pos = bisect_left(anchors, (start,))
            left, right = anchors[max(0, pos - 1)], anchors[min(pos, len(anchors) - 1)]
            offset = left[1] - left[0]
            if left != right:
                fraction = (start - left[0]) / (right[0] - left[0])
                offset += fraction * ((right[1] - right[0]) - offset)
            start, end = round(start + offset), round(end + offset)
        # Use a bounded timing search, with names and numerals as independent lexical corroboration.
        nearby = range(bisect_left(starts, start - 12000), bisect_right(starts, end + 9000))
        scored = []
        for index in nearby:
            en_start, en_end = en_cues[index].millis
            overlap = max(0, min(end, en_end) - max(start, en_start))
            midpoint_error = abs(start + end - en_start - en_end) / 2000
            lexical = len(lexical_anchors(cue.text, words[index]))
            if overlap or lexical:
                scored.append((2 * lexical + overlap / max(1, end - start) - 0.25 * midpoint_error,
                               index, lexical))
        if not scored:
            yield [], "unmatched"
            continue
        _, index, lexical = max(scored)
        yield [index], "alternate_lexical" if movie and lexical else (
            "alternate_time" if movie else "approximate_time"
        )


def transcript_links(en_cues, transcript):
    turns = transcript.get("rows", [])
    if not turns:
        return [[] for _ in en_cues]
    tokens = []
    positions = defaultdict(list)
    exact = defaultdict(list)
    owners = []
    for turn_index, (_, _, _, words) in enumerate(turns):
        start = len(tokens)
        tokens.extend(words)
        owners.extend([turn_index] * len(words))
        exact[tuple(words)].append(start)
        for offset, token in enumerate(words):
            positions[token].append(start + offset)
    parts = [(cue_idx, [fingerprint_word(word) for word in english(part)])
             for cue_idx, cue in enumerate(en_cues) for part in speaker_segments(cue.text)]
    options = []
    for _, words in parts:
        if not words:
            options.append([])
            continue
        possible = Counter()
        for offset, word in enumerate(words):
            for position in positions[word]:
                if position >= offset:
                    possible[position - offset] += 1
        for start in exact[tuple(words)]:
            possible[start] += len(words)
        hits = []
        for start, shared in possible.most_common(100):
            stop = start + len(words)
            block = tokens[start:stop]
            if not block or (len(words) > 3 and shared < 2):
                continue
            scene_start = turns[owners[start]][2]
            scene_end = turns[owners[min(stop, len(tokens)) - 1]][2]
            base = 1.0 if block == words else SequenceMatcher(None, words, block, autojunk=False).ratio()
            if 3 <= len(words) <= 40 and 0.36 <= base < 1:
                for length in (len(words) - 1, len(words) + 1):
                    alt = SequenceMatcher(None, words, tokens[start:start + length], autojunk=False).ratio()
                    if alt > base:
                        base, stop = alt, start + length
            score = base - (0.17 if scene_start != scene_end else 0)
            if score >= (0.59 if len(words) >= 4 else 0.85):
                hits.append((score, start, min(stop, len(tokens))))
        options.append(sorted(hits, reverse=True))
    # Anchor distinctive dialogue, then resolve short repeats only close to surrounding anchors.
    anchors = []
    last = -1
    for index, hits in enumerate(options):
        if hits and len(parts[index][1]) >= 5:
            score, start, _ = hits[0]
            if score >= 0.85 and (len(hits) == 1 or score - hits[1][0] >= 0.10) and start > last - 15:
                anchors.append((index, start))
                last = start
    results = [[] for _ in en_cues]
    for index, hits in enumerate(options):
        cue_index, words = parts[index]
        if not words or not hits:
            continue
        pos = bisect_left(anchors, (index, -1))
        before = anchors[pos - 1] if pos else None
        after = anchors[pos] if pos < len(anchors) else None
        if before and after:
            predicted = before[1] + (after[1] - before[1]) * (index - before[0]) / (after[0] - before[0])
        elif before:
            predicted = before[1] + (index - before[0]) * 8
        elif after:
            predicted = after[1] - (after[0] - index) * 8
        else:
            predicted = index / max(1, len(parts)) * len(tokens)
        support = min([abs(index - item[0]) for item in (before, after) if item] or [999])
        ranked = sorted(((score - min(0.5, abs(start - predicted) / 170), score, start, stop)
                         for score, start, stop in hits), reverse=True)
        weighted, score, start, stop = ranked[0]
        if weighted < 0.50 or abs(start - predicted) > max(66, support * 12) and score < 0.98:
            continue
        margin = weighted - ranked[1][0] if len(ranked) > 1 else 1
        confidence = "high" if score >= 0.90 and margin >= 0.075 and len(words) >= 4 and support <= 16 else (
            "medium" if score >= 0.76 and margin >= 0.022 and support <= 18 else "low"
        )
        labels = list(dict.fromkeys(turns[owner][1] for owner in owners[start:stop]))
        if len(labels) > 1 and len(words) < 5:
            confidence = "low"
        line, _, scene, _ = turns[owners[start]]
        results[cue_index].append({"speakers": labels, "confidence": confidence, "line": line,
                                   "scene": scene, "match": round(score, 3)})
    return results


def cue_features(ar_text, en_text, labels):
    normalized = arabic(ar_text)
    raw = clean(ar_text)
    words = AR_WORD.findall(normalized)
    eng = " ".join(english(en_text))
    first = bool(EN_FIRST.search(eng) or re.search(r"\b(?:انا|انني|لست|كنت|كنا)\b", normalized))
    second = bool(EN_SECOND.search(eng) or re.search(r"\b(?:انت|انك|انتما|انتم|لكنكم)\b", normalized))
    third = bool(EN_THIRD.search(eng))
    number = bool(EN_NUMBER.search(eng))
    feminine = [word for word in words if FEM_VERB.match(word)]
    dual = [word for word in words if DUAL_VERB.match(word) or re.match(r"\w{3,}(?:هما|كما)$", word)]
    plural = [word for word in words if PLURAL_VERB.match(word) or word.endswith(("كم", "هم", "ون"))]
    clauses = re.split(r"[!؟?،.:\n]|\s+[وف](?=[اأإ]|دع|قل|خذ|ضع|تعال)", normalized)
    commands = any(COMMAND.match(tokens[0]) for clause in clauses
                   if (tokens := AR_WORD.findall(clause)))
    en_clauses = re.split(r"[,;:.!?\n]|(?:^|\s)[-–—]\s*", en_text)
    en_command = any(EN_COMMAND.match(" ".join(english(part))) or english(part) == ["faster"]
                     for part in en_clauses)
    feminine_imperative = any(COMMAND.match(word) and word.endswith("ي") for word in words)
    adjective = [word for word in words if ADJECTIVES.match(word) and not word.startswith("ال")]
    possessive = bool(any(POSSESSIVE.match(word) or len(word) >= 3 and
                         word.endswith(("ك", "ها", "هم", "هما", "كما", "كم")) for word in words))
    gendered = bool(re.search(r"\b(?:يا |السيد[ة]? |السيد[ة]?$|سيد[تكهيم]{1,3}\b|آنسة|امراة|رجل|فتاة|طفلة|فتى|صبي|ابنة|زوجة|زوج|اخت|اخ|اختي|اخي|امك|ابوك|حبيب[ةتيك])",
                              normalized) or re.search(r"\b(?:lady|woman|women|man|men|boy|girl|sir|miss|mrs|madam|mother|father|daughter|son|wife|husband)\b", eng))
    explicit_diacritic = bool(re.search(r"ت[َِ](?![ء-ي])|ك[َِ](?![ء-ي])", raw))
    multi = len(speaker_segments(ar_text)) > 1 or len(labels) > 1 or len(speaker_segments(en_text)) > 1
    person_marker = first or second or third or en_command or commands
    reasons = {}
    if first and (adjective or len(words) <= 3):
        reasons["first_person_predicate"] = 3
    if re.search(r"\b(?:sorry|apologies|my apologies|excuse me)\b", eng):
        reasons["speaker_repair_or_apology"] = 3
    if second and (feminine or adjective or possessive or len(words) <= 7):
        reasons["second_person_agreement"] = 3
    if (commands and (second or en_command or len(words) <= 5 or "!" in raw)) or en_command or (
            feminine_imperative and second):
        reasons["imperative"] = 3
    if re.search(r"(?:^|\n|[.!؟،]\s*)لا\s+ت[ء-ي]{3,}", normalized) and "يا " in normalized:
        reasons["negative_address_form"] = 3
    if second and re.search(r"\b(?:الا|هل|لماذا|كيف|ماذا|اين)\s+ت[ء-ي]{2,}", normalized):
        reasons["interrogative_agreement"] = 3
    if re.search(r"\b(?:كنا|لسنا|اننا|نحن)\s+[ء-ي]{3,}(?:ين|ون)\b", normalized):
        reasons["first_person_plural_predicate"] = 3
    if re.search(r"(?:^|[،.!؟]\s*)(?:ان|اذا|لو|حين)\s+[ء-ي]{2,}نا(?:ها|ه|هم)\b", normalized) or (
            re.search(r"\b(?:if|when|once)\b", eng) and possessive and re.search(r"\w+نا(?:ها|ه|هم)\b", normalized)):
        reasons["conditional_person"] = 3
    if first and any(word.startswith("م") for word in adjective):
        reasons["participle_or_adjective"] = 2
    if third and (possessive or adjective or len(words) <= 7 or
                  re.search(r"\b(?:هو|هي|انها|انه|كانت|كان)\b", normalized)):
        reasons["third_person_reference"] = 3
    if possessive and person_marker:
        reasons["person_suffix"] = 1
    if explicit_diacritic:
        reasons["explicit_gender_diacritic"] = 4
    if number or (person_marker and (plural or dual)) or (plural and dual):
        reasons["number_agreement"] = 3 if number or plural and dual else 2
    if gendered and (person_marker or possessive or len(words) <= 7):
        reasons["gendered_title_or_noun"] = 2
    if multi and (person_marker or reasons):
        reasons["multiple_speakers"] = 2
    if first and second and len(words) > 3:
        reasons["change_of_person"] = 2
    speaker_gender = GENDER.get(labels[0]) if len(labels) == 1 else None
    # Only anchored predicates after أنا/لست/كنت are used as explicit speaker evidence.
    predicate = re.search(r"\b(?:انا|لست|كنت)\s+(?:جدا\s+)?([ء-ي]+)", normalized)
    if speaker_gender and predicate and ADJECTIVES.match(predicate[1]):
        apparent = "f" if predicate[1].endswith("ة") else "m"
        if apparent != speaker_gender:
            reasons["speaker_predicate_conflict"] = 4
    en_patient = re.search(r"\b(?:he|she)\s+(?:is|was)|\b(?:hes|shes)\b", eng)
    ar_patients = re.findall(r"\b(انها|انه|كان|كانت|هي|هو)\b", normalized)
    if en_patient and len(ar_patients) == 1:
        if en_patient[0].startswith("sh") != (ar_patients[0] in ("انها", "كانت", "هي")):
            reasons["english_third_person_conflict"] = 4
    vocative = re.search(r"(?:[,!?]\s*|\b(?:hey|oh|listen)\s+)([A-Z][a-zA-Z]+)(?=[,!?]|$)", en_text)
    target = vocative[1].upper() if vocative and vocative[1].upper() in GENDER else None
    ar_vocative = re.search(r"\bيا\s+([ء-ي]+)", normalized)
    if ar_vocative:
        for name, transliteration in AR_NAMES.items():
            if name != "lee" and arabic(transliteration) == ar_vocative[1] and name.upper() in GENDER:
                target = name.upper()
                break
    if target and GENDER[target] == "m" and (feminine or feminine_imperative):
        reasons["named_addressee_conflict"] = 4
    if target and GENDER[target] == "f" and en_command and commands and not feminine_imperative:
        reasons["named_addressee_conflict"] = 3
    return {
        "reasons": reasons, "addressee": target, "feminine": bool(feminine or feminine_imperative),
        "address_sensitive": second or en_command, "dual": bool(dual), "plural": bool(plural),
    }


def scan_episode(key, file, english_path, config):
    ar_cues, en_cues = read_srt(ROOT / file), read_srt(ROOT / english_path)
    transcript_path = CACHE / "references" / f"{key}.json"
    transcript = read_json(transcript_path, {})
    anchors = config.get("movieTimeAnchors", []) if key == MOVIE else []
    links = list(english_links(ar_cues, en_cues, key == MOVIE, anchors))
    transcript_matches = transcript_links(en_cues, transcript)
    rows, features = [], []
    repeated = defaultdict(list)
    for idx, cue in enumerate(ar_cues):
        indices, basis = links[idx]
        en_text = "\n".join(en_cues[index].text for index in indices)
        matches = [match for index in indices for match in transcript_matches[index]]
        labels = list(dict.fromkeys(label for match in matches for label in match["speakers"]))
        feature = cue_features(cue.text, en_text, labels)
        features.append(feature)
        reasons = feature["reasons"]
        if reasons and (not matches or all(match["confidence"] == "low" for match in matches)):
            reasons["uncertain_transcript"] = 1
        if len(arabic(cue.text).split()) >= 3:
            repeated[" ".join(AR_WORD.findall(arabic(cue.text)))].append(idx)
        rows.append({"cue": cue.number, "start": cue.start, "end": cue.end, "ar": cue.text, "en": en_text,
                     "englishCueIds": [en_cues[index].number for index in indices], "englishBasis": basis,
                     "transcript": matches, "speakers": labels, "probableAddressee": feature["addressee"],
                     "reasons": reasons})
    for idx, row in enumerate(rows):
        previous = features[idx - 1] if idx else None
        now = features[idx]
        if previous and previous["address_sensitive"] and now["address_sensitive"]:
            a, b = rows[idx-1], row
            same_speaker = len(a["speakers"]) == 1 and a["speakers"] == b["speakers"]
            same_scene = a["transcript"] and b["transcript"] and a["transcript"][-1]["scene"] == b["transcript"][0]["scene"]
            if same_speaker and same_scene and previous["feminine"] != now["feminine"]:
                row["reasons"]["adjacent_address_form_change"] = 2
            if same_speaker and same_scene and previous["dual"] and now["plural"]:
                row["reasons"]["adjacent_number_form_change"] = 2
    for group in repeated.values():
        if len(group) > 1 and group[-1] - group[0] >= max(30, len(rows) // 6):
            if any(sum(rows[idx]["reasons"].values()) >= 3 for idx in group):
                for idx in group:
                    rows[idx]["reasons"]["distant_repeated_dialogue"] = 2
    for row in rows:
        row["score"] = sum(row["reasons"].values())
        row["risk"] = "high" if row["score"] >= 8 else ("medium" if row["score"] >= 5 else (
            "low" if row["score"] >= 3 else "unflagged"
        ))
    return {"file": file, "englishFile": english_path, "transcriptSource": transcript.get("source"),
            "transcriptSourceLines": [transcript.get("linesRetrieved"), transcript.get("totalLines")],
            "cast": {label: GENDER.get(label) for label in sorted({turn[1] for turn in transcript.get("rows", [])})},
            "rows": rows}


def candidate_windows(rows, indices, radius):
    ranges = []
    for index in sorted(indices):
        start, stop = max(0, index - radius), min(len(rows), index + radius + 1)
        if ranges and start <= ranges[-1][1]:
            ranges[-1] = ranges[-1][0], max(ranges[-1][1], stop)
        else:
            ranges.append((start, stop))
    return ranges


def sample_indices(rows, seen, seed, count):
    strata = defaultdict(list)
    for idx, row in enumerate(rows):
        if row["cue"] in seen or row["risk"] not in ("unflagged", "low"):
            continue
        category = max(row["reasons"], key=row["reasons"].get, default="no_signal")
        strata[row["risk"], category].append(idx)
    rng = Random(seed)
    for members in strata.values():
        rng.shuffle(members)
    tiers = defaultdict(list)
    for stratum, members in sorted(strata.items()):
        tiers[stratum[0]].append(members)
    picks = {}
    for tier, groups in tiers.items():
        rng.shuffle(groups)
        picks[tier] = [group[offset] for offset in range(count) for group in groups
                       if len(group) > offset]
    return [picks[tier][offset] for offset in range(count)
            for tier in ("unflagged", "low")
            if tier in picks and len(picks[tier]) > offset][:count]


def audit_key(episode, file, cue):
    return f"{episode}|{file}|{cue}"


def report_covered(report):
    covered = defaultdict(set)
    episodes = {ep["episodeId"]: ep for ep in report["episodes"]}
    for episode, ep in episodes.items():
        for track in ep["tracks"]:
            key = episode, track["file"]
            if track["contextualCoverage"] in ("complete", "entire timeline with alternate English reference"):
                covered[key].update(range(1, track["inventoryCues"] + 1))
            for start, end in track.get("contextuallyReviewedCueRanges", []):
                covered[key].update(range(start, end + 1))
            covered[key].update(control["cue"] for control in track.get("documentedControls", []))
    for finding in report["findings"]:
        covered[finding["episodeId"], finding["subtitleFile"]].add(finding["cue"])
    return covered


def review_packet(episode, data, chosen, radius):
    rows = data["rows"]
    selected = set(chosen)
    for start, stop in candidate_windows(rows, selected, radius):
        dialogue = []
        for index in range(start, stop):
            row = rows[index]
            brief = {"cue": row["cue"], "at": row["start"], "ar": row["ar"], "en": row["en"]}
            if row["transcript"]:
                brief["speakerEvidence"] = [[match["speakers"], match["confidence"], match["line"]]
                                            for match in row["transcript"]]
            if row["probableAddressee"]:
                brief["probableAddressee"] = row["probableAddressee"]
            if index in selected:
                brief.update({"risk": row["risk"], "reasons": list(row["reasons"]),
                              "englishBasis": row["englishBasis"]})
            dialogue.append(brief)
        yield {"episode": episode, "file": data["file"], "source": data["transcriptSource"],
               "targets": [rows[index]["cue"] for index in sorted(selected) if start <= index < stop],
               "dialogue": dialogue}


FIRST_PREDICATES = {
    "sorry": "اسف نادم متاسف", "right": "محق مصيب",
    "wrong": "مخطئ", "ready": "مستعد جاهز", "scared": "خائف مرعوب مذعور",
    "afraid": "خائف مرعوب", "sure": "متاكد واثق موقن", "certain": "متاكد واثق",
    "glad": "سعيد مسرور", "happy": "سعيد مسرور", "pleased": "سعيد مسرور",
    "worried": "قلق خائف", "lost": "تائه ضائع", "alone": "وحيد", "tired": "متعب منهك",
    "busy": "مشغول", "fine": "سليم", "stupid": "غبي احمق", "mad": "مجنون",
    "crazy": "مجنون", "dead": "ميت", "alive": "حي", "late": "متاخر",
    "human": "بشري", "responsible": "مسؤول", "trapped": "عالق محاصر محتجز",
    "lucky": "محظوظ", "angry": "غاضب", "confused": "مرتبك", "innocent": "بريء",
    "surprised": "متفاجئ مندهش", "going": "ذاهب راحل", "finished": "منته",
    "beautiful": "جميل", "special": "مميز", "strong": "قوي", "clever": "ذكي", "frightened": "خائف",
    "off": "ذاهب راحل مغادر", "certainly": "متاكد", "annoyed": "منزعج",
    "dressed": "مرتد", "excited": "متحمس متشوق", "leaving": "ذاهب راحل مغادر",
}
PRIORITY_GENDER = GENDER | dict.fromkeys(
    "TOMMY EDDIE FINCH PARSONS MAGPIE BISHOP ADAM EDGAR ROBERT LOUIS VICTOR SKINNER LUMIC KEL".split(), "m"
) | dict.fromkeys("RITA GODDARD VICTORIA SCOOTI URSULA CROSBIE LOUISE".split(), "f") | {"YOUNG REINETTE":"f"}
PRIORITY_GENDER.update(dict.fromkeys(
    "LEO CLIVE STOKER MORGENSTERN SHAKESPEARE WIGGINS BURBAGE KEMPE LYNLEY STREETE PA BOE MILO BRANNIGAN LASZLO SOLOMON SOLOMAN FRANK DIAGORAS BALTAZAR".split(), "m"))
PRIORITY_GENDER.update(dict.fromkeys(
    "MARTHA TISH ANNALISE FLORENCE FRANCINE LILITH DOLLY BLOODTIDE DOOMFINGER ELIZABETH SALLY MA HAME CHEEN VALERIE ALICE MAY MYRNA TALLULAH LOIS QUEEN".split(), "f"))
COMMAND_PAIRS = "اذهب اخرج ادخل اركض انظر انتظر اسمع استمع توقف اترك ابتعد عد خذ قل اعط اخبر تعال ابق احذر احضر اجلس قف انزل اصعد اسرع تابع احترس انصت اجب اضغط ارفع اغلق افتح تراجع تحرك تمسك سامح اعتن اهدأ كف دع اقترب اسمح تحمل اقبل اقبل اتبع".split()
ADDRESS_FORMS = {form: gender for stem in COMMAND_PAIRS
                 for form, gender in ((stem, "m"), (stem + "ي", "f"))}
ADDRESS_FORMS.update(dict.fromkeys("تعالي ابقي اخبري اعطي خذي عودي قولي اعتني اصغي اهدئي كفي دعي".split(), "f"))


def reliable_speakers(row):
    return [match["speakers"][0] if len(match["speakers"]) == 1 and match["confidence"] != "low" else None
            for match in row["transcript"]]


def addressed_character(ar_part, en_part):
    vocative = re.search(r"\bيا\s+[\"«]?\s*([ء-ي]+)", arabic(ar_part))
    transliterations = {"تومي":"TOMMY","التون":"ELTON","كلوي":"CHLOE","مارغريت":"MARGARET",
                        "هارييت":"HARRIET","رينيت":"REINETTE","جاكي":"JACKIE","ماغباي":"MAGPIE",
                        "ميكي":"MICKEY","روز":"ROSE","دونا":"DONNA","كيرتس":"CURTIS",
                        "سارة":"SARAH","لوك":"LUKE","نانسي":"NANCY","تشارلز":"DICKENS","ادي":"ADEOLA",
                        "مارثا":"MARTHA","ويليام":"SHAKESPEARE","شكسبير":"SHAKESPEARE","فرانسين":"FRANCINE",
                        "تيش":"TISH","فلورنس":"FLORENCE","ستوكر":"STOKER","موروغنسترن":"MORGENSTERN",
                        "برانيغان":"BRANNIGAN","فاليري":"VALERIE","تشين":"CHEEN","ميلو":"MILO",
                        "تالولا":"TALLULAH","تالولاه":"TALLULAH","لاسلو":"LASZLO","لازلو":"LASZLO",
                        "سولومون":"SOLOMON","فرانك":"FRANK","دياغوراس":"DIAGORAS","بالتازار":"BALTAZAR"}
    if vocative and vocative[1] in transliterations:
        return transliterations[vocative[1]]
    title = re.search(r"\b(?:ma['’]?am|miss|sir|madam|mademoiselle)\s*(?:[,!?]|$)", en_part, re.I)
    if title:
        label = title[0].strip(",!? ").upper()
        if label not in PRIORITY_GENDER:
            return "SIR" if label == "SIR" else "MADAM"
    return cue_features(ar_part, en_part, [])["addressee"]


def contradiction_rank(episode, rows, prior_errors):
    """Rank existing candidates without changing the broad screening rules."""
    for index, row in enumerate(rows):
        signals = []
        forms = []
        a_parts, e_parts = speaker_segments(row["ar"]), speaker_segments(row["en"])
        speakers = reliable_speakers(row)
        exact = row["englishBasis"] == "exact_time"
        display = []
        matched_parts = len(a_parts) == len(e_parts)
        if matched_parts:
            for part, (ar_part, en_part) in enumerate(zip(a_parts, e_parts)):
                a = arabic(ar_part)
                e = " ".join(english(en_part))
                speaker = speakers[part] if len(speakers) == len(a_parts) else None
                gender = PRIORITY_GENDER.get(speaker)
                conf = row["transcript"][part]["confidence"] if speaker else ""
                target = addressed_character(ar_part, en_part)
                target_gender = ("m" if target == "SIR" else "f" if target == "MADAM" else PRIORITY_GENDER.get(target))
                first = re.search(r"\b(?:im|i am|i was|i feel|i look|ive been)\b", e) or e.startswith("sorry")
                second = re.search(r"\b(?:you|youre|youve|youll)\b", e)
                words = AR_WORD.findall(a)
                for predicate, stems in FIRST_PREDICATES.items():
                    if predicate not in e.split():
                        continue
                    for stem in stems.split():
                        form = next((w for w in words if w in (stem, stem+"ة", stem+"ا")), None)
                        if not form:
                            continue
                        actual = "f" if form.endswith("ة") else "m"
                        forms.append([part, "predicate", form, actual])
                        if first and gender and gender != actual and (e.startswith("sorry") or not second or
                                re.search(r"\b(?:انا|لست|كنت)\s+" + form + r"\b", a)):
                            points = 15 if exact and conf == "high" else 12 if exact else 7
                            signals.append((points, f"speaker:{speaker}/{gender} vs {form}/{actual}"))
                explicit_address = []
                if second and not first:
                    marked_predicate = re.search(r"\b(?:انت|لست|كنت)\s+(?:جدا\s+)?([ء-ي]+)\b", a)
                    if marked_predicate:
                        for _, _, form, actual in forms:
                            if form == marked_predicate[1]:
                                explicit_address.append((form, actual))
                                break
                imperative = EN_COMMAND.match(e) or any(EN_COMMAND.match(" ".join(english(p)))
                                                       for p in re.split(r"[,!?\n]", en_part))
                if imperative:
                    for clause in re.split(r"[.!؟،!\n]", a):
                        match = re.match(r"\s*(?:رجاء\s+|ارجوك\s+|هيا\s+)?(?P<form>[ء-ي]+)", clause)
                        if match:
                            word = match["form"]
                            if word in ADDRESS_FORMS:
                                explicit_address.append((word, ADDRESS_FORMS[word]))
                for match in re.finditer(r"(?:^|[\s،])(?:انت|كنت|فعلت|قلت|اردت|عرفت)([َِ])(?=\W|$)", clean(ar_part).translate(str.maketrans("أإ", "اا"))):
                    if second and not first:
                        explicit_address.append((match[0].strip(), "f" if match[1] == "ِ" else "m"))
                if second:
                    for marked in re.finditer(r"\b(?:عليك|لك|بك|انك|عنك|منك|معك|اليك|ابوك|امك|بيتك)[َِ](?=\W|$)",
                                              clean(ar_part).translate(str.maketrans("أإ", "اا"))):
                        explicit_address.append((marked[0], "f" if marked[0].endswith("ِ") else "m"))
                if second and not first:
                    for word in words:
                        if re.fullmatch(r"ت(?:قول|فعل|علم|عرف|ظن|عتقد|ريد|ستطيع|ذهب|رجع|تذكر|سمع|رى|رغبين|بقي|حتاج|خاف|نتظر|ثق|صدق|فهم|عمل|شعر|وافق|بحث)ين", word):
                            explicit_address.append((word, "f"))
                for word, actual in explicit_address:
                    forms.append([part, "address", word, actual])
                    if target_gender and target_gender != actual:
                        signals.append((14 if exact else 7, f"named:{target}/{target_gender} vs {word}/{actual}"))
                pair = re.match(r"(?:now |so )?(?:both of you|you two|the two of you|you both)\b", e)
                if pair and exact:
                    number_form = re.match(r"(?:اذن |والان )?(?:انتم|انتن|انك|انت|عليكم|عليك|لكم|لك)\b", a)
                    if (number_form or explicit_address) and not re.search(r"\b(?:انتما|كلاكما|كلتاكما|اثنان|اثنتان|معا|ايها الاثنان)\b|[ء-ي]كما\b", a):
                        word = number_form[0] if number_form else explicit_address[0][0]
                        signals.append((13, f"pair:{pair[0]} vs {word}"))
                pronoun = re.match(r"(?:and |but )?(she|he)\b|(?:and |but )?(shes|hes)\b", e)
                marker = re.match(r"(?:و|ف)?(هي|هو|انها|انه|كانت|كان)\b", a)
                if pronoun and marker and exact:
                    expected = "f" if (pronoun[1] or pronoun[2]).startswith("sh") else "m"
                    actual = "f" if marker[1] in ("هي", "انها", "كانت") else "m"
                    if expected != actual:
                        signals.append((10, f"referent:{pronoun[0]} vs {marker[0]}"))
                display.append({"speaker":speaker,"gender":gender,"confidence":conf,"addressee":target,
                                "addressForms":explicit_address})
        if len(display) == 2 and all(p["speaker"] for p in display) and display[0]["speaker"] != display[1]["speaker"]:
            if sum(s[1].startswith("speaker:") for s in signals) >= 2:
                signals.append((17, "speaker_roles:both first-person predicates conflict in this cue"))
            if exact and not display[1]["addressee"] and display[0]["gender"]:
                for word, actual in display[1]["addressForms"]:
                    if display[0]["gender"] != actual:
                        signals.append((8, f"cue reply:{display[0]['speaker']}/{display[0]['gender']} near {word}/{actual}"))
        if index and len(display) == 1 and display[0]["addressee"] and display[0]["speaker"]:
            prior = rows[index - 1].get("roles", [])
            if len(prior) == 1 and display[0]["addressee"] == prior[0]["addressee"] and display[0]["speaker"] == prior[0]["speaker"]:
                before = {g for _, g in prior[0]["addressForms"]}
                after = {g for _, g in display[0]["addressForms"]}
                if before and after and before.isdisjoint(after):
                    signals.append((13, "exchange:same independently named addressee, different forms"))
        repeated = prior_errors.get((arabic(row["ar"]), " ".join(english(row["en"]))), [])
        if repeated and len(english(row["en"])) >= 5 and any(
                (item["episodeId"], item["cue"]) != (episode, row["cue"]) for item in repeated):
            signals.append((16 if exact else 8, "repeat:" + ",".join(item["id"] for item in repeated)))
        if 0 < index < len(rows) - 1 and len(display) == 1 and exact and display[0]["addressForms"]:
            before, after = rows[index-1], rows[index+1]
            previous, following = reliable_speakers(before), reliable_speakers(after)
            single = display[0]["speaker"]
            if single and previous == following and len(previous) == 1 and previous[0] not in (single, None):
                other = previous[0]
                neighbor_scenes = {t["scene"] for neighbor in (before, row, after) for t in neighbor["transcript"]}
                other_gender = PRIORITY_GENDER.get(other)
                if len(neighbor_scenes) == 1 and other_gender and not display[0]["addressee"]:
                    for word, actual in display[0]["addressForms"]:
                        if other_gender != actual:
                            signals.append((9, f"dialogue replies:{other}/{other_gender} near {word}/{actual}"))
        unique = dict.fromkeys(reason for _, reason in signals)
        row.update(contradiction=max((points for points, _ in signals), default=0),
                   contradictions=list(unique), roles=display, grammaticalForms=forms)


def global_packet(corpus, coverage, prior_errors, args):
    ranked = []
    references = sorted(item["id"] for group in prior_errors.values() for item in group)
    error_hash = sha256(json.dumps(references).encode()).hexdigest()
    for episode, data in corpus.items():
        rows = data["rows"]
        rank_path = CACHE / "ranking" / f"{episode}.json"
        cached = read_json(rank_path, {})
        if cached.get("fingerprint") == data["fingerprint"] and cached.get("confirmedFingerprint") == error_hash:
            saved = {item[0]:item[1:] for item in cached["rows"]}
            for row in rows:
                score, reasons, forms, roles = saved.get(row["cue"], (0, [], [], []))
                row.update(contradiction=score, contradictions=reasons, grammaticalForms=forms, roles=roles)
        else:
            contradiction_rank(episode, rows, prior_errors)
            write_json(rank_path, {
                "fingerprint":data["fingerprint"], "file":data["file"], "confirmedFingerprint":error_hash,
                "rows":[[r["cue"],r["contradiction"],r["contradictions"],r["grammaticalForms"],r["roles"]]
                        for r in rows if r["roles"] or r["contradiction"] or r["grammaticalForms"]],
            })
        seen = coverage[episode, data["file"]]
        for idx, row in enumerate(rows):
            if row["cue"] not in seen and (row["risk"] != "unflagged" or row["contradiction"]):
                if args.order == "legacy" and row["risk"] == "unflagged":
                    continue
                strength = row["contradiction"] if args.order == "contradiction" else 0
                if args.priority_only and not strength:
                    continue
                ranked.append((-strength, -row["score"], episode, idx))
    chosen = defaultdict(list)
    for _, _, episode, idx in sorted(ranked)[:args.global_limit]:
        chosen[episode].append(idx)
    windows, selection = [], {}
    for episode, data in corpus.items():
        rows = data["rows"]
        targets = set(chosen[episode])
        seen = coverage[episode, data["file"]] | {rows[idx]["cue"] for idx in targets}
        sampled = set(sample_indices(rows, seen, f"{args.seed}/{episode}", args.sample))
        if not (targets or sampled):
            continue
        selection[episode] = {"ranked":sorted(rows[i]["cue"] for i in targets),
                              "sampled":sorted(rows[i]["cue"] for i in sampled),
                              "file":data["file"],"fingerprint":data["fingerprint"]}
        for start, end in candidate_windows(rows, targets | sampled, args.radius):
            dialogue = []
            for idx in range(start, end):
                row = rows[idx]
                item = {"cue":row["cue"],"ar":row["ar"],"en":row["en"]}
                if roles := [p for p in row["roles"] if p["speaker"] or p["addressee"]]:
                    item["roles"] = [{k:v for k,v in p.items() if k != "addressForms" and v} for p in roles]
                if idx in targets | sampled:
                    item["signals"] = row["contradictions"] or list(row["reasons"])
                    item["priority"] = row["contradiction"]
                    if idx in sampled:
                        item["sample"] = row["risk"]
                dialogue.append(item)
            windows.append({"episode":episode,"targets":[rows[i]["cue"] for i in sorted(targets | sampled) if start <= i < end],
                            "dialogue":dialogue})
    return {"selection":selection,"windows":windows,"order":args.order,
            "pendingByPriority":Counter(-strength for strength, _, _, _ in ranked)}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--episode", action="append", help="select episode(s) for the review packet")
    parser.add_argument("--limit", type=int, default=0, help="risk-ranked pending candidates per selected episode")
    parser.add_argument("--global-limit", type=int, default=0, help="review limit across all selected episodes")
    parser.add_argument("--order", choices=("contradiction", "legacy"), default="contradiction")
    parser.add_argument("--priority-only", action="store_true",
                        help="omit fallback candidates from the global ranked packet")
    parser.add_argument("--sample", type=int, default=0, help="stratified randomly selected low/unflagged cues per episode")
    parser.add_argument("--seed", type=int, default=1963)
    parser.add_argument("--radius", type=int, default=1)
    parser.add_argument("--risk", choices=("high", "medium", "low"), action="append",
                        help="restrict ranked review targets to the selected tiers")
    parser.add_argument("--packet", default="review-packet", help="local output name, without extension")
    parser.add_argument("--baseline-size", type=int, default=87)
    parser.add_argument("--import-transcript", nargs=3, metavar=("EPISODE", "FILE", "SOURCE_URL"),
                        help="cache speaker/token fingerprints from a locally available HTML or text transcript")
    args = parser.parse_args()
    if args.import_transcript:
        episode, file, url = args.import_transcript
        if episode not in {key for key, filename, _ in production_scope({episode}) if filename}:
            parser.error("Transcript episode is out of scope.")
        import_transcript(episode, file, url)
        return
    if not re.fullmatch(r"[\w-]+", args.packet) or min(args.limit, args.global_limit, args.sample, args.radius) < 0:
        parser.error("Use non-negative limits and a simple local packet name.")
    if args.priority_only and (not args.global_limit or args.order == "legacy"):
        parser.error("--priority-only requires --global-limit and contradiction order.")
    started = time.perf_counter()
    report = read_json(REPORT, {})
    config_path = CACHE / "references/config.json"
    config = read_json(config_path, {})
    checkpoints = read_json(CACHE / "review-checkpoints.json", {})
    coverage = report_covered(report)
    progress = read_json(ROOT / "audit/arabic-pronoun-project-progress.json", {})
    completed = {
        (record["episodeId"], record["file"]): record
        for batch in progress.get("completedBatches", [])
        for record in batch["episodeRecords"]
    }
    keys = set()
    summary = {"episodes": {}, "missing": [], "risk": Counter(), "arabicEnglish": Counter(),
               "transcriptAlignment": Counter(), "scanned": 0, "uniqueCandidates": 0, "cacheHits": 0}
    packet = []
    packet_scopes = {}
    corpus = {}
    for episode, file, english_path in production_scope(set(args.episode or [])):
        if not file or not (ROOT / file).is_file():
            summary["missing"].append({"episode": episode, "file": file})
            continue
        hashes = {path: fingerprint(path) for path in [
            Path(__file__), ROOT / file, ROOT / english_path,
            CACHE / "references" / f"{episode}.json", config_path,
        ]}
        hashes = {str(path.relative_to(ROOT)).replace("\\", "/"): digest for path, digest in hashes.items()}
        cache_path = CACHE / "episodes" / f"{episode}.json"
        fingerprint_key = sha256(json.dumps(hashes, sort_keys=True).encode()).hexdigest()
        data = read_json(cache_path, {})
        if data.get("fingerprint") != fingerprint_key:
            data = scan_episode(episode, file, english_path, config)
            data.update(fingerprint=fingerprint_key, hashes=hashes)
            write_json(cache_path, data)
        else:
            summary["cacheHits"] += 1
        rows = data["rows"]
        risks = Counter(row["risk"] for row in rows)
        en_alignment = Counter(row["englishBasis"] for row in rows)
        confidence_order = {"high": 0, "medium": 1, "low": 2, "unmatched": 3}
        transcript = Counter(max((match["confidence"] for match in row["transcript"]), default="unmatched",
                                 key=confidence_order.get) for row in rows)
        summary["scanned"] += len(rows)
        summary["risk"].update(risks)
        summary["arabicEnglish"].update(en_alignment)
        summary["transcriptAlignment"].update(transcript)
        candidates = [index for index, row in enumerate(rows) if row["risk"] != "unflagged"]
        summary["uniqueCandidates"] += len(candidates)
        keys.update(audit_key(episode, file, rows[index]["cue"]) for index in candidates)
        cached_review = checkpoints.get(episode, {})
        seen = coverage[episode, file].copy()
        completed_review = completed.get((episode, file), {})
        if completed_review.get("currentSha256") == hashes[file]:
            if completed_review["fullyContextuallyReviewed"]:
                seen.update(row["cue"] for row in rows)
            for start, end in completed_review.get("contextuallyReviewedCueRanges", []):
                seen.update(range(start, end + 1))
        if cached_review.get("fingerprint") == fingerprint_key:
            seen.update(int(cue) for cue in cached_review.get("decisions", {}))
        summary["episodes"][episode] = {
            "file": file, "cues": len(rows), "risk": risks, "arabicEnglish": en_alignment,
            "transcriptAlignment": transcript, "transcriptSource": data["transcriptSource"],
            "transcriptSourceLines": data["transcriptSourceLines"], "fingerprint": fingerprint_key,
            "reviewedCheckpoints": len(seen),
        }
        if args.global_limit:
            coverage[episode, file].update(seen)
            corpus[episode] = data
            continue
        pending = (index for index in candidates if rows[index]["cue"] not in seen and
                   (not args.risk or rows[index]["risk"] in args.risk))
        ranked = sorted(pending, key=lambda index: (-rows[index]["score"], index))[:args.limit]
        sample = sample_indices(rows, seen | {rows[index]["cue"] for index in ranked},
                                f"{args.seed}/{episode}", args.sample)
        if ranked or sample:
            packet_scopes[episode] = {
                "fingerprint": fingerprint_key, "ranked": [rows[i]["cue"] for i in ranked],
                "sampled": [rows[i]["cue"] for i in sample],
            }
        packet.extend(review_packet(episode, data, ranked + sample, args.radius))
    unique_findings = {}
    for item in report["findings"]:
        unique_findings.setdefault(audit_key(item["episodeId"], item["subtitleFile"], item["cue"]), item)
    baseline = report.get("hybridAudit", {}).get("baselineFindingIds")
    baseline_set = set(baseline) if baseline is not None else {
        item["id"] for item in list(unique_findings.values())[:args.baseline_size]
    }
    benchmark = {key: item for key, item in unique_findings.items()
                 if item["id"] in baseline_set and item["episodeId"] in summary["episodes"]}
    missed = [{"id": item["id"], "key": key, "category": item["category"]}
              for key, item in benchmark.items() if key not in keys]
    summary["benchmark"] = {"total": len(benchmark), "recovered": len(benchmark) - len(missed), "missed": missed}
    summary["scanSeconds"] = round(time.perf_counter() - started, 2)
    summary_name = f"{args.packet}-scan-summary.json" if args.episode else "scan-summary.json"
    write_json(CACHE / summary_name, summary, compact=False)
    if args.global_limit:
        errors = defaultdict(list)
        for item in report["findings"]:
            if item["confidence"] != "HIGH" or item.get("status") == "Rejected":
                continue
            source = " ".join(cue["text"] for cue in item["english"]["cues"] if cue["text"])
            errors[arabic(item["currentArabic"]), " ".join(english(source))].append(item)
        write_json(CACHE / f"{args.packet}.json", global_packet(corpus, coverage, errors, args))
    elif args.limit or args.sample:
        write_json(CACHE / f"{args.packet}.json", {"selection": packet_scopes, "windows": packet})
    print(json.dumps({key: value for key, value in summary.items() if key != "episodes"},
                     ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
