# Arabic Improved subtitle pronoun and gender audit

Audit date 2026-12-05. **Targeted corrections applied.**

**19,155 cues** across 30 Arabic Improved production files received automatic screening. Contextual review is documented for **4,207 cues (21.96%)**. Television coverage is 3,247 of 18,195 cues (17.85%). Five TV timelines and the 960-cue movie timeline are complete. The movie's full timeline used an alternate English release.

The audit records **119 Applied**, **17 Pending verification**, **4 Downgraded**, and **1 Rejected**. See the [correction report](arabic-pronoun-corrections.md) for production changes and validation.

## Scope and evidence

- Resolve Series 1–2 entries and their associated specials with episodeData.js. Resolve each production path from arabicImprovedSubtitles.json using subtitleRegistry.js filename handling. Resolve the movie's Arabic Improved subtitle from its current contentLibrary.js mapping.
- Read English subtitles as reference material. For TV, link the improved Arabic cues to the repository English file using start and end times. Follow the dialogue through neighboring cues to account for speaker changes and segmentation differences.
- Screen each in-scope timeline for pronouns, grammatical gender, speaker and addressee identification, and singular, dual, and plural agreement. Use Arabic word forms and named participants to surface candidates. Confirm the participant roles from the exchange and use a scene transcript when necessary.
- The documented contextual cue count includes findings, recorded controls, and explicitly completed consecutive passes. It is a lower bound for partial episodes and leaves out neighboring cues read without a separate recorded decision.
- HIGH requires the relevant role to be established by dialogue or scene evidence. MEDIUM identifies a likely error with a plausible alternative interpretation. LOW records unresolved identification.
- Unvocalized forms can serve more than one person or gender. Leave valid Arabic formulations and agreement with the grammatical noun intact.

All 29 in-scope TV entries have a mapped Arabic Improved production file. No entry was skipped.

The repository contains local English references for all 29 TV entries. A complete standalone English SRT for the movie was unavailable. The final quality gate used exact English excerpts from embedded track 2 for all seven HIGH movie findings. A 25-anchor mapping between the Arabic movie timeline and the alternate English release helped locate the corresponding sequences across all 960 cues. [English reference release](https://www.subtitlecat.com/subs/786/DOCTOR%20WHO%20%201996.html) · [Speaker-labelled movie transcript](https://www.chakoteya.net/8Doctor/movie.htm) · [Official cast](https://www.doctorwho.tv/stories/the-movie)

## Hybrid scanner and contextual review

Run `python tools/audit_arabic_pronouns.py --episode S01E05 --limit 8 --sample 2` to build a review packet. Use `--risk medium` for a specific tier and `--import-transcript EPISODE FILE SOURCE_URL` to index a locally available speaker-labelled reference. The scanner reads the production mapping and writes separate cue alignments, candidate windows and review checkpoints under `.subtitle-audit-cache/pronoun-hybrid/`. Per-episode caches are keyed by Arabic and English subtitle hashes, transcript fingerprints, scanner hash and alignment configuration.

The scanner uses timestamps and corroborating names or numbers when exact pairing is unavailable. It aligns English dialogue segments with ordered transcript turns using exact and fuzzy fingerprint matching, scene boundaries and nearby anchors. The score ranks grammatical and contextual signals. It leaves unknown character genders unset and treats named addressees as hypotheses.

| Check | Result |
|---|---:|
| Total automatically screened | 19,155 |
| Unique candidates | 12,143 (63.39%) |
| High / medium / low risk | 3,771 / 4,086 / 4,286 |
| Transcript alignment high / medium / low / unmatched | 9,060 / 4,637 / 2,573 / 2,885 |
| Previous findings recovered / missed | 87 / 0 of 87 |
| Hybrid contextual adjudications | 66 |
| Ranked confirmed / no in-scope error | 2 / 34 |
| Random controls | 30 (24 low risk, 6 unflagged) |
| Errors in random controls | 0 |

The first scanner pass recovered 76 of the existing 87 findings. The misses exposed coordinated or second-line imperatives, short apologies at speaker changes, plural self-description, interrogative agreement and conditional or negative imperative phrasing under alternate timing. The final rules recovered 87 of 87. This benchmark informed rule refinement. The small seeded sample found no missed errors and gives no precise false-negative estimate.

The compact packets used 52,304 characters versus 868,216 for complete bilingual packets in the same 12 TV episodes, a 93.98% reduction as a token-use proxy. This excludes follow-up transcript queries. Merging overlapping windows reduced repeated context from 198 to 196 dialogue rows.

The preceding full reads covered S01E02 cues 1–609, S01E03 cues 1–736 and S01E04 cues 1–623. Those checkpoints are separate from the hybrid adjudications. The wording in M1996-I-596, S01E09-I-134 and S02E05-I-252 was corrected in the reports.

The full movie timeline review used an alternate release. Exact production English was obtained later for the seven HIGH decisions. Dialogue segments can remain unmatched or ambiguous because of release differences, recaps or previews. A speaker match does not establish the addressee.

## Contradiction-ranked review

Use `python tools/audit_arabic_pronouns.py --global-limit 100 --radius 0 --packet priority-next` to build one queue across all episodes. The broad screening pool remains available. The ranked queue skips saved decisions. Add `--priority-only` to omit fallback candidates, `--order legacy` for a gross-score comparison, or `--sample 2` for stratified controls. Expand neighboring cues when the packet leaves an identity unresolved.

| Packet | Order | Reviewed | Confirmed | Likely | Uncertain | Rejected | Yield | Characters | Confirmed / 10k characters |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| priority-01 | contradiction | 100 | 4 | 0 | 1 | 95 | 4.00% | 41,157 | 0.97 |
| priority-02 | contradiction | 100 | 6 | 1 | 0 | 93 | 6.00% | 44,557 | 1.35 |
| legacy-03 | legacy | 100 | 0 | 2 | 0 | 98 | 0.00% | 41,637 | 0.00 |
| controls-04 | stratified | 16 | 0 | 0 | 0 | 16 | 0.00% | 12,761 | 0.00 |
| priority-05 | contradiction | 100 | 6 | 0 | 0 | 94 | 6.00% | 42,275 | 1.42 |

The prior gross-score pilot yielded 2 confirmed errors in 36 ranked cases (5.56%). Packet character counts exclude dialogue opened for follow-up. The known-finding recovery figure reflects rule refinement. Independent review and sampled controls provide separate observations.

The first batch exposed two ranking false positives. Generic repeated apologies did not preserve the speaker, and phrases joined by “you and” often already had correct Arabic agreement.

The revised contradiction tier yielded five confirmed errors from five selected contradiction targets. The other 95 were drawn from the broad queue to fill the packet. One additional confirmed error appeared in the fallback group.

The contemporary legacy-score packet reviewed a fresh pending queue after the first two batches. It found no confirmed errors. The queues were sequential and not randomized, so raw yield is descriptive.

The independent seeded control set covered eight TV episodes, with one low-risk and one unflagged cue per episode. It found no missed error pattern in these 16 cues.

The new same-cue reply signal confirmed four of six selected cases. One flag confused two people addressing the same third person, and one missed an alternate addressee explicitly named in the response.

Across 300 contradiction-ordered cues, 16 were confirmed (5.33%, or 1.25 per 10,000 packet characters). The new legacy comparison found zero confirmed errors in 100 cues. Among the 11 cues selected on positive evidence derived from the revised signals, nine were confirmed. These small, sequential comparisons do not estimate end-to-end recall. A final contradiction-only run yielded zero further unseen cues under the current rules. All 12,143 broad candidates remain indexed.

### Existing findings rechecked

| Finding | Previous | Revised | Reason |
|---|---|---|---|
| S01E03-I-432 | HIGH | LOW | The line is a pun using an idiom. The masculine generic is grammatically possible, and a feminine translation is an editorial interpretation. |
| S01E03-I-657 | HIGH | MEDIUM | The Doctor first calls Rose by name, but both Rose and Dickens leave. The last imperative may include Dickens. |
| S01E04-I-328 | HIGH | MEDIUM | The scene leaves the number of people who acted unidentified. The English shifts from an indefinite individual to they, which permits an expanded group reference. |
| S01E04-I-417 | HIGH | LOW | The abrupt pronoun shift also occurs in English. The new referent is clear when Jackie describes the blue box, so making the transport explicit is a clarification rather than a confirmed error. |
| S01E02-I-468 | HIGH | HIGH | Keep the original present-tense phrasing while repairing only the agreement with the mechanical spiders. |

## Results by subtitle variant

| Variant | Files | Inventoried cues | Contextual cues documented | HIGH | MEDIUM | LOW |
|---|---:|---:|---:|---:|---:|---:|
| Arabic Improved | 29 | 18,195 | 3,247 | 113 | 15 | 3 |
| Arabic Improved (Movie) | 1 | 960 | 960 | 6 | 2 | 1 |

## Results by category

| Category | HIGH | MEDIUM | LOW |
|---|---:|---:|---:|
| Addressee gender | 64 | 5 | 1 |
| Referent grammatical person | 2 | 3 | 1 |
| Referent number or agreement | 8 | 1 | 0 |
| Addressee number | 8 | 4 | 0 |
| Speaker gender | 31 | 2 | 1 |
| Addressee gender and number | 1 | 2 | 0 |
| Referent gender | 0 | 0 | 1 |
| Speaker and addressee gender | 3 | 0 | 0 |
| Speaker number and gender | 2 | 0 | 0 |

## Ten priority confirmed findings

1. [S01E01-I-243](#s01e01-i-243) at 00:19:18,074. Mickey waits in the car while Rose goes to see Clive. Rose tells Mickey he is staying outside.
2. [S01E04-I-248](#s01e04-i-248) at 00:18:16,846. Ganesh refuses Harriet access. The masculine imperative and feminine apology reverse both roles.
3. [S01E06-I-575](#s01e06-i-575) at 00:38:12,624. The Dalek names Van Statten and asks why he tortured it. Van Statten defends his motives, then apologizes.
4. [S01E09-I-203](#s01e09-i-203) at 00:17:54,156. The other children leave. The scene direction identifies the last child Nancy urges out as a little girl.
5. [S02E01-I-276](#s02e01-i-276) at 00:18:26,522. The Doctor shows the patient to the apparent Rose, before he identifies Cassandra's possession. The feminine address works for Rose's presentation and Cassandra's identity.
6. [S02E03-I-482](#s02e03-i-482) at 00:35:09,482. Kenny asks whether the creatures are his teachers. The Doctor answers and apologizes.
7. [S02E05-I-251](#s02e05-i-251) at 00:17:34,470. Mickey tells the Doctor he can go after Rose. The next line contrasts the two companions as possible people for the Doctor to follow.
8. [S02E11-I-302](#s02e11-i-302) at 00:21:18,986. Trish asks who allowed Rose to enter Chloe's room and tells Rose to leave.
9. [S02E12-I-200](#s02e12-i-200) at 00:13:44,532. Yvonne addresses two late employees. Adeola alone delivers the first apology on behalf of both.
10. [M1996-I-596](#m1996-i-596) at 00:57:17,564. The sequence cuts from the Doctor and Grace on the motorcycle to Lee and the Master in the ambulance. Lee reassures the Master, then the Master says he is not worried. Both speakers are male.

## Episode-level coverage

All inventoried cues received automatic screening. Episode sections specify contextual coverage and findings pending verification.

| Entry | Cues | Contextual cues | HIGH | MEDIUM | LOW | Contextual pass |
|---|---:|---:|---:|---:|---:|---|
| S01E01 Rose | 579 | 579 | 8 | 1 | 0 | complete |
| S01E02 The End of the World | 609 | 609 | 14 | 1 | 0 | complete |
| S01E03 The Unquiet Dead | 736 | 736 | 5 | 2 | 1 | complete |
| S01E04 Aliens of London | 623 | 623 | 7 | 3 | 1 | complete |
| S01E05 World War Three | 692 | 20 | 4 | 0 | 0 | partial |
| S01E06 Dalek | 684 | 16 | 3 | 0 | 0 | partial |
| S01E07 The Long Game | 714 | 22 | 3 | 1 | 0 | partial |
| S01E08 Father's Day | 534 | 32 | 1 | 0 | 0 | partial |
| S01E09 The Empty Child | 537 | 28 | 4 | 0 | 0 | partial |
| S01E10 The Doctor Dances | 670 | 29 | 5 | 0 | 0 | partial |
| S01E11 Boom Town | 668 | 17 | 0 | 0 | 0 | partial |
| S01E12 Bad Wolf | 665 | 21 | 2 | 0 | 0 | partial |
| S01E13 The Parting of the Ways | 530 | 18 | 1 | 0 | 0 | partial |
| S01E14 Born Again (Minisode) | 103 | 103 | 0 | 2 | 0 | complete |
| S01E15 The Christmas Invasion (Special) | 782 | 13 | 1 | 0 | 0 | partial |
| S02E01 New Earth | 660 | 22 | 2 | 0 | 0 | partial |
| S02E02 Tooth and Claw | 574 | 23 | 1 | 0 | 0 | partial |
| S02E03 School Reunion | 593 | 33 | 8 | 0 | 0 | partial |
| S02E04 The Girl in the Fireplace | 644 | 31 | 2 | 0 | 0 | partial |
| S02E05 Rise of the Cybermen | 658 | 41 | 9 | 2 | 0 | partial |
| S02E06 The Age of Steel | 627 | 25 | 2 | 1 | 0 | partial |
| S02E07 The Idiot's Lantern | 578 | 39 | 5 | 0 | 0 | partial |
| S02E08 The Impossible Planet | 668 | 14 | 4 | 0 | 0 | partial |
| S02E09 The Satan Pit | 700 | 16 | 2 | 1 | 0 | partial |
| S02E10 Love & Monsters | 658 | 35 | 9 | 0 | 0 | partial |
| S02E11 Fear Her | 697 | 35 | 7 | 0 | 1 | partial |
| S02E12 Army of Ghosts | 626 | 11 | 2 | 0 | 0 | partial |
| S02E13 Doomsday | 667 | 24 | 1 | 0 | 0 | partial |
| S02E14 The Runaway Bride (Special) | 719 | 32 | 1 | 1 | 0 | partial |
| Doctor Who: The Movie 1996 | 960 | 960 | 6 | 2 | 1 | entire timeline with alternate English reference |

## Episode references and findings

### S01E01 Rose

Automatic screening 1–579. Contextual review 1–579. Cue findings pending verification S01E01-I-207.

Ninth Doctor, Rose Tyler, Jackie Tyler, Mickey Smith, Clive, Auton Mickey, Nestene Consciousness. Distinguish the real Mickey from the replica when deciding who is referenced.

Coverage is complete. 579 of 579 Arabic cues have documented contextual review. The 579 production cues were read in sequence with their local English matches. A speaker-labelled transcript was used to adjudicate disputed turns.

**Arabic Improved** · `ar-improved/S01E01_rose.improved.ar.srt` · 579 cues · 8 HIGH, 1 MEDIUM, 0 LOW.

#### S01E01-I-79 · HIGH · cue 79

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:08:49,237 → 00:08:51,114. Addressee gender.

- Speaker. Rose Tyler. Recipient or referent. Jackie Tyler.
- English reference cue 79. “Oh, that's brilliant, / give it here.”
- Current Arabic. يا للروعة، / أعطني إياها.
- Applied Arabic. يا للروعة، / أعطيني إياها.

Rose asks Jackie to hand over the phone after Jackie relays Debbie's offer. Rose takes it and ends the call. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-1.htm)

#### S01E01-I-86 · HIGH · cue 86

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:09:05,295 → 00:09:07,130. Referent grammatical person.

- Speaker. Jackie Tyler. Recipient or referent. Bev on the phone, speaking about Rose Tyler.
- English reference cue 86. “She was within / seconds of death!”
- Current Arabic. كنت على بُعد ثوانٍ / من الموت!
- Applied Arabic. كانت على بُعد ثوانٍ / من الموت!

Jackie tells Bev how close Rose came to death. The production cue switches from third-person Rose to a first- or second-person verb. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-1.htm)

#### S01E01-I-122 · HIGH · cue 122

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:11:21,598 → 00:11:23,308. Addressee gender.

- Speaker. Ninth Doctor and Rose Tyler. Recipient or referent. Rose Tyler and the Ninth Doctor.
- English reference cue 122. “-What are you doing here? / -I live here.”
- Current Arabic. - ماذا تفعل هنا؟ / - أعيش هنا.
- Applied Arabic. - ماذا تفعلين هنا؟ / - أعيش هنا.

The Doctor is at Rose's front door and asks why she is there. Rose replies that she lives there. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-1.htm)

#### S01E01-I-123 · HIGH · cue 123

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:11:23,600 → 00:11:25,768. Addressee gender.

- Speaker. Ninth Doctor and Rose Tyler. Recipient or referent. Rose Tyler and the Ninth Doctor.
- English reference cue 123. “-What do you do that for? / -'Cause I do!”
- Current Arabic. - ولماذا تفعل هذا؟ / - لأني أفعله!
- Applied Arabic. - ولماذا تفعلين هذا؟ / - لأني أفعله!

The Doctor follows up on Rose's statement that she lives there. The first line is still addressed to Rose. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-1.htm)

#### S01E01-I-207 · MEDIUM · cue 207

- Status. **Pending verification**. The current evidence does not support a production change.

00:15:37,353 → 00:15:41,315. Referent grammatical person.

- Speaker. Ninth Doctor. Recipient or referent. Rose Tyler.
- English reference cue 207. “The thing controlling it projects life / into the arm. Cut off the signal - dead.”
- Current Arabic. الشيء الذي يتحكم به يبث الحياة / في الذراع. اقطعي الإشارة، يموت.
- Proposed Arabic. الشيء الذي يتحكم به يبث الحياة / في الذراع. قطعتُ الإشارة فمات.

Rose asks how the Doctor killed the arm. The cast-labelled transcript gives his own action in the first person. The English SRT also permits reading the fragment as a generic instruction, so verify the spoken wording on the production cut. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-1.htm)

#### S01E01-I-243 · HIGH · cue 243

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:19:18,074 → 00:19:19,116. Addressee gender.

- Speaker. Rose Tyler. Recipient or referent. Mickey Smith.
- English reference cue 243. “ROSE: You're not / coming in.”
- Current Arabic. روز: لن تدخلي.
- Applied Arabic. روز: لن تدخل.

Mickey waits in the car while Rose goes to see Clive. Rose tells Mickey he is staying outside. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-1.htm)

#### S01E01-I-318 · HIGH · cue 318

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:25:05,921 → 00:25:07,673. Addressee gender.

- Speaker. Rose Tyler. Recipient or referent. Auton copy of Mickey Smith.
- English reference cue 318. “Do you think I should / try the hospital?”
- Current Arabic. هل تظنين أن عليّ / تجربة المستشفى؟
- Applied Arabic. هل تظن أن عليّ / تجربة المستشفى؟

Rose asks her apparent boyfriend whether she should try working at the hospital. The listener is Mickey's Auton copy, addressed as Mickey at this point in the scene. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-1.htm)

#### S01E01-I-323 · HIGH · cue 323

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:25:21,020 → 00:25:22,938. Addressee gender.

- Speaker. Rose Tyler. Recipient or referent. Auton copy of Mickey Smith.
- English reference cue 323. “I went and left school / because of him, look where I ended up.”
- Current Arabic. تركت المدرسة بسببه، / وانظري أين انتهى بي الحال.
- Applied Arabic. تركت المدرسة بسببه، / وانظر أين انتهى بي الحال.

Rose is still talking to the Auton Mickey in the restaurant. Her next question invites his response. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-1.htm)

#### S01E01-I-488 · HIGH · cue 488

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:36:24,432 → 00:36:27,227. Addressee gender.

- Speaker. Rose Tyler and Jackie Tyler. Recipient or referent. Jackie Tyler and Rose Tyler.
- English reference cue 488. “-Mum? / -There you are! I was just gonna phone.”
- Current Arabic. - أمي؟ / - ها أنت ذا! كنت سأتصل للتو.
- Applied Arabic. - أمي؟ / - ها أنت ذي! كنت سأتصل للتو.

The scene cuts between Rose in the chamber and Jackie answering her call. Jackie is addressing her daughter in the second line. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-1.htm)

### S01E02 The End of the World

Automatic screening 1–609. Contextual review 1–609. Cue findings pending verification S01E02-I-336.

Ninth Doctor, Rose, Jackie, Jabe, Cassandra, the Steward, Raffalo. Rose calls Jackie alone. The Doctor and Jabe work together at the fan controls.

Full sequential contextual review completed for all 609 cues.

**Arabic Improved** · `ar-improved/S01E02_the_end_of_the_world.improved.ar.srt` · 609 cues · 14 HIGH, 1 MEDIUM, 0 LOW.

- Reviewed cue 262. Rose's phone question to Jackie uses unvocalized أنت, which works for feminine address.

- Reviewed cue 393. Jabe expresses sympathy to the Doctor. The feminine apology is correct.

#### S01E02-I-36 · HIGH · cue 36

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:04:09,708 → 00:04:12,794. Referent number or agreement.

- Speaker. Automated announcement. Recipient or referent. Shuttles five and six.
- English reference cue 48. “AUTOMATED VOICE: Shuttles / five and six now docking.”
- Current Arabic. يهبط الآن المكوكين رقم خمسة وستة
- Applied Arabic. يهبط الآن المكوكان رقم خمسة وستة

The two shuttles are the postverbal subject, so the dual is nominative. The singular verb preceding the subject is appropriate. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-2.htm)

#### S01E02-I-75 · HIGH · cue 75

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:06:09,452 → 00:06:12,205. Addressee number.

- Speaker. The Steward. Recipient or referent. The Doctor and Rose Tyler.
- English reference cue 87. “If you're on board, / we'd better start.”
- Current Arabic. بما أنكم هنا فيجدر بكم البدء
- Applied Arabic. بما أنكما هنا، فمن الأفضل أن نبدأ

The Steward has just checked the Doctor’s invitation for himself and Rose. He addresses that pair and includes himself in who should start. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-2.htm)

#### S01E02-I-76 · HIGH · cue 76

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:06:13,415 → 00:06:15,083. Addressee number.

- Speaker. The Steward. Recipient or referent. The Doctor and Rose Tyler.
- English reference cue 88. “Enjoy.”
- Current Arabic. استمتعوا
- Applied Arabic. استمتعا

The Steward is still speaking to the Doctor and Rose before turning to address the staff. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-2.htm)

#### S01E02-I-123 · HIGH · cue 123

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:09:16,056 → 00:09:18,641. Referent number or agreement.

- Speaker. Cassandra. Recipient or referent. Her father and mother.
- English reference cue 137. “They were born on the Earth”
- Current Arabic. ولدوا على الأرض وكانوا آخر
- Applied Arabic. وُلدا على الأرض وكانا آخر

The previous two cues identify her Texan father and her mother from the Arctic desert. Both verbs refer to those two people. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-2.htm)

#### S01E02-I-125 · HIGH · cue 125

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:09:23,480 → 00:09:28,818. Referent number or agreement.

- Speaker. Cassandra. Recipient or referent. Her father and mother.
- English reference cue 139. “(SNIFFLING) I have come / to honour them and say goodbye.”
- Current Arabic. ... وقد جئت لتكريمهم
- Applied Arabic. ... وقد جئت لتكريمهما

Cassandra is honouring the same two parents named immediately before this cue. The possessive object suffix is dual. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-2.htm)

#### S01E02-I-170 · HIGH · cue 170

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:12:51,062 → 00:12:53,439. Addressee gender.

- Speaker. Rose Tyler. Recipient or referent. Raffalo.
- English reference cue 189. “-So, you're a plumber? / -That's right, miss.”
- Current Arabic. - إذاً، أنت السباك؟
- Applied Arabic. - إذاً، أنت السباكة؟

Rose asks Raffalo, a woman, whether she is the plumber. The Arabic question starts early because the two tracks segment this exchange differently. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-2.htm)

#### S01E02-I-171 · HIGH · cue 171

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:12:54,274 → 00:12:57,527. Addressee gender.

- Speaker. Rose Tyler (second line). Recipient or referent. Raffalo (second line).
- English reference cue 189. “-So, you're a plumber? / -That's right, miss.”
- Current Arabic. لا تصل المياه الساخنة إلىه / - إذاً، أنت السباك؟
- Applied Arabic. لا تصل المياه الساخنة إلىه / - إذاً، أنت السباكة؟

The masculine suffix in the first line still refers to the Face of Boe. Only Rose’s repeated second line refers to Raffalo. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-2.htm)

#### S01E02-I-231 · HIGH · cue 231

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:17:29,882 → 00:17:33,344. Referent grammatical person.

- Speaker. Rose Tyler. Recipient or referent. The Doctor and the TARDIS.
- English reference cues 253, 254, 255. “Your machine gets / inside my head? / It gets inside and it changes my / mind and you didn't even ask. / I didn't think / about it like that.”
- Current Arabic. - تدخل إلى عقلى بدون ان تستأذنى؟
- Applied Arabic. - تدخل إلى عقلى، وأنت لم تستأذنني؟

The machine enters Rose’s mind. Rose then reproaches the Doctor directly for failing to ask her permission. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-2.htm)

#### S01E02-I-270 · HIGH · cue 270

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:19:59,156 → 00:20:02,702. Addressee gender.

- Speaker. The Doctor. Recipient or referent. Rose Tyler.
- English reference cue 296. “If you think that's amazing, / you wanna see the bill.”
- Current Arabic. هل تظنين هذا مذهلاً / انتظري حتى ترى الفاتورة
- Applied Arabic. هل تظنين هذا مذهلاً / انتظري حتى تري الفاتورة

The Doctor directs both the feminine imperative and the following second-person verb at Rose. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-2.htm)

#### S01E02-I-336 · MEDIUM · cue 336

- Status. **Pending verification**. The current evidence does not support a production change.

00:24:17,164 → 00:24:20,709. Speaker gender.

- Speaker. Cassandra. Recipient or referent. Cassandra in childhood.
- English reference cue 368. “That's where I used to live, / when I was a little boy. Down there.”
- Current Arabic. كنت أعيش هناك في طفولتى
- Proposed Arabic. كنت أعيش هناك حين كنت صبيًا

The English and scene transcript explicitly say boy in reference to her childhood. The Arabic makes that reference gender-neutral. Verify whether the neutral wording was an intentional editorial decision before applying; Cassandra’s present-day feminine address is supported. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-2.htm)

#### S01E02-I-402 · HIGH · cue 402

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:29:00,572 → 00:29:02,241. Referent number or agreement.

- Speaker. Jabe. Recipient or referent. Her vines.
- English reference cue 437. “Not supposed to / show them in public.”
- Current Arabic. لا يصح إظهارهم علناً
- Applied Arabic. لا يصح إظهار الأغصان علناً

Jabe replies about the vines she can extend. Naming the inanimate referent avoids a masculine human plural pronoun being read as a reference to people. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-2.htm)

#### S01E02-I-428 · HIGH · cue 428

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:30:42,883 → 00:30:45,927. Addressee gender.

- Speaker. The Doctor (second line). Recipient or referent. Rose Tyler (second line).
- English reference cue 467. “-Let me out! / -Oh, well, it would be you.”
- Current Arabic. أخرجنى / - طبعاً، لابد أن تكون أنت
- Applied Arabic. أخرجنى / - طبعاً، لابد أن تكوني أنت

Rose asks to be let out in the first line. The Doctor recognizes her and replies in the second, which needs feminine second-person تكوني. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-2.htm)

#### S01E02-I-468 · HIGH · cue 468

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:33:31,635 → 00:33:36,640. Referent number or agreement.

- Speaker. Cassandra. Recipient or referent. Guests carrying the mechanical spiders.
- English reference cue 516. “Oh, you all carried them / as gifts, tax-free, past every code-wall.”
- Current Arabic. فكلكم تحملونهم على أنهم هدايا / وبهذا يمرون من اى نظام أمن
- Applied Arabic. فكلكم تحملونها على أنها هدايا / وبهذا تتجاوز أي نظام أمني

The masculine plural addressee in حملتموها is the guests. The inanimate spiders introduced in cue 467 take feminine singular agreement. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-2.htm)

Quality recheck. Keep the original present-tense phrasing while repairing only the agreement with the mechanical spiders.

#### S01E02-I-504 · HIGH · cue 504

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:35:32,339 → 00:35:37,135. Referent number or agreement.

- Speaker. Automated announcement. Recipient or referent. Two minutes.
- English reference cue 554. “Earth-death in two minutes. / Earth-death in two minutes.”
- Current Arabic. باق على موت الأرض 2 دقيقة
- Applied Arabic. بقيت دقيقتان على موت الأرض

This countdown names a two-minute interval. The time unit takes the nominative dual as the subject. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-2.htm)

#### S01E02-I-561 · HIGH · cue 561

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:41:39,789 → 00:41:42,709. Referent number or agreement.

- Speaker. Automated announcement. Recipient or referent. Shuttles four and six.
- English reference cue 623. “AUTOMATED VOICE: / Shuttles four and six departing.”
- Current Arabic. المكوكين رقم 4 و 6 يغادران
- Applied Arabic. المكوكان رقم 4 و 6 يغادران

The preceding nominal subject takes the nominative dual, in agreement with يغادران. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-2.htm)

### S01E03 The Unquiet Dead

Automatic screening 1–736. Contextual review 1–736. Cue findings pending verification S01E03-I-432, S01E03-I-566, S01E03-I-657.

Ninth Doctor, Rose, Charles Dickens, Gwyneth, Mr Sneed, Mrs Peace, the Gelth. The dead hosts and the voices using their bodies can be different referents.

Full sequential contextual review completed for all 736 cues.

**Arabic Improved** · `ar-improved/S01E03_the_unquiet_dead.improved.ar.srt` · 736 cues · 5 HIGH, 2 MEDIUM, 1 LOW.

#### S01E03-I-593 · HIGH · cue 593

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:36:01,743 → 00:36:05,038. Speaker gender.

- Speaker. Charles Dickens. Recipient or referent. Ninth Doctor.
- English reference cue 626. “Doctor, I can't! I'm sorry.”
- Current Arabic. دكتور، لا أستطيع! أنا آسفة.
- Applied Arabic. دكتور، لا أستطيع! أنا آسف.

Dickens apologizes and says the Doctor's new world is too much for him before fleeing. The adjacent command names Gwyneth, who does not deliver this apology. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-3.htm)

- Reviewed cue 585. Sneed's body is speaking after a Gelth enters it. Its first-person report is singular and the following invitation is plural.

- Reviewed cue 625. The Doctor says he is glad to meet Rose in cue 624. Rose replies in cue 625. The masculine predicate in cue 624 is correct.

#### S01E03-I-15 · HIGH · cue 15

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:02:31,902 → 00:02:32,944. Addressee gender.

- Speaker. The Doctor. Recipient or referent. Rose Tyler.
- English reference cue 18. “DOCTOR: Hold that one down!”
- Current Arabic. ثبّت تلك!
- Applied Arabic. ثبّتي تلك!

Rose answers that she is already holding another control. The Doctor then tells her to hold both, using feminine singular in cue 17. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-3.htm)

#### S01E03-I-161 · HIGH · cue 161

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:12:24,077 → 00:12:25,787. Addressee number.

- Speaker. Rose Tyler. Recipient or referent. Sneed and Gwyneth.
- English reference cue 175. “Oi! Leave her alone.”
- Current Arabic. مهلًا! اتركها وشأنها.
- Applied Arabic. مهلًا! اتركاها وشأنها.

Sneed and Gwyneth pick up Mrs Peace’s body together. Rose tells the pair to leave the woman alone, then tells the Doctor she will follow them. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-3.htm)

#### S01E03-I-173 · HIGH · cue 173

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:13:03,950 → 00:13:05,910. Addressee gender and number.

- Speaker. Gabriel Sneed. Recipient or referent. Gwyneth.
- English reference cue 188. “Get her in the hearse! Legs!”
- Current Arabic. أدخلوها في عربة الموتى! / أمسكوا ساقيها!
- Applied Arabic. أدخليها في عربة الموتى! / أمسكي ساقيها!

Sneed has just drugged Rose. Gwyneth is his only conscious helper and has just asked why he did it. He tells her to take Rose by the legs. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-3.htm)

#### S01E03-I-432 · LOW · cue 432

- Status. **Downgraded**. The line is a pun using an idiom. The masculine generic is grammatically possible, and a feminine translation is an editorial interpretation.

00:27:18,178 → 00:27:21,098. Referent gender.

- Speaker. The Doctor. Recipient or referent. Charles Dickens and Gwyneth.
- English reference cue 460. “Now, don't antagonise her. / I love a happy medium.”
- Current Arabic. لا تستفزها الآن. / أنا أحب الوسيط السعيد.
- Proposed Arabic. لا تستفزها الآن. / أفضّل وسيطة سعيدة.

The prohibition is addressed to Dickens. The medium in the second sentence is Gwyneth, whom Dickens has just criticized. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-3.htm)

Quality recheck. The line is a pun using an idiom. The masculine generic is grammatically possible, and a feminine translation is an editorial interpretation.

#### S01E03-I-566 · MEDIUM · cue 566

- Status. **Pending verification**. The current evidence does not support a production change.

00:34:17,305 → 00:34:20,225. Addressee gender and number.

- Speaker. The Gelth. Recipient or referent. Gwyneth.
- English reference cue 598. “Establish the bridge. / Reach out to the void. Let us through!”
- Current Arabic. أقيموا الجسر. / مدوا أيديكم إلى الخواء. دعونا نعبر!
- Proposed Arabic. أقيمي الجسر. / مدّي يديك إلى الخواء. دعينا نعبر!

Gwyneth has just stepped under the arch and starts making the bridge as this is said. The singular reading fits the action, but the English imperative leaves open whether the first command also addresses those helping her. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-3.htm)

#### S01E03-I-621 · HIGH · cue 621

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:37:50,226 → 00:37:51,811. Referent number or agreement.

- Speaker. Rose Tyler. Recipient or referent. Rose Tyler and the Doctor.
- English reference cue 656. “We're gonna become / one of them.”
- Current Arabic. سنصير واحدًا منهم.
- Applied Arabic. سنصبح منهم.

Rose is describing what could happen to both her and the Doctor. A plural subject with واحدًا implies a single resulting person unless phrased distributively. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-3.htm)

#### S01E03-I-657 · MEDIUM · cue 657

- Status. **Downgraded**. The Doctor first calls Rose by name, but both Rose and Dickens leave. The last imperative may include Dickens.

00:39:53,474 → 00:39:55,810. Addressee gender and number.

- Speaker. The Doctor. Recipient or referent. Rose Tyler; Gwyneth is the third-person referent.
- English reference cues 693, 694. “Rose, get out, go now. / I won't leave her while / she's still in danger. Now go!”
- Current Arabic. لن أتركها وهي لا تزال في خطر. / اذهبوا الآن!
- Proposed Arabic. لن أتركها وهي لا تزال في خطر. / اذهبي الآن!

The speaker transcript continues the Doctor’s direct address to Rose from cue 656. Both lines are his. He stays with Gwyneth as Rose leaves with Dickens. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-3.htm)

Quality recheck. The Doctor first calls Rose by name, but both Rose and Dickens leave. The last imperative may include Dickens.

### S01E04 Aliens of London

Automatic screening 1–623. Contextual review 1–623. Cue findings pending verification S01E04-I-48, S01E04-I-240, S01E04-I-328, S01E04-I-417.

Ninth Doctor, Rose, Jackie, Mickey, Harriet Jones, Indra Ganesh, Slitheen in human disguises. Ganesh controls access in both Harriet's corridor scene and the Doctor's briefing scene.

Full sequential contextual review completed for all 623 cues.

**Arabic Improved** · `ar-improved/S01E04_aliens_of_london.improved.ar.srt` · 623 cues · 7 HIGH, 3 MEDIUM, 1 LOW.

#### S01E04-I-27 · HIGH · cue 27

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:02:37,157 → 00:02:39,743. Speaker gender.

- Speaker. Ninth Doctor. Recipient or referent. Rose Tyler.
- English reference cue 33. “You've been gone a whole year. / Sorry! (SIGHS)”
- Current Arabic. لقد غبت عامًا كاملًا. / آسفة!
- Applied Arabic. لقد غبت عامًا كاملًا. / آسف!

The Doctor checks the date and realizes he brought Rose back twelve months late. The scene transcript gives the discovery and apology to him after Jackie's hug. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-4.htm)

#### S01E04-I-240 · MEDIUM · cue 240

- Status. **Pending verification**. The current evidence does not support a production change.

00:16:23,191 → 00:16:26,027. Addressee gender.

- Speaker. Unidentified party guest. Recipient or referent. Unresolved.
- English reference cue 266. “Oi, gorgeous, / come back and join the party!”
- Current Arabic. هيّا يا جميلة، / عودي وانضمي إلى الحفلة!
- Proposed Arabic. هيّا يا جميل، / عد وانضم إلى الحفلة!

The guest is heard offscreen after Rose and the Doctor separate. The transcript places the call as the Doctor walks back to the TARDIS, but does not establish where the guest is looking. Use the masculine address only if playback identifies him as the recipient. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-4.htm)

#### S01E04-I-247 · HIGH · cue 247

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:18:14,468 → 00:18:16,762. Addressee gender.

- Speaker. Harriet Jones. Recipient or referent. Indra Ganesh.
- English reference cue 278. “Damn, you've seen through / my cunning plan.”
- Current Arabic. تبًا، لقد كشفتِ خطتي الماكرة.
- Applied Arabic. تبًا، لقد كشفت خطتي الماكرة.

Harriet is replying to Ganesh after he tells her she still cannot go in. The written kasra explicitly addresses a woman. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-4.htm)

#### S01E04-I-248 · HIGH · cue 248

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:18:16,846 → 00:18:20,683. Speaker and addressee gender.

- Speaker. Indra Ganesh. Recipient or referent. Harriet Jones.
- English reference cue 279. “Hmm. Look, I'm sorry, / it's just impossible.”
- Current Arabic. اسمع، أنا آسفة، / الأمر مستحيل فحسب.
- Applied Arabic. اسمعي، أنا آسف، / الأمر مستحيل فحسب.

Ganesh refuses Harriet access. The masculine imperative and feminine apology reverse both roles. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-4.htm)

#### S01E04-I-547 · HIGH · cue 547

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:39:20,775 → 00:39:22,610. Speaker gender.

- Speaker. Indra Ganesh. Recipient or referent. Ninth Doctor.
- English reference cue 628. “I'm sorry. Your companion / doesn't have clearance.”
- Current Arabic. آسفة. رفيقتك / ليست لديها صلاحية الدخول.
- Applied Arabic. آسف. رفيقتك / ليست لديها صلاحية الدخول.

Ganesh hands the Doctor his ID and explains that Rose lacks clearance. The companion is female, while the speaker giving the apology is male. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-4.htm)

#### S01E04-I-549 · HIGH · cue 549

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:39:23,945 → 00:39:27,282. Speaker gender.

- Speaker. Indra Ganesh. Recipient or referent. Ninth Doctor.
- English reference cue 630. “You're the Code Nine, not her. / I'm sorry, Doctor.”
- Current Arabic. أنت رمز تسعة، لا هي. / آسفة يا دكتور.
- Applied Arabic. أنت رمز تسعة، لا هي. / آسف يا دكتور.

Ganesh repeats the apology in the same clearance exchange after the Doctor objects. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-4.htm)

- Reviewed cue 467. The Slitheen speaking used the Oliver Charles disguise. The line carries the masculine agreement of that persona.

- Reviewed cue 621. The preview command addresses everyone. The plural imperative is correct.

#### S01E04-I-48 · MEDIUM · cue 48

- Status. **Pending verification**. The current evidence does not support a production change.

00:04:09,708 → 00:04:12,669. Referent grammatical person.

- Speaker. Jackie Tyler. Recipient or referent. The Doctor; Rose Tyler is the third-person referent.
- English reference cue 55. “and the next thing I know, / she vanishes off the face of the Earth!”
- Current Arabic. وفي اللحظة التالية، / تختفي عن وجه الأرض!
- Proposed Arabic. وفي اللحظة التالية، / تختفي روز عن وجه الأرض!

Jackie starts by addressing the Doctor and then says Rose disappears. With the subject omitted, تختفي also reads as continuing to address the Doctor. Naming Rose preserves the shift. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-4.htm)

#### S01E04-I-328 · MEDIUM · cue 328

- Status. **Downgraded**. The scene leaves the number of people who acted unidentified. The English shifts from an indefinite individual to they, which permits an expanded group reference.

00:26:52,945 → 00:26:55,322. Referent number or agreement.

- Speaker. The Doctor. Recipient or referent. The unidentified person who modified the pig.
- English reference cues 384, 385. “Now someone's taken a pig, / opened up its brain, stuck bits on, / then they've / strapped it in that ship, made it dive-bomb.”
- Current Arabic. ثم ربطوه بتلك السفينة / وجعلوه يهوي بها.
- Proposed Arabic. ثم ربطه بتلك السفينة / وجعله يهوي بها.

The sentence starts with أحدهم and describes the same agent through several actions. The Arabic clause should either keep that singular agent throughout or introduce a group explicitly. The unknown perpetrators can still be plural later. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-4.htm)

Quality recheck. The scene leaves the number of people who acted unidentified. The English shifts from an indefinite individual to they, which permits an expanded group reference.

#### S01E04-I-417 · LOW · cue 417

- Status. **Downgraded**. The abrupt pronoun shift also occurs in English. The new referent is clear when Jackie describes the blue box, so making the transport explicit is a clarification rather than a confirmed error.

00:31:37,562 → 00:31:42,692. Referent grammatical person.

- Speaker. Jackie Tyler. Recipient or referent. The TARDIS.
- English reference cue 486. “It's a box, a blue box. / She called it a Tardis.”
- Current Arabic. إنه صندوق، صندوق أزرق. / سمته التارديس.
- Proposed Arabic. مركبته صندوق، صندوق أزرق. / سمّته التارديس.

The preceding cue identifies the alien as the Doctor. Jackie now describes his transport. Naming the transport avoids making the masculine pronoun point straight back to the Doctor. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-4.htm)

Quality recheck. The abrupt pronoun shift also occurs in English. The new referent is clear when Jackie describes the blue box, so making the transport explicit is a clarification rather than a confirmed error.

#### S01E04-I-434 · HIGH · cue 434

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:32:53,555 → 00:32:55,307. Addressee gender.

- Speaker. Mickey Smith. Recipient or referent. Rose Tyler.
- English reference cue 504. “Not enough time / to miss me, then.”
- Current Arabic. إذن لم يكن وقتًا كافيًا لتشتاق إليّ.
- Applied Arabic. إذن لم يكن وقتًا كافيًا لتشتاقي إليّ.

Rose has just said that only a few days passed for her. Mickey responds directly to her, and she says that she did miss him. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-4.htm)

#### S01E04-I-558 · HIGH · cue 558

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:39:43,256 → 00:39:44,966. Addressee gender.

- Speaker. Indra Ganesh. Recipient or referent. Harriet Jones.
- English reference cue 639. “You haven't got clearance. / Now leave it!”
- Current Arabic. ليست لديك صلاحية. / دع الأمر الآن!
- Applied Arabic. ليست لديك صلاحية. / دعي الأمر الآن!

Ganesh tells Harriet she cannot enter. The scene transcript distinguishes his direct address to Harriet from his turn to Rose in the next cue. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-4.htm)

### S01E05 World War Three

Automatic screening 1–692. Contextual review 30, 49, 191–192, 205, 208, 257, 272, 277, 304–306, 343, 400, 465, 543, 556, 579, 640, 660.

Ninth Doctor, Rose, Harriet, Mickey, Jackie, Slitheen. The edit cuts between the Cabinet Room and Mickey's flat during the doorbell exchange.

Coverage is partial. 20 of 692 cues have documented contextual review.

**Arabic Improved** · `ar-improved/S01E05_world_war_three.improved.ar.srt` · 692 cues · 4 HIGH, 0 MEDIUM, 0 LOW.

#### S01E05-I-191 · HIGH · cue 191

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:14:47,970 → 00:14:49,138. Speaker gender.

- Speaker. Ninth Doctor. Recipient or referent. Harriet Jones.
- English reference cue 227. “Sorry.”
- Current Arabic. آسفة.
- Applied Arabic. آسف.

Harriet describes bringing Ganesh coffee. The transcript gives the subsequent apology and pivot to equipment to the Doctor, a speaker change after her recollection. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-5.htm)

#### S01E05-I-304 · HIGH · cue 304

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:19:34,090 → 00:19:36,842. Addressee gender.

- Speaker. Mickey Smith. Recipient or referent. Jackie Tyler.
- English reference cue 340. “That's not me. / Go and see who that is.”
- Current Arabic. هذا ليس مني. / اذهب وانظر من الطارق.
- Applied Arabic. هذا ليس مني. / اذهبي وانظري من الطارق.

Mickey sends Jackie to answer the door. Jackie objects that it is three in the morning and later opens it. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-5.htm)

#### S01E05-I-306 · HIGH · cue 306

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:19:38,511 → 00:19:40,012. Addressee gender.

- Speaker. Mickey Smith. Recipient or referent. Jackie Tyler.
- English reference cue 342. “Well, go and tell them that.”
- Current Arabic. حسنًا، اذهب وأخبرهم بذلك.
- Applied Arabic. حسنًا، اذهبي وأخبريهم بذلك.

Mickey answers Jackie's objection with a second instruction to her. Both verbs should agree with that addressee. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-5.htm)

#### S01E05-I-660 · HIGH · cue 660

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:41:38,663 → 00:41:39,831. Speaker gender.

- Speaker. Rose Tyler. Recipient or referent. Mickey Smith.
- English reference cue 721. “Sorry.”
- Current Arabic. آسف.
- Applied Arabic. آسفة.

Rose apologizes and kisses Mickey goodbye after the Doctor gives his decision. The apology is a new turn. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-5.htm)

### S01E06 Dalek

Automatic screening 1–684. Contextual review 39, 232, 239, 251, 472, 491, 503, 505, 573–576, 607, 653, 656, 664.

Ninth Doctor, Rose, Adam Mitchell, Henry van Statten, Diana Goddard, De Maggio, the Dalek. The Dalek targets Van Statten over the torture and asks Rose for orders near the end.

Coverage is partial. 16 of 684 cues have documented contextual review.

**Arabic Improved** · `ar-improved/S01E06_dalek.improved.ar.srt` · 684 cues · 3 HIGH, 0 MEDIUM, 0 LOW.

#### S01E06-I-575 · HIGH · cue 575

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:38:12,624 → 00:38:14,292. Speaker gender.

- Speaker. Henry van Statten. Recipient or referent. Dalek.
- English reference cue 618. “I wanted you better. I'm sorry.”
- Current Arabic. أردتك أن تتحسن. أنا آسفة.
- Applied Arabic. أردتك أن تتحسن. أنا آسف.

The Dalek names Van Statten and asks why he tortured it. Van Statten defends his motives, then apologizes. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-6.htm)

#### S01E06-I-576 · HIGH · cue 576

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:38:14,375 → 00:38:17,879. Speaker gender.

- Speaker. Henry van Statten. Recipient or referent. Dalek.
- English reference cue 619. “I'm so sorry. I swear, I just wanted you to talk!”
- Current Arabic. أنا آسفة جدًا. أقسم إنني أردتك أن تتكلم فحسب!
- Applied Arabic. أنا آسف جدًا. أقسم إنني أردتك أن تتكلم فحسب!

Van Statten continues the same plea until the Dalek replies. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-6.htm)

#### S01E06-I-656 · HIGH · cue 656

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:45:07,288 → 00:45:08,956. Addressee gender.

- Speaker. The Doctor. Recipient or referent. Rose Tyler.
- English reference. “Adam was saying / that all his life, he wanted to see the stars. / Tell him to go and stand outside, then. / He's all on his own, Doctor. And he did help.”
- Current Arabic. قل له إذن أن يخرج ويقف في الخارج.
- Applied Arabic. قولي له إذن أن يخرج ويقف في الخارج.

The Doctor continues his exchange with Rose about Adam. Adam is the third-person referent, not the addressee. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-6.htm)

### S01E07 The Long Game

Automatic screening 1–714. Contextual review 3, 5, 21, 34–35, 41, 61, 63, 123, 174, 231, 314, 369, 424, 467, 549, 601, 636, 670, 672, 685, 701. Cue findings pending verification S01E07-I-34.

Ninth Doctor, Rose, Adam, Cathica, Suki/Eva, the Editor, Adam's mother. In the opening, the Doctor and Rose rehearse before involving Adam. The ending includes a Father's Day preview.

Coverage is partial. 22 of 714 cues have documented contextual review.

**Arabic Improved** · `ar-improved/S01E07_the_long_game.improved.ar.srt` · 714 cues · 3 HIGH, 1 MEDIUM, 0 LOW.

#### S01E07-I-5 · HIGH · cue 5

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:00:32,115 → 00:00:33,700. Addressee gender.

- Speaker. Ninth Doctor. Recipient or referent. Rose Tyler.
- English reference cue 7. “Go try that gate over there! / Off you go.”
- Current Arabic. اذهب وجرّب تلك البوابة هناك! / هيا.
- Applied Arabic. اذهبي وجرّبي تلك البوابة هناك! / هيا.

The Doctor and Rose step out together and rehearse their explanation. Adam is called out of the TARDIS only in the ensuing exchange. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-7.htm)

#### S01E07-I-672 · HIGH · cue 672

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:43:40,952 → 00:43:43,079. Speaker gender.

- Speaker. Rose Tyler. Recipient or referent. Adam Mitchell.
- English reference cue 725. “-0 / - (CHUCKLES) Sorry, I couldn't resist.”
- Current Arabic. آه. / آسف، لم أستطع المقاومة.
- Applied Arabic. آه. / آسفة، لم أستطع المقاومة.

Rose snaps her fingers to open Adam's implant and apologizes. The Doctor starts speaking at the next cue. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-7.htm)

#### S01E07-I-701 · HIGH · cue 701

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:44:55,151 → 00:44:57,612. Addressee gender.

- Speaker. Ninth Doctor. Recipient or referent. Rose Tyler.
- English reference cue 756. “Your wish is my command, / but be careful what you wish for.”
- Current Arabic. أمنيتك أمر، / لكن احذر مما تتمناه.
- Applied Arabic. أمنيتك أمر، / لكن احذري مما تتمنينه.

In the Father's Day preview, the Doctor responds to Rose's request to see her father. Rose's first-person reply describes the day her father died. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-8.htm)

#### S01E07-I-34 · MEDIUM · cue 34

- Status. **Pending verification**. The current evidence does not support a production change.

00:02:48,293 → 00:02:51,672. Addressee gender.

- Speaker. The food-stall vendor. Recipient or referent. One unidentified customer, then the queue.
- English reference. “Somebody there? That's right. What do / you want, love? Keep it moving. / -I'll be with you lot in a minute. Here you are. / -MAN 2: One at a time!”
- Current Arabic. هل هناك أحد؟ صحيح. ماذا تريد يا عزيزتي؟ / تابعوا الحركة.
- Proposed Arabic. هل هناك أحد؟ صحيح. ما طلبك؟ / تابعوا الحركة.

The question combines a masculine verb with a feminine term of address. The following command goes to the queue. The transcript identifies neither the customer nor their gender, so the proposed short question keeps the individual addressee open. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-7.htm)

### S01E08 Father's Day

Automatic screening 1–534. Contextual review 6, 76, 85, 98, 104, 120, 131, 135, 147, 167, 174, 176–178, 182, 214, 237, 248, 268, 280, 327, 329, 354, 368, 388, 407, 413, 432, 436, 455, 461, 534.

Ninth Doctor, adult and infant Rose, Jackie, Pete, Sarah, Stuart, the Reapers. Distinguish adult Rose, her younger self and the younger Jackie during jumps between periods.

Coverage is partial. 32 of 534 cues have documented contextual review.

**Arabic Improved** · `ar-improved/S01E08_fathers_day.improved.ar.srt` · 534 cues · 1 HIGH, 0 MEDIUM, 0 LOW.

#### S01E08-I-388 · HIGH · cue 388

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:28:47,517 → 00:28:48,769. Speaker gender.

- Speaker. Ninth Doctor. Recipient or referent. Rose Tyler.
- English reference cue 403. “I'm sorry.”
- Current Arabic. أنا آسفة.
- Applied Arabic. أنا آسف.

The Doctor apologizes, then tells Rose he was never really going to leave her by herself. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-8.htm)

### S01E09 The Empty Child

Automatic screening 1–537. Contextual review 30–31, 34, 40, 73, 88, 103, 110, 130, 132–134, 136, 141, 143, 153, 158, 175, 203–205, 262, 294, 318, 345, 381, 485, 493.

Ninth Doctor, Rose, Captain Jack, Nancy, Jamie, Dr Constantine and Nancy's group of children. Nancy gives instructions to a crowd first, then addresses the last little girl individually.

Coverage is partial. 28 of 537 cues have documented contextual review.

**Arabic Improved** · `ar-improved/S01E09_the_empty_child.improved.ar.srt` · 537 cues · 4 HIGH, 0 MEDIUM, 0 LOW.

#### S01E09-I-134 · HIGH · cue 134

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:13:41,571 → 00:13:46,159. Speaker and addressee gender.

- Speaker. Rose Tyler. Recipient or referent. Captain Jack Harkness.
- English reference cue 154. “Sorry. There was "hello" twice there. / Dull but, you know, thorough.”
- Current Arabic. آسف. كانت هناك مرحبًا مرتان. / ممل، لكنه دقيق، كما تعلمين.
- Applied Arabic. آسفة. قلت «مرحبًا» مرتين. / مملّ، لكنه دقيق، كما تعلم.

Rose comments on her own repeated greeting after the tractor beam rescue. Jack asks whether she is all right in the next cue. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-9.htm)

#### S01E09-I-203 · HIGH · cue 203

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:17:54,156 → 00:17:58,327. Addressee gender.

- Speaker. Nancy. Recipient or referent. Young girl in Nancy's group.
- English reference cue 224. “Come on, baby, we've got to go. / It's just like a game, just like chasing.”
- Current Arabic. هيا يا صغيري، علينا أن نذهب. / إنها مثل لعبة، مثل المطاردة.
- Applied Arabic. هيا يا صغيرتي، علينا أن نذهب. / إنها مثل لعبة، مثل المطاردة.

The other children leave. The scene direction identifies the last child Nancy urges out as a little girl. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-9.htm)

#### S01E09-I-204 · HIGH · cue 204

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:17:58,452 → 00:18:00,121. Addressee gender.

- Speaker. Nancy. Recipient or referent. Young girl in Nancy's group.
- English reference cue 225. “Take your coat. Go on.”
- Current Arabic. خذ معطفك. هيا.
- Applied Arabic. خذي معطفك. هيا.

Nancy tells the same girl to take her coat before the scene cuts away. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-9.htm)

#### S01E09-I-205 · HIGH · cue 205

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:18:01,163 → 00:18:02,498. Addressee gender.

- Speaker. Nancy. Recipient or referent. Young girl in Nancy's group.
- English reference cue 226. “Go.”
- Current Arabic. اذهب.
- Applied Arabic. اذهبي.

This is the final instruction to the same girl, immediately before the cut. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-9.htm)

### S01E10 The Doctor Dances

Automatic screening 1–670. Contextual review 5, 12–13, 15, 93, 114, 250, 259, 273–274, 286, 292, 306, 321, 327, 332, 336, 362, 374, 385–387, 434–438, 442, 545.

Ninth Doctor, Rose, Captain Jack, Nancy, Jamie, Algy, Jenkins, Jim, Ernie, Dr Constantine. The infected characters repeat the mother's-role language, and Jack's teleport dialogue depends on who is physically present.

Coverage is partial. 29 of 670 cues have documented contextual review. The full production file was screened. Contextual review covered selected exchanges. An end-to-end contextual pass is still pending.

**Arabic Improved** · `ar-improved/S01E10_the_doctor_dances.improved.ar.srt` · 670 cues · 5 HIGH, 0 MEDIUM, 0 LOW.

#### S01E10-I-306 · HIGH · cue 306

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:20:07,623 → 00:20:09,583. Addressee number.

- Speaker. Captain Jack Harkness. Recipient or referent. Rose Tyler and the Ninth Doctor.
- English reference cue 316. “You guys are so sweet.”
- Current Arabic. أنتم لطفاء جدًا.
- Applied Arabic. أنتما لطيفان جدًا.

Jack has just teleported two people, Rose and the Doctor, onto the ship. The line addresses both. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-10.htm)

#### S01E10-I-436 · HIGH · cue 436

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:28:29,791 → 00:28:33,337. Addressee gender.

- Speaker. Nancy. Recipient or referent. Rose Tyler.
- English reference cue 453. “-Mad, you are! / -We have a time travel machine.”
- Current Arabic. - أنت مجنون! / - لدينا آلة للسفر عبر الزمن.
- Applied Arabic. - أنت مجنونة! / - لدينا آلة للسفر عبر الزمن.

Nancy challenges Rose's claim about time travel, and Rose directly answers her. The second line is Rose describing the shared machine. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-10.htm)

#### S01E10-I-442 · HIGH · cue 442

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:28:54,149 → 00:28:56,944. Addressee gender.

- Speaker. Nancy. Recipient or referent. Rose Tyler.
- English reference. “I know how it looks, / it's not the end of the world or anything. / How can you say that? / Look at it. / Listen to me. / I was born in this city.”
- Current Arabic. كيف يمكنك أن تقول ذلك؟ / انظر إليه.
- Applied Arabic. كيف يمكنك أن تقولي ذلك؟ / انظري إليه.

Rose has just told Nancy that the bombing is not the end of the world. Nancy replies directly to her. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-10.htm)

#### S01E10-I-385 · HIGH · cue 385

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:24:29,009 → 00:24:31,345. Addressee gender.

- Speaker. Captain Jack Harkness. Recipient or referent. Rose Tyler.
- English reference. “I've got to know Algy quite well / since I've been in town. / Trust me, you're not his type. / I'll distract him.”
- Current Arabic. ثق بي، لست من النوع الذي يريده.
- Applied Arabic. ثقي بي، لست من النوع الذي يريده.

Rose volunteers to distract Algy. Jack replies that Rose is not his type and says he will distract Algy himself. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-10.htm)

#### S01E10-I-434 · HIGH · cue 434

00:28:22,159 → 00:28:25,621. Addressee gender.

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.
- Speaker. Nancy. Recipient or referent. Rose Tyler.
- Current Arabic. قل لي، هل تظن / أن هناك شيئًا بقي لا أستطيع تصديقه؟
- Applied Arabic. قولي لي، هل تظنين / أن هناك شيئًا بقي لا أستطيع تصديقه؟

Nancy answers Rose at the fence. Rose has just told Nancy about the ambulance and replies again in the following cue. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-10.htm)

### S01E11 Boom Town

Automatic screening 1–668. Contextual review 6, 10, 22, 43, 56, 150, 174, 177, 283, 369, 404, 436, 490, 521, 564, 570, 619.

Ninth Doctor, Rose, Mickey, Captain Jack, Margaret/Blon, Cathy. The four-way roll call changes speakers quickly. The end includes a preview of Bad Wolf.

Coverage is partial. 17 of 668 cues have documented contextual review.

**Arabic Improved** · `ar-improved/S01E11_boom_town.improved.ar.srt` · 668 cues · 0 HIGH, 0 MEDIUM, 0 LOW.

### S01E12 Bad Wolf

Automatic screening 1–665. Contextual review 32, 61, 117, 154, 158, 172, 194, 205, 216, 276, 287, 318, 323, 396, 435, 459, 500, 503–504, 531, 606.

Ninth Doctor, Rose, Jack, Lynda, Pavale, the female Game Station operator, the Controller, Anne Droid. Separate the studio presenters from the operators upstairs.

Coverage is partial. 21 of 665 cues have documented contextual review. The full production file was screened. Contextual review covered selected exchanges. An end-to-end contextual pass is still pending.

**Arabic Improved** · `ar-improved/S01E12_bad_wolf.improved.ar.srt` · 665 cues · 2 HIGH, 0 MEDIUM, 0 LOW.

#### S01E12-I-117 · HIGH · cue 117

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:08:09,572 → 00:08:13,034. Addressee gender.

- Speaker. Female Game Station operator. Recipient or referent. Pavale.
- English reference cue 119. “-Need a word. / -Hold on, let me finish this.”
- Current Arabic. - أريد كلمة. / - انتظري، دعيني أنهي هذا.
- Applied Arabic. - أريد كلمة. / - انتظر، دعني أنهي هذا.

Pavale asks for a word. The woman at the console tells him to wait until she finishes the countdown. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-12.htm)

#### S01E12-I-396 · HIGH · cue 396

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:25:26,400 → 00:25:28,861. Speaker gender.

- Speaker. Female Game Station operator. Recipient or referent. Controller.
- English reference cue 401. “I'm sorry, I was just...”
- Current Arabic. آسف، كنت فقط...
- Applied Arabic. آسفة، كنت فقط...

The woman attempts Archive Six access and apologizes when the Controller reacts. Pavale is a separate speaker in the preceding exchange. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-12.htm)

### S01E13 The Parting of the Ways

Automatic screening 1–530. Contextual review 31, 36, 60, 78, 161, 200, 249, 271–272, 333, 368, 381, 398, 409–410, 428, 441, 524.

Ninth Doctor, Tenth Doctor after regeneration, Rose, Jack, Jackie, Mickey, Lynda, the Dalek Emperor. Jack apologizes in the force-field confrontation.

Coverage is partial. 18 of 530 cues have documented contextual review. The full production file was screened. Contextual review covered selected exchanges. An end-to-end contextual pass is still pending.

**Arabic Improved** · `ar-improved/S01E13_the_parting_of_the_ways.improved.ar.srt` · 530 cues · 1 HIGH, 0 MEDIUM, 0 LOW.

#### S01E13-I-60 · HIGH · cue 60

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:04:20,510 → 00:04:21,762. Speaker gender.

- Speaker. Captain Jack Harkness. Recipient or referent. Ninth Doctor.
- English reference cue 62. “Sorry.”
- Current Arabic. آسفة.
- Applied Arabic. آسف.

Jack qualifies the Doctor's claim about the force field and apologizes after the Doctor tells him he was withholding that detail from the Daleks. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-13.htm)

### S01E14 Born Again (Minisode)

Automatic screening 1–103. Contextual review 1–103. Cue findings pending verification S01E14-I-55, S01E14-I-93.

Rose, the Doctor on either side of regeneration, the Dalek Emperor in the recap, and the TARDIS as a personified ship. Dialogue replayed from Rose helps identify the addressee in the cellar recollection.

Coverage is complete. 103 of 103 Arabic cues have documented contextual review. Whole track read with the repository English SRT. Two candidate issues remain because the English phrasing allows more than one contextual reading.

**Arabic Improved** · `ar-improved/S01E14_born_again_minisode.improved.ar.srt` · 103 cues · 0 HIGH, 2 MEDIUM, 0 LOW.

#### S01E14-I-55 · MEDIUM · cue 55

- Status. **Pending verification**. The current evidence does not support a production change.

00:04:33,640 → 00:04:37,000. Addressee number.

- Speaker. Tenth Doctor. Recipient or referent. Rose Tyler.
- English reference cues 54, 55. “The very first word I ever said to you,” / “trapped in that cellar, / surrounded by shop-window dummies.”
- Current Arabic. حين كنا محاصرين في ذلك القبو، / ومحاطين بدمى واجهات المتاجر.
- Proposed Arabic. حين كنت محاصرة في ذلك القبو، / ومحاطة بدمى واجهات المتاجر.

The recollection likely describes Rose, who was cornered by the mannequins before the Doctor intervened. Both are present when he reaches for her hand, so the plural reading remains possible. [Scene transcript](https://www.chakoteya.net/DoctorWho/27-1.htm)

#### S01E14-I-93 · MEDIUM · cue 93

- Status. **Pending verification**. The current evidence does not support a production change.

00:06:58,520 → 00:07:02,040. Addressee gender.

- Speaker. Tenth Doctor. Recipient or referent. TARDIS.
- English reference cue 93. “My beautiful ship, come on. Faster, atta girl.”
- Current Arabic. سفينتي الجميلة، هيا. أسرع، أحسنت يا فتاتي.
- Proposed Arabic. سفينتي الجميلة، هيا. أسرعي، أحسنت يا فتاتي.

The Doctor personifies his ship using سفينتي الجميلة and يا فتاتي. The correction follows that address if Faster is read as an imperative. The English can also be an elliptical exclamation.

### S01E15 The Christmas Invasion (Special)

Automatic screening 1–782. Contextual review 32, 59, 76, 141, 149, 166, 201, 204, 372, 698, 700, 725, 750.

Tenth Doctor, Rose, Jackie, Mickey, Harriet Jones, Alex, the Sycorax leader. Harriet calls after the Doctor before the wardrobe scene.

Coverage is partial. 13 of 782 cues have documented contextual review. The full production file was screened. Contextual review covered selected exchanges. An end-to-end contextual pass is still pending.

**Arabic Improved** · `ar-improved/S01E15_the_christmas_invasion_special.improved.ar.srt` · 782 cues · 1 HIGH, 0 MEDIUM, 0 LOW.

#### S01E15-I-725 · HIGH · cue 725

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:55:26,698 → 00:55:28,200. Speaker gender.

- Speaker. Harriet Jones. Recipient or referent. Tenth Doctor.
- English reference cue 763. “I'm sorry.”
- Current Arabic. أنا آسف.
- Applied Arabic. أنا آسفة.

Harriet calls after the departing Doctor and apologizes before the cut to his wardrobe. The scene transcript gives the entire turn to her. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-0.htm)

### S02E01 New Earth

Automatic screening 1–660. Contextual review 4, 128, 169, 223, 226, 276, 307, 352, 358, 372, 435–436, 482, 518–519, 523, 595, 608–609, 631, 637, 651.

Tenth Doctor, Rose, Cassandra, Chip, Novice Hame, the Face of Boe, the Duke of Manhattan, hospital staff. Track Cassandra's speech separately from the body she inhabits and the other character's knowledge of the possession.

Coverage is partial. 22 of 660 cues have documented contextual review. The full production file was screened. Contextual review covered selected exchanges. An end-to-end contextual pass is still pending.

**Arabic Improved** · `ar-improved/S02E01_new_earth.improved.ar.srt` · 660 cues · 2 HIGH, 0 MEDIUM, 0 LOW.

#### S02E01-I-276 · HIGH · cue 276

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:18:26,522 → 00:18:29,025. Addressee gender.

- Speaker. Tenth Doctor. Recipient or referent. Cassandra in Rose's body.
- English reference cue 283. “There you are. / Come and look at this patient.”
- Current Arabic. ها أنت ذا. / تعال وانظر إلى هذا المريض.
- Applied Arabic. ها أنت ذي. / تعالي وانظري إلى هذا المريض.

The Doctor shows the patient to the apparent Rose, before he identifies Cassandra's possession. The feminine address works for Rose's presentation and Cassandra's identity. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-1.htm)

#### S02E01-I-435 · HIGH · cue 435

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:29:12,000 → 00:29:14,920. Speaker gender.

- Speaker. Chip and the Tenth Doctor. Recipient or referent. Chip.
- English reference cue 446. “-Mistress! / -I'm sorry, I can't let her escape.”
- Current Arabic. - سيدتي! / - آسفة، لا أستطيع تركها تهرب.
- Applied Arabic. - سيدتي! / - آسف، لا أستطيع تركها تهرب.

Chip calls to his mistress on the first line. The Doctor answers on the second line that he cannot let her escape. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-1.htm)

### S02E02 Tooth and Claw

Automatic screening 1–574. Contextual review 21, 23, 83–84, 93, 102, 105, 145, 256, 295, 319, 352–354, 375, 410, 421, 474, 483, 510, 526, 565, 567.

Tenth Doctor, Rose, Queen Victoria, Sir Robert, Lady Isobel, Flora, Captain Reynolds, Father Angelo. In the post-attack exchange the Doctor addresses Sir Robert and Victoria then speaks to Rose.

Coverage is partial. 23 of 574 cues have documented contextual review.

**Arabic Improved** · `ar-improved/S02E02_tooth_and_claw.improved.ar.srt` · 574 cues · 1 HIGH, 0 MEDIUM, 0 LOW.

#### S02E02-I-353 · HIGH · cue 353

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:30:38,045 → 00:30:41,298. Addressee gender.

- Speaker. Queen Victoria and Rose Tyler. Recipient or referent. Rose Tyler and Queen Victoria.
- English reference cue 389. “-Do you think this funny? / -No, ma'am, I'm sorry.”
- Current Arabic. - هل تظن أن هذا مضحك؟ / - لا يا سيدتي، أنا آسفة.
- Applied Arabic. - هل تظنين أن هذا مضحك؟ / - لا يا سيدتي، أنا آسفة.

Victoria responds to Rose's joke and Rose apologizes. The prior masculine exchange with Sir Robert ends before these two turns. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-2.htm)

### S02E03 School Reunion

Automatic screening 1–593. Contextual review 22, 44, 81, 90, 96, 113, 120, 126, 128, 130, 184, 204, 210, 224–225, 227, 229, 231, 255–256, 307, 309, 323, 368, 374, 395, 482, 514, 531, 533, 542, 567–568.

Tenth Doctor, Rose, Sarah Jane Smith, Mickey, K9, Kenny, Milo, Nina, Finch and the Krillitanes. K9 is identified by masculine forms in the source. Distinguish Kenny's question from the Doctor's answer.

Coverage is partial. 33 of 593 cues have documented contextual review.

**Arabic Improved** · `ar-improved/S02E03_school_reunion.improved.ar.srt` · 593 cues · 8 HIGH, 0 MEDIUM, 0 LOW.

#### S02E03-I-224 · HIGH · cue 224

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:16:58,518 → 00:17:02,063. Addressee number.

- Speaker. Rose Tyler. Recipient or referent. Tenth Doctor and Sarah Jane Smith.
- English reference cue 243. “ROSE: Look, no offence, but can you two / just stop petting for a minute?”
- Current Arabic. روز: اسمع، لا أقصد الإهانة، ولكن هل يمكنكما التوقف عن الملاطفة لدقيقة؟
- Applied Arabic. روز: اسمعا، لا أقصد الإهانة، ولكن هل يمكنكما التوقف عن الملاطفة لدقيقة؟

Rose explicitly addresses the two people tending K9. The same cue uses the dual يمكنكما. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-3.htm)

#### S02E03-I-225 · HIGH · cue 225

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:17:02,146 → 00:17:04,732. Addressee number.

- Speaker. Rose Tyler. Recipient or referent. Tenth Doctor and Sarah Jane Smith.
- English reference cue 244. “Never mind the tin dog, we're busy.”
- Current Arabic. لا تهتموا بالكلب الآلي، نحن مشغولون.
- Applied Arabic. لا تهتما بالكلب الآلي، نحن مشغولون.

Rose continues her instruction about K9 to the same pair in the following cue. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-3.htm)

#### S02E03-I-482 · HIGH · cue 482

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:35:09,482 → 00:35:11,443. Speaker gender.

- Speaker. Kenny and the Tenth Doctor. Recipient or referent. Tenth Doctor and Kenny.
- English reference cue 511. “-Are they my teachers? / -Yeah. I'm sorry.”
- Current Arabic. - هل هؤلاء معلمي؟ / - نعم. أنا آسفة.
- Applied Arabic. - هل هؤلاء معلمي؟ / - نعم. أنا آسف.

Kenny asks whether the creatures are his teachers. The Doctor answers and apologizes. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-3.htm)

#### S02E03-I-531 · HIGH · cue 531

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:40:12,827 → 00:40:14,829. Speaker gender.

- Speaker. Tenth Doctor and Sarah Jane Smith. Recipient or referent. Sarah Jane Smith and the Tenth Doctor.
- English reference cue 566. “-I'm sorry. / -It's all right.”
- Current Arabic. - أنا آسفة. / - لا بأس.
- Applied Arabic. - أنا آسف. / - لا بأس.

The Doctor apologizes for K9's destruction. Sarah Jane answers that it is all right and describes him as a daft metal dog. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-3.htm)

#### S02E03-I-567 · HIGH · cue 567

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:43:07,335 → 00:43:11,089. Speaker gender.

- Speaker. Tenth Doctor. Recipient or referent. Sarah Jane Smith.
- English reference cue 602. “Right, yes, sorry. / I didn't get a chance to ask...”
- Current Arabic. صحيح، نعم، آسفة. لم تتح لي الفرصة لأسأل...
- Applied Arabic. صحيح، نعم، آسف. لم تتح لي الفرصة لأسأل...

The Doctor asks Sarah Jane about her life after leaving the TARDIS and apologizes for not having asked earlier. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-3.htm)

#### S02E03-I-128 · HIGH · cue 128

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:09:11,384 → 00:09:15,638. Addressee gender.

- Speaker. Sarah Jane Smith. Recipient or referent. The Doctor.
- English reference. “So, have you worked here long? / No, it's only my second day.”
- Current Arabic. إذن، هل تعملين هنا منذ فترة طويلة؟
- Applied Arabic. إذن، هل تعمل هنا منذ فترة طويلة؟

Sarah Jane is speaking to the Doctor, who is posing as a teacher. He replies in the next cue. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-3.htm)

#### S02E03-I-229 · HIGH · cue 229

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:17:23,501 → 00:17:25,086. Addressee number.

- Speaker. Mickey Smith. Recipient or referent. Rose Tyler.
- English reference. “Though I have prepared / a little "I was right" dance / that I can show you later. / Two quid, love.”
- Current Arabic. والتي يمكنني أن أريكم إياها لاحقاً.
- Applied Arabic. والتي يمكنني أن أريك إياها لاحقاً.

Mickey and Rose are talking at the counter. He offers to show Rose his dance, then the cashier speaks to her. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-3.htm)

#### S02E03-I-130 · HIGH · cue 130

00:09:18,850 → 00:09:22,896. Addressee gender.

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.
- Speaker. Sarah Jane Smith. Recipient or referent. The Doctor.
- Current Arabic. أوه، أنتِ جديدة إذن؟ فما رأيكِ في المدرسة؟
- Applied Arabic. أوه، أنت جديد إذن؟ فما رأيك في المدرسة؟

Sarah Jane continues her conversation with the Doctor about when he started working at the school. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-3.htm)

### S02E04 The Girl in the Fireplace

Automatic screening 1–644. Contextual review 10, 12, 53, 58, 76, 80–81, 83, 137, 148, 153, 185–186, 208, 245, 285, 292, 308, 312, 345, 357–358, 412, 425, 462, 468, 497, 510, 520–521, 628.

Tenth Doctor, Rose, Mickey, Reinette at several ages, Katherine, Louis XV, clockwork droids. Reinette remains the same referent across the time windows.

Coverage is partial. 31 of 644 cues have documented contextual review.

**Arabic Improved** · `ar-improved/S02E04_the_girl_in_the_fireplace.improved.ar.srt` · 644 cues · 2 HIGH, 0 MEDIUM, 0 LOW.

- Reviewed cue 468. رينيت addresses Rose and includes herself. كلتانا correctly represents two women.
- Reviewed cue 521. Reinette answers the Doctor's question. The feminine أنتِ is appropriate.

#### S02E04-I-185 · HIGH · cue 185

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:13:53,583 → 00:13:56,919. Addressee gender.

- Speaker. The Doctor. Recipient or referent. The horse later named Arthur.
- English reference cue 201. “Will you stop following me? / I'm not your mother.”
- Current Arabic. هل ستتوقفين عن ملاحقتي؟ أنا لست والدتكِ.
- Applied Arabic. هل ستتوقف عن ملاحقتي؟ أنا لست والدتك.

The scene direction identifies the addressee as the horse following the Doctor. The next cue also calls it a horse. The feminine verb had pointed toward Rose after the Doctor called her name. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-4.htm)

#### S02E04-I-81 · HIGH · cue 81

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:05:55,605 → 00:05:58,900. Addressee gender.

- Speaker. Young Reinette (second line). Recipient or referent. The Doctor.
- English reference. “-Okay. That's scary. / -You're scared of a broken clock?”
- Current Arabic. - حسناً. هذا مخيف. / - هل أنت خائفة من ساعة مكسورة؟
- Applied Arabic. - حسناً. هذا مخيف. / - هل أنت خائف من ساعة مكسورة؟

The Doctor says what he sees is scary. Reinette asks him whether a broken clock frightens him. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-4.htm)

### S02E05 Rise of the Cybermen

Automatic screening 1–658. Contextual review 29, 49, 73–75, 80, 89–90, 92, 102–103, 148, 204, 231, 238–240, 243, 245, 248–252, 276, 287, 289, 304, 306, 377, 440, 451, 470, 474–475, 529, 557, 576, 612–613, 628. Cue findings pending verification S02E05-I-306, S02E05-I-475.

Tenth Doctor, Rose, Mickey and Ricky, Jackie and Pete in the parallel world, Rita-Anne, Jake, Lumic, Crane. Mickey interprets the zeppelins and challenges the Doctor. Rose interrupts to leave.

Coverage is partial. 41 of 658 cues have documented contextual review. The full production file was screened. Contextual review covered selected exchanges. An end-to-end contextual pass is still pending.

**Arabic Improved** · `ar-improved/S02E05_rise_of_the_cybermen.improved.ar.srt` · 658 cues · 9 HIGH, 2 MEDIUM, 0 LOW.

#### S02E05-I-49 · HIGH · cue 49

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:04:00,323 → 00:04:02,284. Speaker gender.

- Speaker. Mickey Smith. Recipient or referent. Tenth Doctor.
- English reference cue 51. “I'm fine, I'm okay, sorry, yeah.”
- Current Arabic. أنا بخير، أنا بخير، آسفة، نعم.
- Applied Arabic. أنا بخير، أنا بخير، آسف، نعم.

The Doctor checks on Rose and Mickey after the crash. Mickey is the person who replies that he is fine. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-5.htm)

#### S02E05-I-73 · HIGH · cue 73

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:05:30,747 → 00:05:33,166. Speaker gender.

- Speaker. Mickey Smith. Recipient or referent. Tenth Doctor.
- English reference cue 75. “Am I right? Like a parallel Earth / only they've got zeppelins?”
- Current Arabic. هل أنا محقة؟ مثل أرض موازية فقط لديهم مناطيد زبلن؟
- Applied Arabic. هل أنا محق؟ مثل أرض موازية فقط لديهم مناطيد زبلن؟

Mickey proposes the parallel-Earth explanation after they see the zeppelins. Rose separately brings up her father. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-5.htm)

#### S02E05-I-74 · HIGH · cue 74

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:05:33,250 → 00:05:35,627. Speaker gender.

- Speaker. Mickey Smith and the Tenth Doctor. Recipient or referent. Tenth Doctor and Mickey Smith.
- English reference cue 76. “-Am I right? I'm right, aren't I? / -Must be.”
- Current Arabic. - هل أنا محقة؟ أنا محقة، أليس كذلك؟ / - لابد من ذلك.
- Applied Arabic. - هل أنا محق؟ أنا محق، أليس كذلك؟ / - لابد من ذلك.

Mickey repeats his question, then the Doctor answers on the second line. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-5.htm)

#### S02E05-I-250 · HIGH · cue 250

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:17:30,132 → 00:17:32,385. Speaker gender.

- Speaker. Rose Tyler. Recipient or referent. Tenth Doctor and Mickey Smith.
- English reference cue 256. “I'm sorry, I've got to go.”
- Current Arabic. أنا آسف، يجب أن أذهب.
- Applied Arabic. أنا آسفة، يجب أن أذهب.

Rose apologizes and leaves to see her family, interrupting Mickey's complaint. Mickey replies to the Doctor next. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-5.htm)

#### S02E05-I-251 · HIGH · cue 251

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:17:34,470 → 00:17:37,223. Addressee gender.

- Speaker. Mickey Smith. Recipient or referent. Tenth Doctor.
- English reference cue 257. “Go on, then. There's no choice, is there?”
- Current Arabic. اذهبي، إذن. لا يوجد خيار، أليس كذلك؟
- Applied Arabic. اذهب، إذن. لا يوجد خيار، أليس كذلك؟

Mickey tells the Doctor he can go after Rose. The next line contrasts the two companions as possible people for the Doctor to follow. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-5.htm)

#### S02E05-I-252 · HIGH · cue 252

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:17:37,306 → 00:17:41,310. Addressee gender.

- Speaker. Mickey Smith. Recipient or referent. Tenth Doctor.
- English reference cue 258. “You can only chase after one of us / and it's never gonna be me, is it?”
- Current Arabic. يمكنكِ فقط ملاحقة واحد منا ولن يكون أنا أبداً، أليس كذلك؟
- Applied Arabic. لا يمكنك ملاحقة أكثر من واحد منا، ولن أكون أنا من تلاحقه، أليس كذلك؟

Mickey is still telling the Doctor he can follow only one companion. The explicit feminine kasra misidentifies the recipient. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-5.htm)

#### S02E05-I-304 · HIGH · cue 304

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:22:13,082 → 00:22:16,168. Addressee gender.

- Speaker. Rose Tyler. Recipient or referent. Tenth Doctor.
- English reference cue 313. “Oi, they're not my lot. / Different world, remember?”
- Current Arabic. هاي، إنهم ليسوا فريقي. عالم مختلف، ألا تتذكرين؟
- Applied Arabic. هاي، إنهم ليسوا فريقي. عالم مختلف، ألا تتذكر؟

Rose tells the Doctor the people of the parallel world are not her people, after the Doctor comments on human upgrades. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-5.htm)

#### S02E05-I-306 · MEDIUM · cue 306

- Status. **Pending verification**. The current evidence does not support a production change.

00:22:19,421 → 00:22:21,298. Addressee gender.

- Speaker. Tenth Doctor. Recipient or referent. Rose Tyler.
- English reference cue 315. “Oh, look at that.”
- Current Arabic. أوه، انظر إلى ذلك.
- Proposed Arabic. أوه، انظري إلى ذلك.

The Doctor has just been speaking to Rose and points out a Cybus Industries connection. The words can also be a free-standing exclamation during the discovery. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-5.htm)

#### S02E05-I-475 · MEDIUM · cue 475

- Status. **Pending verification**. The current evidence does not support a production change.

00:33:26,880 → 00:33:28,340. Speaker gender.

- Speaker. Probably the Tenth Doctor. Recipient or referent. Rose Tyler.
- English reference cue 492. “Sorry.”
- Current Arabic. آسفة.
- Proposed Arabic. آسف.

The Doctor laughs after Jackie calls her pet dog Rose, and the apology follows. The speaker-labelled transcript records the laugh and leaves out the one-word apology. Playback can resolve the remaining uncertainty. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-5.htm)

#### S02E05-I-529 · HIGH · cue 529

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:37:49,058 → 00:37:51,019. Speaker gender.

- Speaker. Rose Tyler. Recipient or referent. Pete Tyler.
- English reference cue 551. “That's it, sorry. Yeah.”
- Current Arabic. هذا كل شيء، آسف. نعم.
- Applied Arabic. هذا كل شيء، آسفة. نعم.

Rose has just misquoted Pete's advert. Pete corrects the slogan and Rose apologizes before asking about his marriage. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-5.htm)

#### S02E05-I-289 · HIGH · cue 289

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:20:43,826 → 00:20:46,996. Addressee gender.

- Speaker. Rose Tyler (first line). Recipient or referent. The Doctor; Mickey’s grandmother is the third-person referent.
- English reference. “-Do you think she's still alive? His gran? / -Could be.”
- Current Arabic. - هل تعتقدين أنها لا تزال على قيد الحياة؟ جدته؟ / - قد تكون كذلك.
- Applied Arabic. - هل تعتقد أنها لا تزال على قيد الحياة؟ جدته؟ / - قد تكون كذلك.

Rose asks the Doctor if Mickey’s gran is alive in this world. The Doctor answers the question in the second line. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-5.htm)

### S02E06 The Age of Steel

Automatic screening 1–627. Contextual review 4, 6, 16, 18, 29, 32, 44, 133, 135, 142, 166–167, 180, 330, 410, 417, 431, 448, 466, 490, 500, 518, 540, 574–575. Cue findings pending verification S02E06-I-518.

Tenth Doctor, Rose, Mickey/Ricky, Pete, Jackie, Jake, Mrs Moore, Lumic, the converted Sally. The recap includes Mickey's line from Rise of the Cybermen.

Coverage is partial. 25 of 627 cues have documented contextual review.

**Arabic Improved** · `ar-improved/S02E06_the_age_of_steel.improved.ar.srt` · 627 cues · 2 HIGH, 1 MEDIUM, 0 LOW.

#### S02E06-I-4 · HIGH · cue 4

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:00:10,594 → 00:00:11,762. Speaker gender.

- Speaker. Mickey Smith. Recipient or referent. Tenth Doctor.
- English reference cue 4. “Am I right? I'm right, aren't I?”
- Current Arabic. هل أنا محقة؟ أنا محقة، أليس كذلك؟
- Applied Arabic. هل أنا محق؟ أنا محق، أليس كذلك؟

The recap repeats Mickey's parallel-Earth dialogue from Rise of the Cybermen. The subsequent line about a living father is Rose's separate turn. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-5.htm)

#### S02E06-I-135 · HIGH · cue 135

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:08:06,611 → 00:08:08,238. Speaker gender.

- Speaker. Mickey Smith. Recipient or referent. The Doctor and Rose Tyler; Ricky is the third-person referent.
- English reference. “Jake, distract them, go right, I'll go left. / We'll meet back at Bridge Street. Move. / I'm going with him. / Come on. Let's go.”
- Current Arabic. أنا ذاهبة معه.
- Applied Arabic. أنا ذاهب معه.

Mickey says he will go with Ricky. Rose uses a similar line later when she goes with Pete, but the neighboring turns place this one with Mickey. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-6.htm)

#### S02E06-I-518 · MEDIUM · cue 518

- Status. **Pending verification**. The current evidence does not support a production change.

00:37:24,784 → 00:37:28,288. Addressee number.

- Speaker. Mickey Smith. Recipient or referent. Rose Tyler and possibly the other people on the roof.
- English reference. “Mickey, where did you learn to fly that thing? / PlayStation. Just hold on, Rose. / I'm coming to get you.”
- Current Arabic. بلاي ستيشن. فقط تمسكي يا "روز". أنا قادم لإخراجكم.
- Proposed Arabic. بلاي ستيشن. فقط تمسكي يا "روز". أنا قادم لإخراجك.

Mickey continues his direct radio reply to Rose after telling her by name to hold on. He is also coming for the group, so the plural remains a possible reading. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-6.htm)

### S02E07 The Idiot's Lantern

Automatic screening 1–578. Contextual review 30, 38, 75–76, 83–84, 109, 116, 126, 128, 134, 138, 159, 215–219, 226, 231, 251, 255–256, 261–264, 314, 357, 372, 377, 429–430, 434, 448, 455, 508, 543, 553.

Tenth Doctor, Rose, Tommy, Eddie, Rita, Tommy's grandmother, Mr Magpie, the Wire. The Wire is an entity using a woman's image. Grammatical gender can follow the noun or the personified role.

Coverage is partial. 39 of 578 cues have documented contextual review. The full production file was screened. Contextual review covered selected exchanges. An end-to-end contextual pass is still pending.

**Arabic Improved** · `ar-improved/S02E07_the_idiots_lantern.improved.ar.srt` · 578 cues · 5 HIGH, 0 MEDIUM, 0 LOW.

#### S02E07-I-128 · HIGH · cue 128

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:10:46,813 → 00:10:48,481. Addressee number.

- Speaker. Eddie Connolly. Recipient or referent. Tenth Doctor and Rose Tyler.
- English reference cue 142. “Who are you, then?”
- Current Arabic. من أنتم إذن؟
- Applied Arabic. من أنتما إذن؟

Eddie opens the door to the Doctor and Rose. The pair arrive and the Doctor replies using we. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-7.htm)

#### S02E07-I-217 · HIGH · cue 217

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:16:17,310 → 00:16:20,855. Addressee gender.

- Speaker. Eddie Connolly. Recipient or referent. Rose Tyler.
- English reference cue 236. “You! Get the hell out of my house!”
- Current Arabic. أنت! اخرج بحق الجحيم من منزلي!
- Applied Arabic. أنت! اخرجي بحق الجحيم من منزلي!

Eddie orders Rose out after she questions what happened to Tommy's grandmother. Rose replies that she is leaving and bids farewell to the family. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-7.htm)

- Reviewed cue 430. The speaker introduces the Wire in its personified female guise. Both referential framings are possible, so the feminine version stays.

#### S02E07-I-83 · HIGH · cue 83

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:07:28,365 → 00:07:30,951. Speaker gender.

- Speaker. Rose Tyler. Recipient or referent. The Doctor.
- English reference. “I'm surprised they didn't turn back / and arrest you for reckless driving. / Have you actually passed your test?”
- Current Arabic. أنا متفاجئ من أنهم لم يعودوا ويعتقلوك بسبب القيادة المتهورة.
- Applied Arabic. أنا متفاجئة من أنهم لم يعودوا ويعتقلوك بسبب القيادة المتهورة.

Rose is the passenger on the scooter. She continues by asking the Doctor if he has passed his driving test. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-7.htm)

#### S02E07-I-218 · HIGH · cue 218

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:16:20,938 → 00:16:24,859. Speaker gender.

- Speaker. Rose Tyler. Recipient or referent. Tommy Connolly and his family.
- English reference. “You! Get the hell out of my house! / I'm going. I'm done. / Nice to meet you, Tommy.”
- Current Arabic. أنا ذاهب. لقد انتهيت. سعدت بلقائك يا "تومي".
- Applied Arabic. أنا ذاهبة. لقد انتهيت. سعدت بلقائك يا "تومي".

Rose responds after Eddie tells her to leave. She then says goodbye to Tommy and Mrs Connolly. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-7.htm)

#### S02E07-I-255 · HIGH · cue 255

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:21:27,703 → 00:21:30,331. Addressee gender.

- Speaker. Rose Tyler. Recipient or referent. Mr Magpie.
- English reference. “I knew I'd be found out. / All right, then, just you and me. / You gonna come clean, then? / What's really in it for you?”
- Current Arabic. حسناً إذن، أنا وأنتِ فقط.
- Applied Arabic. حسناً إذن، أنا وأنت فقط.

Magpie locks the shop door. Rose speaks to him before the Wire addresses her from the television. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-7.htm)

### S02E08 The Impossible Planet

Automatic screening 1–668. Contextual review 2, 8, 213, 253, 255, 270, 295, 367, 487, 491, 562, 583, 596, 664.

Tenth Doctor, Rose, Ida Scott, Zachary Cross Flane, Jefferson, Danny, Toby, Scooti, the Ood. Early scenes alternate between the Doctor, Rose and door announcements.

Coverage is partial. 14 of 668 cues have documented contextual review.

**Arabic Improved** · `ar-improved/S02E08_the_impossible_planet.improved.ar.srt` · 668 cues · 4 HIGH, 0 MEDIUM, 0 LOW.

#### S02E08-I-8 · HIGH · cue 8

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:00:39,206 → 00:00:42,125. Speaker gender.

- Speaker. Rose Tyler. Recipient or referent. Tenth Doctor.
- English reference cue 9. “Glad we're indoors. / Sounds like a storm out there.”
- Current Arabic. أنا سعيد لأننا في الداخل. يبدو أن هناك عاصفة في الخارج.
- Applied Arabic. أنا سعيدة لأننا في الداخل. يبدو أن هناك عاصفة في الخارج.

Rose comments on the storm between the Doctor's explanation of the base and the automatic door announcements. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-8.htm)

#### S02E08-I-255 · HIGH · cue 255

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:15:26,843 → 00:15:28,511. Addressee gender.

- Speaker. Tenth Doctor. Recipient or referent. Rose Tyler.
- English reference cue 259. “Look down.”
- Current Arabic. انظر للأسفل.
- Applied Arabic. انظري للأسفل.

Rose looks through the porthole, and the Doctor directs her gaze down toward the collapsed section. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-8.htm)

#### S02E08-I-2 · HIGH · cue 2

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:00:15,933 → 00:00:19,311. Addressee gender.

- Speaker. Rose Tyler (second line). Recipient or referent. The Doctor (second line); the TARDIS is the first-line referent.
- English reference cue 3. “-Indigestion. Like she didn't want to land. / -If you think there's gonna be trouble,”
- Current Arabic. - عسر هضم. كأنها لم تكن ترغب في الهبوط. / - إذا كنتِ تعتقدين أن هناك مشكلة ستحدث،
- Applied Arabic. - عسر هضم. كأنها لم تكن ترغب في الهبوط. / - إذا كنت تعتقد أن هناك مشكلة ستحدث،

The Doctor describes the TARDIS using feminine agreement. Rose replies to him in the second line and suggests they leave if he expects trouble. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-8.htm)

#### S02E08-I-213 · HIGH · cue 213

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:13:11,374 → 00:13:13,751. Addressee gender.

- Speaker. The Doctor. Recipient or referent. Toby Zed.
- English reference. “I saw that lettering written on the wall, / did you do that? / I copied it from fragments / we found unearthed by the drilling,”
- Current Arabic. رأيت تلك الحروف المكتوبة على الجدار، هل فعلتِ ذلك؟
- Applied Arabic. رأيت تلك الحروف المكتوبة على الجدار، هل فعلت ذلك؟

The Doctor questions Toby about the writing. Toby explains his work on the text in the next turn. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-8.htm)

### S02E09 The Satan Pit

Automatic screening 1–700. Contextual review 68, 212, 309, 324, 326, 370, 380, 480, 482, 526, 538, 549–550, 603, 627, 698. Cue findings pending verification S02E09-I-627.

Tenth Doctor, Rose, Ida, Zach, Jefferson, Danny, Toby and the Beast. Radio scenes can switch speaker mid-exchange, notably when Zach takes the microphone.

Coverage is partial. 16 of 700 cues have documented contextual review. The full production file was screened. Contextual review covered selected exchanges. An end-to-end contextual pass is still pending.

**Arabic Improved** · `ar-improved/S02E09_the_satan_pit.improved.ar.srt` · 700 cues · 2 HIGH, 1 MEDIUM, 0 LOW.

#### S02E09-I-480 · HIGH · cue 480

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:30:37,794 → 00:30:38,920. Speaker gender.

- Speaker. Zachary Cross Flane. Recipient or referent. Ida Scott.
- English reference cue 488. “I'm sorry.”
- Current Arabic. أنا آسفة.
- Applied Arabic. أنا آسف.

Zach takes the microphone from Rose and apologizes to Ida before explaining that they cannot reach her. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-9.htm)

- Reviewed cue 603. أسدينا is a feminine singular imperative with a first-person plural object suffix. It is appropriate for Rose.

#### S02E09-I-627 · MEDIUM · cue 627

- Status. **Pending verification**. The current evidence does not support a production change.

00:42:21,205 → 00:42:25,835. Addressee number.

- Speaker. Zachary Cross Flane. Recipient or referent. Rose Tyler or the crew aboard the shuttle.
- English reference. “-I'm the sin and the fear and the darkness! / -It's him! / Stay where you are. The ship's not stable. / What is he? What the hell is he?”
- Current Arabic. ابقِ مكانكِ. السفينة ليست مستقرة. ما هو؟ ماذا يكون بحق الجحيم؟
- Proposed Arabic. الزموا أماكنكم. السفينة ليست مستقرة. ما هو؟ ماذا يكون بحق الجحيم؟

The command follows Danny and Rose reacting to Toby inside the shuttle. It may be a shipwide instruction, but Zach could also be replying directly to Rose. Confirm the intended audience before changing the number. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-9.htm)

#### S02E09-I-309 · HIGH · cue 309

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:18:46,292 → 00:18:49,462. Addressee gender.

- Speaker. Danny Bartock (second line). Recipient or referent. Rose Tyler.
- English reference. “-Danny! / -Hold on, just conforming. / Danny, we've got to go now. Come on.”
- Current Arabic. - "داني"! / - انتظر، أقوم بالتأكيد فقط.
- Applied Arabic. - "داني"! / - انتظري، أقوم بالتأكيد فقط.

Rose calls Danny. Danny replies to her before Jefferson separately tells him it is time to leave. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-9.htm)

### S02E10 Love & Monsters

Automatic screening 1–658. Contextual review 13–16, 39, 64, 72, 93, 178, 209, 281, 283, 322, 329, 337, 383, 385, 408, 436, 449, 453, 467, 490, 495, 500, 515–517, 523–525, 604, 626, 654, 656.

Elton Pope, Ursula Blake, Jackie, Rose, the Doctor, Victor Kennedy/Abzorbaloff and LINDA members. The Fear Her preview introduces a second set of speakers, including Trish and Rose.

Coverage is partial. 35 of 658 cues have documented contextual review. The full production file was screened. Contextual review covered selected exchanges. An end-to-end contextual pass is still pending.

**Arabic Improved** · `ar-improved/S02E10_love_and_monsters.improved.ar.srt` · 658 cues · 9 HIGH, 0 MEDIUM, 0 LOW.

#### S02E10-I-385 · HIGH · cue 385

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:26:30,255 → 00:26:34,176. Addressee gender.

- Speaker. Elton Pope. Recipient or referent. Jackie Tyler.
- English reference cue 403. “You're right, it is a bit hot, / but it's about to get hotter.”
- Current Arabic. أنت محق، الجو حار بعض الشيء، لكنه على وشك أن يصبح أكثر حرارة.
- Applied Arabic. أنت محقة، الجو حار بعض الشيء، لكنه على وشك أن يصبح أكثر حرارة.

Elton returns from the bathroom and echoes Jackie's comment about the heat. She is on the phone when he says it, and those words are directed toward her. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-10.htm)

#### S02E10-I-516 · HIGH · cue 516

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:34:46,543 → 00:34:50,422. Addressee gender.

- Speaker. Victor Kennedy / Abzorbaloff. Recipient or referent. Ursula Blake.
- English reference cue 537. “Look at me, / I'm such a slow and clumsy beast.”
- Current Arabic. انظر إلي، أنا وحش بطيء وأخرق جداً.
- Applied Arabic. انظري إلي، أنا وحش بطيء وأخرق جداً.

Ursula raises Victor's cane and threatens to hit him. He begs her to stop and asks her to look at him. The masculine words for the monster himself are appropriate. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-10.htm)

#### S02E10-I-525 · HIGH · cue 525

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:35:18,575 → 00:35:22,203. Speaker gender.

- Speaker. Ursula Blake. Recipient or referent. Elton Pope.
- English reference cue 546. “I'm so sorry you can't touch me.”
- Current Arabic. أنا آسف جداً لأنك لا تستطيع لمسني.
- Applied Arabic. أنا آسفة جداً لأنك لا تستطيع لمسني.

Ursula apologizes to Elton as the Abzorbaloff absorbs her. Elton, who is speaking to her in adjacent cues, is the addressee. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-10.htm)

#### S02E10-I-654 · HIGH · cue 654

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:45:58,214 → 00:45:59,882. Addressee gender.

- Speaker. Trish Webber. Recipient or referent. Rose Tyler.
- English reference cue 688. “These? They're kids' pictures. Now get out!”
- Current Arabic. هذه؟ إنها رسومات أطفال. الآن اخرج!
- Applied Arabic. هذه؟ إنها رسومات أطفال. الآن اخرجي!

The next-episode preview reuses Trish's argument from Fear Her. She is ordering Rose out of her home. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-11.htm)

#### S02E10-I-656 · HIGH · cue 656

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:46:01,509 → 00:46:03,594. Addressee gender.

- Speaker. Rose Tyler and Trish Webber. Recipient or referent. Trish Webber and Rose Tyler.
- English reference cue 690. “-She's using it to snatch the kids. / -Get out!”
- Current Arabic. - إنها تستخدمها لخطف الأطفال. / - اخرج!
- Applied Arabic. - إنها تستخدمها لخطف الأطفال. / - اخرجي!

The same Fear Her preview pairs Rose's explanation with Trish's repeated order to Rose. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-11.htm)

#### S02E10-I-281 · HIGH · cue 281

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:20:34,024 → 00:20:38,112. Addressee gender.

- Speaker. Jackie Tyler. Recipient or referent. Elton Pope.
- English reference. “Excuse me, luv, you couldn't give us a quid / for two fifties, could you? / Yeah. Just...”
- Current Arabic. عذراً يا عزيزتي، ألا يمكنكِ إعطاؤنا جنيهاً مقابل خمسينين، أليس كذلك؟
- Applied Arabic. عذراً يا عزيزي، ألا يمكنك إعطاؤنا جنيهاً مقابل نصفَي جنيه، أليس كذلك؟

Jackie addresses Elton, who hands her change. Both the term of address and the explicit kasra currently indicate a woman. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-10.htm)

#### S02E10-I-14 · HIGH · cue 14

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:02:37,991 → 00:02:40,869. Addressee gender.

- Speaker. Rose Tyler (second line). Recipient or referent. The Doctor.
- English reference. “-Wrong one! You made it worse! / -You said blue. / I said not blue!”
- Current Arabic. - السلك الخاطئ! لقد جعلت الأمر أسوأ! / - لقد قلتِ أزرق.
- Applied Arabic. - السلك الخاطئ! لقد جعلت الأمر أسوأ! / - لقد قلتَ أزرق.

The Doctor tells Rose she used the wrong thing. Rose disputes the Doctor's earlier instruction, and he clarifies it immediately after. The first-line wording is outside this finding. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-10.htm)

#### S02E10-I-515 · HIGH · cue 515

00:34:43,790 → 00:34:46,459. Addressee gender.

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.
- Speaker. Victor Kennedy. Recipient or referent. Ursula Blake.
- Current Arabic. أوه! أوه! لا، لا، أرجوك لا تضربني!
- Applied Arabic. أوه! أوه! لا، لا، أرجوك لا تضربيني!

Ursula raises Victor’s cane. Victor asks Ursula directly not to hit him. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-10.htm)

#### S02E10-I-517 · HIGH · cue 517

00:34:50,505 → 00:34:52,591. Addressee gender.

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.
- Speaker. Victor Kennedy. Recipient or referent. Ursula Blake.
- Current Arabic. أرجوك لا تضربني.
- Applied Arabic. أرجوك لا تضربيني.

Victor repeats the same plea while Ursula is still holding the cane. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-10.htm)

### S02E11 Fear Her

Automatic screening 1–697. Contextual review 115, 142, 155, 169, 193, 228, 230, 245–247, 250–251, 260, 265, 282, 301–302, 307, 311, 329, 346, 387, 406, 409–410, 461, 502–503, 534, 562, 575–576, 580, 618, 669. Cue findings pending verification S02E11-I-406.

Tenth Doctor, Rose, Chloe, Trish, the Isolus, Kel, Maeve, Chloe's father in the drawing and the torch-route policeman. Identify calls through the bedroom door by their named recipient.

Coverage is partial. 35 of 697 cues have documented contextual review. The full production file was screened. Contextual review covered selected exchanges. An end-to-end contextual pass is still pending.

**Arabic Improved** · `ar-improved/S02E11_fear_her.improved.ar.srt` · 697 cues · 7 HIGH, 0 MEDIUM, 1 LOW.

#### S02E11-I-246 · HIGH · cue 246

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:17:00,102 → 00:17:03,397. Speaker gender.

- Speaker. Trish Webber and Rose Tyler. Recipient or referent. Rose Tyler and Trish Webber.
- English reference cue 272. “-Chloe's dad died a year ago. / -I'm sorry.”
- Current Arabic. - توفي والد كلوي قبل عام. / - أنا آسف.
- Applied Arabic. - توفي والد كلوي قبل عام. / - أنا آسفة.

Trish explains that Chloe's father died. Rose responds with the apology. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-11.htm)

#### S02E11-I-247 · HIGH · cue 247

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:17:04,315 → 00:17:05,900. Addressee gender.

- Speaker. Trish Webber. Recipient or referent. Rose Tyler.
- English reference cue 273. “You wouldn't be if you'd known him.”
- Current Arabic. لما كنت آسفًا لو عرفته.
- Applied Arabic. لما كنت آسفة لو عرفته.

Trish replies to Rose's apology about the death. The adjective, unlike the unvocalized verb, is explicitly masculine. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-11.htm)

#### S02E11-I-302 · HIGH · cue 302

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:21:18,986 → 00:21:20,404. Addressee gender.

- Speaker. Trish Webber. Recipient or referent. Rose Tyler.
- English reference cue 330. “Get out of my house.”
- Current Arabic. اخرج من بيتي.
- Applied Arabic. اخرجي من بيتي.

Trish asks who allowed Rose to enter Chloe's room and tells Rose to leave. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-11.htm)

#### S02E11-I-307 · HIGH · cue 307

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:21:27,328 → 00:21:29,205. Addressee gender.

- Speaker. Trish Webber. Recipient or referent. Rose Tyler.
- English reference cue 335. “And these? They're kid's pictures. / Now get out!”
- Current Arabic. وهذه؟ إنها رسومات أطفال. / والآن اخرج!
- Applied Arabic. وهذه؟ إنها رسومات أطفال. / والآن اخرجي!

Trish rejects Rose's explanation of the drawings and repeats her instruction to Rose. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-11.htm)

#### S02E11-I-311 · HIGH · cue 311

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:21:36,712 → 00:21:38,714. Addressee gender.

- Speaker. Trish Webber and Rose Tyler. Recipient or referent. Rose Tyler and Trish Webber.
- English reference cue 339. “-Get out. / -Have you seen those drawings move?”
- Current Arabic. - اخرج. / - هل رأيت تلك الرسومات تتحرك؟
- Applied Arabic. - اخرجي. / - هل رأيت تلك الرسومات تتحرك؟

Trish issues the same instruction a third time. Rose replies on the second line. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-11.htm)

#### S02E11-I-503 · HIGH · cue 503

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:32:10,679 → 00:32:13,849. Addressee gender.

- Speaker. Kel. Recipient or referent. Rose Tyler.
- English reference cue 538. “Beautiful. So, you tell me / why the other one's got a lump in it”
- Current Arabic. رائع. إذن أخبرني / لماذا في الآخر كتلة
- Applied Arabic. رائع. إذن أخبريني / لماذا في الآخر كتلة

Kel points out a lump despite his own roadwork and asks Rose to explain it. She then tells him to write a book about tarmacking. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-11.htm)

#### S02E11-I-575 · HIGH · cue 575

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:36:29,938 → 00:36:32,232. Speaker gender.

- Speaker. Policeman and Rose Tyler. Recipient or referent. Rose Tyler and policeman.
- English reference cue 612. “-Sorry, you'll have to watch from here. / -No, I've gotta get closer!”
- Current Arabic. - آسفة، عليك المشاهدة من هنا. / - لا، يجب أن أقترب!
- Applied Arabic. - آسف، عليك المشاهدة من هنا. / - لا، يجب أن أقترب!

A male policeman stops Rose at the torch route barrier. Rose objects on the second line. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-11.htm)

#### S02E11-I-406 · LOW · cue 406

- Status. **Pending verification**. The current evidence does not support a production change.

00:26:41,350 → 00:26:42,518. Speaker gender.

- Speaker. The Isolus speaking through Chloe Webber. Recipient or referent. The Doctor, Rose and Trish.
- English reference. “You can't steal any more friends / for yourself. / I am alone.”
- Current Arabic. أنا وحيد.
- Proposed Arabic. أنا وحيدة.

The speaker identifies itself separately from Chloe. The feminine delivery and host do not by themselves establish the Isolus's gender. Retain the existing wording unless playback or the established translation convention supports feminine agreement. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-11.htm)

### S02E12 Army of Ghosts

Automatic screening 1–626. Contextual review 34, 108, 200–201, 266, 269, 294, 301, 473, 500, 510.

Tenth Doctor, Rose, Jackie, Yvonne Hartman, Adeola Oshodi, Gareth, Rajesh, Mickey and Cybermen. Separate Yvonne's order to the pair from Adeola's and Gareth's individual replies.

Coverage is partial. 11 of 626 cues have documented contextual review. The full production file was screened. Contextual review covered selected exchanges. An end-to-end contextual pass is still pending.

**Arabic Improved** · `ar-improved/S02E12_army_of_ghosts.improved.ar.srt` · 626 cues · 2 HIGH, 0 MEDIUM, 0 LOW.

#### S02E12-I-200 · HIGH · cue 200

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:13:44,532 → 00:13:46,451. Speaker number and gender.

- Speaker. Yvonne Hartman and Adeola Oshodi. Recipient or referent. Adeola and Gareth, then Yvonne.
- English reference cue 212. “-Come on, you two. / -I'm sorry we're late.”
- Current Arabic. - هيا أنتما. / - آسفان على التأخر.
- Applied Arabic. - هيا أنتما. / - آسفة على تأخرنا.

Yvonne addresses two late employees. Adeola alone delivers the first apology on behalf of both. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-12.htm)

#### S02E12-I-201 · HIGH · cue 201

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:13:46,534 → 00:13:48,870. Speaker number and gender.

- Speaker. Yvonne Hartman and Gareth. Recipient or referent. Adeola, then Yvonne.
- English reference cue 213. “-Save it till later. / -Sorry we're late.”
- Current Arabic. - احتفظا بذلك لوقت لاحق. / - آسفان على التأخر.
- Applied Arabic. - احتفظا بذلك لوقت لاحق. / - آسف على تأخرنا.

Gareth delivers a separate apology after Adeola. The reason for the apology still refers to their shared lateness. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-12.htm)

### S02E13 Doomsday

Automatic screening 1–667. Contextual review 3, 5, 33, 70, 80, 165, 268, 279, 295, 297, 299–300, 308, 366, 439–440, 469, 473, 489, 503, 524, 544, 640, 665.

Tenth Doctor, Rose, Jackie, Pete, Mickey, Jake, the Cyberleader and the Dalek Cult of Skaro. Track Pete and Jackie across their parallel-world families. The Doctor first addresses Jackie individually, then promises to rescue both women.

Coverage is partial. 24 of 667 cues have documented contextual review.

**Arabic Improved** · `ar-improved/S02E13_doomsday.improved.ar.srt` · 667 cues · 1 HIGH, 0 MEDIUM, 0 LOW.

#### S02E13-I-665 · HIGH · cue 665

00:47:20,588 → 00:47:22,465. Addressee gender.

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.
- Speaker. Donna Noble (second line). Recipient or referent. The Doctor.
- Current Arabic. - ماذا؟ / - من أنتِ؟
- Applied Arabic. - ماذا؟ / - من أنت؟

The closing scene repeats Donna's first TARDIS exchange from the opening of The Runaway Bride. Donna asks the Doctor who he is. [Scene transcript](https://www.chakoteya.net/DoctorWho/28-13.htm) · [Scene transcript](https://www.chakoteya.net/DoctorWho/29-0.htm)

### S02E14 The Runaway Bride (Special)

Automatic screening 1–719. Contextual review 1, 3–5, 21, 33, 71, 74–75, 85, 92, 96, 205–206, 261, 275, 300–301, 319, 331, 371, 383, 398, 411, 421, 438, 566, 594, 602, 605, 685, 691. Cue findings pending verification S02E14-I-398.

Tenth Doctor, Donna Noble, Lance Bennett, the Empress of the Racnoss, Donna's family and wedding guests. Distinguish the Empress's disembodied dialogue from Lance and the Doctor's exchanges with Donna.

Coverage is partial. 32 of 719 cues have documented contextual review. The full production file was screened. Contextual review covered selected exchanges. An end-to-end contextual pass is still pending.

**Arabic Improved** · `ar-improved/S02E14_the_runaway_bride_special.improved.ar.srt` · 719 cues · 1 HIGH, 1 MEDIUM, 0 LOW.

#### S02E14-I-398 · MEDIUM · cue 398

- Status. **Pending verification**. The current evidence does not support a production change.

00:36:15,799 → 00:36:19,511. Addressee gender.

- Speaker. Tenth Doctor. Recipient or referent. The Racnoss Empress.
- English reference cue 416. “Only a madman talks to thin air. / And trust me, you don't want to make me mad.”
- Current Arabic. وحده المجنون يتحدث إلى الهواء. / وصدقني، لا تريد أن تجعلني أغضب.
- Proposed Arabic. وحده المجنون يتحدث إلى الهواء. / وصدقيني، لا تريدين أن تجعلني أغضب.

The Doctor responds to the voice that calls him and Donna a sweet couple. The next cue already addresses the voice in the feminine, but its identity has yet to be revealed on screen.

#### S02E14-I-4 · HIGH · cue 4

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:01:24,126 → 00:01:25,836. Addressee gender.

- Speaker. Donna Noble (second line). Recipient or referent. The Doctor.
- English reference. “-What? / -Who are you?”
- Current Arabic. - ماذا؟ / - من أنتِ؟
- Applied Arabic. - ماذا؟ / - من أنت؟

Donna has just appeared inside the TARDIS. She asks the Doctor who he is after his initial reaction. [Scene transcript](https://www.chakoteya.net/DoctorWho/29-0.htm)

### Doctor Who: The Movie 1996

Automatic screening 1–960. Contextual review 1–960. Cue findings pending verification M1996-I-78, M1996-I-80, M1996-I-697.

Seventh and Eighth Doctors, Grace Holloway, Chang Lee, the Master in Bruce's body, Miranda, Curtis, Wheeler, Salinger, Swift, Pete, Gareth. Follow who is addressing the patient, the operating staff, and Grace individually. The Master and the Doctor are both in the room during the Freud exchange.

The exact English text track embedded in the primary 1080p HQ MKV was unavailable as a local SRT. Archive listed no standalone English SRT for the four configured items. The checked public English SRT and the Arabic file are from differently timed releases.

Coverage is entire timeline with alternate English reference. 960 of 960 Arabic cues have documented contextual review. Alternate-release time alignment was approximated with 25 matching dialogue anchors. Cue-level matches were adjudicated from dialogue and sequence. Playback against the exact production cut is still pending. All Arabic cues were read consecutively, with dialogue alignment to the alternate English subtitle and targeted transcript checks. Some reference cues have release-specific timing and wording differences.

**Arabic Improved (Movie)** · `movie-subtitles/doctor-who-movie-1996.primary.improved.ar.srt` · 960 cues · 6 HIGH, 2 MEDIUM, 1 LOW.

#### M1996-I-78 · MEDIUM · cue 78

- Status. **Pending verification**. The current evidence does not support a production change.

00:13:50,418 → 00:13:52,086. Addressee number.

- Speaker. Seventh Doctor. Recipient or referent. Grace Holloway or the operating team.
- English scene transcript. “Whatever you're about to do, stop.”
- Current Arabic. أيًا كان ما ستفعلونه، توقفوا!
- Proposed Arabic. أيًا كان ما ستفعلينه، توقفي!

The Doctor grabs Grace's wrist while asking for the procedure to stop. A personal address to Grace is likely. Other staff are participating, and the scene does not exclude his addressing the team. [Scene transcript](https://www.chakoteya.net/8Doctor/movie.htm) · [Scene transcript](https://www.chakoteya.net/8Doctor/movie.htm) · [English reference](https://www.subtitlecat.com/subs/786/DOCTOR%20WHO%20%201996.html)

#### M1996-I-80 · MEDIUM · cue 80

- Status. **Pending verification**. The current evidence does not support a production change.

00:13:55,423 → 00:13:58,801. Referent grammatical person.

- Speaker. Seventh Doctor and Grace Holloway. Recipient or referent. Grace Holloway and the Seventh Doctor.
- English reference cue 83. “Nobody's like you, Mr Smith.”
- Current Arabic. -لست مثلكم! / -لا أحد مثلي أنا يا سيد سميث.
- Proposed Arabic. -لست مثلكم! / -لا أحد مثلك يا سيد سميث.

The alternative English caption explicitly has Grace tell Mr Smith that no one is like him. The scene transcript elides the ending of her reply. Confirm the spoken wording in the production cut before changing the first-person suffix. [Scene transcript](https://www.chakoteya.net/8Doctor/movie.htm) · [English reference](https://www.subtitlecat.com/subs/786/DOCTOR%20WHO%20%201996.html)

#### M1996-I-203 · HIGH · cue 203

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:30:24,119 → 00:30:26,329. Addressee gender.

- Speaker. Grace Holloway. Recipient or referent. Nurse Curtis.
- English reference cue 215. “Listen, Curtis, can you get SFPD on this?”
- Current Arabic. اسمع يا كيرتس، / هل يمكنك إبلاغ شرطة سان فرانسيسكو؟
- Applied Arabic. اسمعي يا كيرتس، / هل يمكنك إبلاغ شرطة سان فرانسيسكو؟

Grace asks Curtis to notify the San Francisco police. Curtis replies and is identified as the nurse played by Dolores Drake in the official cast listing. [Scene transcript](https://www.chakoteya.net/8Doctor/movie.htm) · [Official cast](https://www.doctorwho.tv/stories/the-movie) · [English reference](https://www.subtitlecat.com/subs/786/DOCTOR%20WHO%20%201996.html)

#### M1996-I-207 · HIGH · cue 207

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:30:36,548 → 00:30:39,176. Addressee gender.

- Speaker. Dr Swift. Recipient or referent. Nurse Curtis.
- English scene transcript. “Don't call the police yet, Curtis.”
- Current Arabic. لا تتصل بالشرطة / بعد يا كيرتس.
- Applied Arabic. لا تتصلي بالشرطة / بعد يا كيرتس.

Swift interrupts the request to call the police and addresses Curtis by name. Curtis is the female nurse in the preceding exchange. [Scene transcript](https://www.chakoteya.net/8Doctor/movie.htm) · [Official cast](https://www.doctorwho.tv/stories/the-movie) · [English reference](https://www.subtitlecat.com/subs/786/DOCTOR%20WHO%20%201996.html)

#### M1996-I-473 · HIGH · cue 473

- Status. **Rejected**. The exact production English uses the first-person plural in both clauses. The existing Arabic preserves that agreement.

00:49:38,314 → 00:49:40,191. Referent grammatical person.

- Speaker. The Master. Recipient or referent. Chang Lee.
- English scene transcript. “Find her, we'll find him.”
- Current Arabic. إن وجدناها، فسنجد الدكتور.
- Proposed Arabic. اعثر عليها، فسنجد الدكتور.

Lee identifies the surgeon. The Master directs Lee to find her, then says that doing so will enable both of them to find the Doctor. The existing first-person plural turns Lee's assignment into a shared action. [Scene transcript](https://www.chakoteya.net/8Doctor/movie.htm) · [English reference](https://www.subtitlecat.com/subs/786/DOCTOR%20WHO%20%201996.html)

#### M1996-I-555 · HIGH · cue 555

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:53:52,484 → 00:53:54,778. Addressee gender.

- Speaker. Grace Holloway and the Master. Recipient or referent. The Master and Grace Holloway.
- English reference cue 570. “You know, Freud had a name for that.”
- Current Arabic. - أتعلمين؟ فرويد أطلق اسمًا على هذا. / - التحويل.
- Applied Arabic. - أتعلم؟ فرويد أطلق اسمًا على هذا. / - التحويل.

Grace mentions Freud while talking to the Master, who supplies the term Transference. The Doctor is also present and responds next. Both possible recipients of Grace's remark are male. [Scene transcript](https://www.chakoteya.net/8Doctor/movie.htm) · [English reference](https://www.subtitlecat.com/subs/786/DOCTOR%20WHO%20%201996.html)

#### M1996-I-593 · HIGH · cue 593

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:56:50,120 → 00:56:51,496. Addressee gender.

- Speaker. Grace Holloway. Recipient or referent. Eighth Doctor.
- English scene transcript. “Look!”
- Current Arabic. انظري!
- Applied Arabic. انظر!

Grace is the motorcycle passenger. She speaks after the Doctor asks what she means, then warns him by name in the next cue. The ambulance pursuing them has just entered view. [Scene transcript](https://www.chakoteya.net/8Doctor/movie.htm) · [English reference](https://www.subtitlecat.com/subs/786/DOCTOR%20WHO%20%201996.html)

#### M1996-I-596 · HIGH · cue 596

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

00:57:17,564 → 00:57:19,900. Speaker and addressee gender.

- Speaker. Chang Lee and the Master. Recipient or referent. The Master and Chang Lee.
- English scene transcript. “Don't worry. / I'm not worried.”
- Current Arabic. - لا تقلقي. / - لست قلقة.
- Applied Arabic. - لا تقلق. / - لست قلقًا.

The sequence cuts from the Doctor and Grace on the motorcycle to Lee and the Master in the ambulance. Lee reassures the Master, then the Master says he is not worried. Both speakers are male. [Scene transcript](https://www.chakoteya.net/8Doctor/movie.htm) · [English reference](https://www.subtitlecat.com/subs/786/DOCTOR%20WHO%20%201996.html)

#### M1996-I-688 · HIGH · cue 688

- Status. **Applied**. Approved after contextual, grammatical, and minimality review and verified in production against the backup.

01:03:32,897 → 01:03:35,150. Addressee gender.

- Speaker. Eighth Doctor. Recipient or referent. Grace Holloway.
- English scene transcript. “You're lucky”
- Current Arabic. أنت محظوظ / لأنه لم يصب سوى معصمك.
- Applied Arabic. أنت محظوظة / لأنه لم يصب سوى معصمك.

The Doctor tells Grace she was lucky that the Master only got her wrist. Grace mentions the Master immediately before this, then questions the Doctor's fire-alarm action. [Scene transcript](https://www.chakoteya.net/8Doctor/movie.htm) · [English reference](https://www.subtitlecat.com/subs/786/DOCTOR%20WHO%20%201996.html)

#### M1996-I-697 · LOW · cue 697

- Status. **Pending verification**. The current evidence does not support a production change.

01:04:15,774 → 01:04:17,942. Addressee gender.

- Speaker. Security guard. Recipient or referent. Unidentified member of the security team.
- English reference cue 704. “You go upstairs,”
- Current Arabic. اصعدي أنت، وسأغلق المخارج.
- Proposed Arabic. اصعد أنت، وسأغلق المخارج.

The line is a security-team instruction after the scene cuts from the Doctor and Grace. The proposed masculine singular is conditional on identifying a male individual. The transcript does not identify who received the instruction. [Scene transcript](https://www.chakoteya.net/8Doctor/movie.htm) · [English reference](https://www.subtitlecat.com/subs/786/DOCTOR%20WHO%20%201996.html)

- Reviewed cue 249. The Doctor directly asks Grace for help and identifies her as a physician. The feminine title and forms are correct.
- Reviewed cue 444. The masculine verb refers to the Master seeing through the Doctor's eyes. Grace is the person being seen.
- Reviewed cue 906. The Doctor is speaking to both Grace and Chang Lee. The dual agreement is correct.

## Correction phase outcome

The bounded follow-up reviewed 52 previously unadjudicated cues and confirmed five further errors. The production batch applied 113 TV corrections and six movie corrections. The exact movie reference contradicted M1996-I-473, so that proposal was rejected. See the [before-and-after correction report](arabic-pronoun-corrections.md).

The warning-evidence audit was reattested for the 28 edited subtitle files. Its terms, decisions, timestamps and source paths were preserved.
