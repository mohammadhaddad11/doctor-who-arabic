# Whoniverse Arabic project context

Verified locally on 2026-12-04 from the Windows checkout. This file distinguishes current verified behavior from historical audits, user reports, and planned work.

## Current repository state

- Branch: `main`, at `8cf3139` (`Add Torchwood original English subtitles`), matching `origin/main` in the local refs. Commit `8cf3139` is the current `HEAD`, not merely an ancestor.
- No tracked changes existed before onboarding. Untracked local work includes `.recovery-backups/`, `ar-improved-staging/`, `torchwood-subtitles/ar-staging/`, translation helpers, text extracts, and two oddly named historical files. Preserve all of it.
- Package: `whoniverse-arabic` `1.5.0`; lockfile version 2 with 155 package records. The Stremio manifest version is independently `1.7.1`.
- Runtime dependencies are `stremio-addon-sdk` and `qrcode`; installed dependencies were sufficient for all local checks.

Verified production inventory:

| Item | Count / state |
|---|---:|
| Doctor Who episode/special records | 239, all with stream metadata |
| Torchwood records | 41 |
| Playable Torchwood records | 40 |
| Doctor Who primary Arabic mappings | 220 |
| Doctor Who Arabic Alt episode mappings | 12 |
| Doctor Who Arabic Improved mappings | 207 |
| Torchwood Arabic mappings | 40 |
| Torchwood clean-cut episodes | 9 |
| Tracked Torchwood original English files (`en-source/`) | 31 |
| Doctor Who classifications | 196 |
| Torchwood classifications | 41 |
| Doctor Who 1996 movie streams | 5 |
| Content-warning evidence entries | 280 |
| Entries with detailed displayed warnings | 204 |

`S01E02 Day One` is the only unplayable Torchwood record. It is present for continuity and intentionally has no stream or Arabic mapping.

## Architecture and data flow

### Content model

- `episodeData.js` exports the 239 Doctor Who records. Each has title, season/episode, release date, summary, thumbnail, a canonical Archive download stream URL, and an English subtitle URL.
- `torchwoodData.js` builds 41 records from four Archive items, `torchwoodOriginalSpeedStreams.json`, and `torchwoodCleanStreams.json`. It exports Archive identifiers, poster URL, and episodes.
- `contentLibrary.js` turns those sources into two Stremio series (`whoniverse_new_who`, `whoniverse_torchwood`) and one movie (`doctor-who-movie-1996`). It is also the current source for the movie's five streams.
- `episodeTags.json` supplies Doctor Who importance/watch/quality metadata. `episodeTagMetadata.js` formats it into the beginning of episode overviews without changing stream or subtitle selection.
- `torchwoodEpisodeTags.js` maintains Torchwood's separate importance, clean-status, content-note, and comment schema.

### Stremio resources

`index.js` creates the manifest, content library, registries, addon handlers, and HTTP server.

1. Catalog requests return the two series or the movie from `contentLibrary.js`.
2. Series meta requests expand every episode into Stremio video metadata. Doctor Who tags or Torchwood tags are prepended to the source overview, then reviewed vulgar-content warnings are appended. Availability is derived from stream presence.
3. Stream requests delegate to `streamRegistry.js`, which selects Doctor Who metadata/overrides, Torchwood episode streams, or movie streams and attaches the relevant subtitle list.
4. Subtitle requests delegate to `subtitleRegistry.js`. The same registry also serves allow-listed local SRT files through guarded HTTP routes with CORS, UTF-8 content type, and SHA-1 cache-busting query parameters.
5. `streamRegistry.js` deduplicates subtitle tracks, formats stream labels/descriptions, and optionally exposes validated torrent fallback entries.

### Web and operational endpoints

- `/`, `/install`, `/library`, and `/report` render the install UI, browsable library/warning tables, and issue-reporting flow.
- `/healthz` is a structural/count health response, not a live media-delivery test.
- `/status` reports subtitle counts/status, stream metadata summary, fallback counts, and deployment URL.
- `/video/<canonical-id>/<quality>` performs a cached, bounded candidate probe and returns a 302 for selected Doctor Who dynamic routes.
- Static artwork is served from `/assets/`; Stremio SDK routing handles manifest, catalog, meta, stream, and subtitle resources.

Local endpoint verification returned 239 Doctor Who videos, 41 Torchwood videos with one unavailable, five movie streams, 207 Doctor Who Arabic Improved entries, 40 Torchwood Arabic entries, and a working `/library` page.

## Subtitle architecture

### Doctor Who

- `arabicSubtitles.json` is the 220-file primary Arabic allow-list for `ar/`.
- `arabicSubtitleAlternatives.json` maps 12 primary subtitles to files in `ar-alt/`.
- `arabicImprovedSubtitles.json` maps 207 canonical episode IDs to production files in `ar-improved/`.
- `subtitleStatus.json` describes the 220 older primary tracks: 199 verified, 20 minor-offset, and one manual-review item. `S07E31 The Time of the Doctor` is the documented manual-review item.
- Per episode, order is Arabic Improved (when mapped and present), older Arabic as `Arabic Backup`, Arabic Alt tracks, then external English. Without Improved, the older Arabic remains primary.
- Staged files in `ar-improved-staging/` are never served merely because they exist.

### Torchwood

- `torchwoodArabicSubtitles.json` maps exactly the 40 playable IDs and records whether each is `original` or `clean-cut`.
- The 31 original-cut episodes use Arabic from `torchwood-subtitles/ar-improved/` and the tracked original English sources from `torchwood-subtitles/en-source/`.
- The nine clean-cut episodes use Arabic from `torchwood-subtitles/ar-clean/` and matching English from `torchwood-subtitles/en-clean/`.
- Both the embedded stream tracks and the standalone subtitles resource return Arabic first, English second. Clean tracks are explicitly labelled `Clean Cut`.
- The historical GitHub CI failure occurred because the 31 `en-source/*.srt` files existed locally but were untracked. Commit `8cf3139` added them; all 31 are now tracked and production validation enforces their presence through the registry.

### Movie

The 1996 movie has one Arabic Improved SRT in `movie-subtitles/`, attached to all five streams. There is no external English mapping; the original HQ's embedded English remains untouched.

## Translation and moderation workflows

`ARABIC_IMPROVED_WORKFLOW.md` remains the authority for Doctor Who staging/integration, terminology, Modern Standard Arabic style, pronoun/gender review, non-speech removal, and mechanical-fix limits. Its essential rules are:

- Translate from the verified matching English SRT and preserve retained timings and cue order.
- Stage one episode outside production, then integrate only as a separate reviewed phase.
- Arabic Improved takes per-episode priority; old Arabic and Arabic Alt are retained.
- Remove standalone SDH/non-speech cues, retain dialogue from mixed cues, and preserve necessary context.
- Use the established Whoniverse glossary and clean, contextual moderation without losing plot, consent, coercion, danger, relationships, characterization, or emotional force.
- Do not print full SRT diffs or bulk-translate a series.

`TORCHWOOD_ARABIC_WORKFLOW.md` is the current Torchwood authority. All 40 playable episodes are translated, reviewed, integrated, and published. It adds stricter mature-language review and explicit RTL/BiDi guidance: logical text order, Arabic punctuation where appropriate, careful RLM use only when visually justified, and actual-player review.

The Doctor Who workflow's section saying Torchwood is postponed is historical and contradicted by the newer dedicated workflow, mappings, files, endpoint behavior, and validation. Likewise, its instruction to use a named historical model is not an engineering requirement.

## Arabic pronoun audit progress

The Arabic Improved pronoun and gender audit covers 111 of 248 eligible production subtitle files (44.8%). The 28 completed batches applied 775 verified cue corrections across 107 files in Doctor Who Series 1 through 7 and the 1996 movie. Four reviewed files required no edits. The project has 137 files left for targeted review and 69 findings pending verification. Targeted review confirms the documented cues and does not imply a full episode review.

The [progress manifest](audit/arabic-pronoun-project-progress.json) records completed files, dispositions, and the next batch. Resume with S07E31 The Time of the Doctor, S08E01 Deep Breath (Prequel), and S08E02 Deep Breath. The batch reports carry verified subtitle hashes and cue coverage so a fresh checkout can reuse the review decisions. English alignment and transcript caches can be rebuilt locally as needed.

## Clean-cut handling

The clean-cut IDs are `S01E10`, `S01E13`, `S02E03`, `S02E05`, `S02E09`, `S02E11`, `S02E12`, `S04E03`, and `S04E07`.

`torchwoodCleanStreams.json` provides 25 production variants across these episodes: nine dedicated final HQ files, nine HQ-derived 480p files, and seven timeline-verified custom 1080p speed encodes. `S01E10` and `S04E07` intentionally have no published custom 1080p encode; the S04E07 candidate was withheld after insufficient historical delivery results. All served URLs in this clean-cut registry are canonical Archive download URLs.

Clean-cut SRTs are part of the edit identity. Never attach original-cut subtitles to these streams without proving exact compatibility. The October 2026 integration audit verified file identity/timelines but explicitly states that its delivery measurements are snapshots, not sustained-playback guarantees.

## Streaming architecture and findings

Doctor Who normally starts from `streamMetadata.json`, then `doctorWhoStreamOverrides.json` replaces verified primary/speed choices for 32 episodes. Current construction yields 239 primary choices and 97 episodes with a speed choice. Dynamic routes probe up to three candidates and cache a selected URL for 15 minutes. Torrent fallback configuration has eight accepted entries but remains hidden unless `SHOW_TORRENT_FALLBACK=true`.

Important invariant for future work: use canonical Archive download URLs in persistent production mappings and do not add fixed storage-replica hosts. Preserve verified working streams until replacements are properly audited. Measure startup/TTFB, body throughput, and required bitrate separately, repeat tests, and do not treat a small successful range as sustained reliability.

Verified current inconsistency: historical `streamMetadata.json` and `index.js` still contain many fixed `ia...archive.org`/`dn...archive.org` replica URLs. Reproducing the current selection logic gives 168 directly exposed replica primaries, 56 directly exposed replica speed choices, 39 dynamic primaries, 29 dynamic speed choices, and only 32/12 directly canonical primary/speed choices. `INTERNAL_FAST_START_1080P_CANDIDATES` also includes fixed replica candidates. This onboarding did not alter behavior; future stream work should reduce this debt only with careful regression/audit coverage, not a blind URL rewrite.

Historical audit findings, not live guarantees:

- The 2026-10-09 Doctor Who audit reported 237 healthy and two unreliable primaries after 31 repairs, with 336 response options checked.
- The 2026-10-10 normal Torchwood audit reported 29 healthy and two slow HQ routes (`S01E07`, `S02E07`), plus 25 healthy speed options; no video mapping was changed.
- The clean-cut audit reports mixed delivery headroom and withheld only the S04E07 custom 1080p candidate. Published HQ and 480p variants were retained.

The 1996 movie currently exposes four 1080p alternatives and one 480p derivative because of prior delivery problems. The user reports an audio problem in the 480p file; this is unverified, so do not call it a healthy fallback. The existing movie integration audit predates later commits and records only two streams, making that report stale for current inventory.

## Episode classifications and warnings

Doctor Who has 196 reviewed classifications:

- Importance: 103 canon, 69 mid, 24 filler.
- Watch note: 103 essential, 51 recommended, 25 optional, 10 skippable, 7 skippable-first-watch.
- Quality: 70 strong, 68 good, 46 okay, 7 weak, 5 controversial.

The four schema fields are `importance`, `watchNote`, `qualityNote`, and `comment`. IDs and titles must match `episodeData.js`; subtitle filename numbering is not a classification key.

`vulgarWarnings.json` contains the 204 detailed displayed warnings: 163 Doctor Who, 40 Torchwood, and one movie. `audit/vulgar-warning-evidence.json` contains 280 audited evidence entries, including entries with no displayed warning. `vulgarWarnings.js` deduplicates terms, converts reviewed Arabic evidence to English display equivalents where configured, and appends English-only bracketed sections after the overview. Visual sexual-action entries require confirmed visual evidence; dialogue alone is insufficient. Warning data must remain separate from Arabic moderation and stream selection.

## Deployment and CI

- Public hosts must set `ADDON_BASE_URL`; the app otherwise defaults to `http://127.0.0.1:<PORT>`. `PORT` defaults to 7000 and `HOST` to `0.0.0.0`.
- `Dockerfile` uses Node 20 Alpine and `npm ci --omit=dev`.
- `render.yaml` uses native Node, `npm install`, and `npm start` on the free plan.
- GitHub CI runs Ubuntu with Node 20, then `npm ci`, `node -c index.js`, `npm run check`, and `npm run validate:torrents`.
- Production validation checks syntax, data/module consistency, registered subtitle files and structure, stream metadata/overrides, classifications, warnings/evidence, content library behavior, and Torchwood coverage.

## Windows environment and compatibility

Verified tools:

- Node `v26.7.0`, npm `11.19.0`, Git `2.55.0.windows.3`.
- Python `3.14.6` works as both `python` and `python3`.
- `curl.exe` `8.22.0` is available.
- FFmpeg and FFprobe are missing.

Tracked JavaScript, JSON, and Markdown files inspected use LF. Node path handling is generally cross-platform through `path.join`; Python build tools generally use `pathlib`. Known Windows issues:

- Git rejects this checkout as dubious ownership because it was copied from a different account/system. Use per-command `-c safe.directory=...`, not an automatic global setting change.
- `tools/buildArabicProduction.js` hard-codes `/tmp/the_snowmen_1/Doctor who Snowmen .srt`, so that legacy rebuild path is not natively Windows-compatible.
- Old audit JSON contains Windows and Linux machine-specific review paths. These are historical records, not valid current paths.
- FFmpeg-dependent media audits cannot run until the user supplies FFmpeg/FFprobe; do not auto-install them.
- The local runtime is newer than CI's Node 20. Current validation passes, but CI compatibility should still be judged against Node 20.

## Documentation status and inconsistencies

- `README.md` accurately describes base URL setup and core endpoints but is stale: it presents the addon mainly as Doctor Who and omits the current Torchwood and movie architecture.
- `AUDIT.md` and `subtitleStatus.json` accurately describe the 220 older primary Arabic tracks, but `AUDIT.md` predates the 207 Arabic Improved and 40 Torchwood Arabic integrations.
- `CHANGELOG.md` stops in May 2026 and does not cover the later Torchwood, warning, stream, or movie work.
- `ARABIC_IMPROVED_WORKFLOW.md` has accurate Doctor Who policies and current 207 completion count, but its old “future Torchwood” section and model-specific instruction are superseded.
- `TORCHWOOD_ARABIC_WORKFLOW.md` matches current production status and is the authoritative Torchwood translation document.
- `audit/doctor-who-movie-1996-integration.*` predates the three later 1080p alternatives; current code and validation show five streams.
- `streamMetadata.json` was generated 2026-04-30, while October 2026 overrides/audits changed production behavior. `/status` still exposes the older metadata summary, so it should not be interpreted as a fresh live health audit.
- Package version `1.5.0` and manifest version `1.7.1` differ. This is current behavior, not an onboarding change.

## Known issues and planned work

Verified current issues/debt:

- Fixed Archive replica hostnames remain in production metadata and fast-start candidate code, contrary to the desired persistent-URL policy.
- `S07E31 The Time of the Doctor` remains marked for manual subtitle review in current status metadata.
- Some documentation and audit summaries lag behind current code as listed above.
- The legacy Arabic production builder has a Linux-only `/tmp` source path.

User-reported, not verified:

- The 1996 movie's 480p derivative may have an audio problem.

Historical observations, not current guarantees:

- Network audits found variable Archive delivery, including two unreliable Doctor Who primaries in the October snapshot and two slow normal Torchwood HQ routes. Re-test before acting.

Planned only; do not implement silently:

- Improve continuity guidance for optional/skippable episodes that introduce recurring characters, relationships, or important information (for example, `The Lazarus Experiment` and `Dinosaurs on a Spaceship`).

Intentional behavior, not a bug:

- Torchwood `S01E02` is listed but unavailable.
- Torrent fallbacks are hidden by default.
- S04E07 clean cut has HQ and 480p only; its custom 1080p encode is withheld.

## Onboarding validation results

Passed locally on 2026-12-04:

- `node -c index.js`
- `npm run check`: zero failures and zero warnings; confirmed 239 Doctor Who entries, 41/40 Torchwood total/playable, 220 primary Arabic, 40 Torchwood Arabic, 196 Doctor Who tags, 280 warning audit entries, and 204 detailed warnings.
- `npm run validate:torrents`: eight accepted, zero rejected, zero warnings.
- `git diff --check`
- Local HTTP smoke tests for manifest, catalogs, both series metadata, representative original/clean/unavailable stream and subtitle resources, movie resources, `/healthz`, `/status`, and `/library`.
- All listed production source/registry files and all 31 Torchwood `en-source` SRTs are tracked.

Not run or not verified during onboarding:

- `npm ci` was not run because dependencies were already installed and onboarding allowed changes only to agent documentation. CI itself was not executed remotely.
- No network-heavy stream audit, public deployment check, full video download, encode, or sustained playback test was performed.
- No FFmpeg/FFprobe media verification was possible because those tools are missing.
- The 1996 480p audio report was not verified.
- The public Render URL and external Archive availability were not tested.
