# Arabic Improved pronoun corrections

2026-12-05. Applied **119 corrections** to **28 mapped production subtitles**. This includes 113 corrections across 27 TV entries and six in the 1996 movie. The original subtitle files are backed up in the [batch backup directory](../.recovery-backups/2026-12-05-arabic-pronoun-corrections/original).

## Final targeted sweep

Reviewed 52 previously unadjudicated cues selected from cached alignments for repeated lines and dialogue near confirmed errors. Five additional errors were verified and applied. The other 47 yielded no in-scope correction.

- **S01E10-I-434**. Nancy answers Rose at the fence. Rose has just told Nancy about the ambulance and replies again in the following cue.
- **S02E03-I-130**. Sarah Jane continues her conversation with the Doctor about when he started working at the school.
- **S02E10-I-515**. Ursula raises Victor’s cane. Victor asks Ursula directly not to hit him.
- **S02E10-I-517**. Victor repeats the same plea while Ursula is still holding the cane.
- **S02E13-I-665**. The closing scene repeats Donna's first TARDIS exchange from the opening of The Runaway Bride. Donna asks the Doctor who he is.

## Exact movie verification

The original HQ MKV exposed a 960-cue English UTF-8 text track at track 2. Bounded byte-range reads retrieved the container index and the seven target cues with their neighbors. All seven cue numbers matched and their times were five milliseconds earlier than the Arabic track. Six were approved. M1996-I-473 was rejected because the exact English confirms the first-person plural already present in Arabic. The full movie timeline audit still used the alternate release. [Original 1080p HQ movie container](https://archive.org/download/1996-movie/1996%20movie.mkv)

## Modified files and corrections per entry

| Entry | Production subtitle | Corrections |
|---|---|---:|
| doctor-who-movie-1996 | [movie-subtitles/doctor-who-movie-1996.primary.improved.ar.srt](../movie-subtitles/doctor-who-movie-1996.primary.improved.ar.srt) | 6 |
| S01E01 | [ar-improved/S01E01_rose.improved.ar.srt](../ar-improved/S01E01_rose.improved.ar.srt) | 8 |
| S01E02 | [ar-improved/S01E02_the_end_of_the_world.improved.ar.srt](../ar-improved/S01E02_the_end_of_the_world.improved.ar.srt) | 14 |
| S01E03 | [ar-improved/S01E03_the_unquiet_dead.improved.ar.srt](../ar-improved/S01E03_the_unquiet_dead.improved.ar.srt) | 5 |
| S01E04 | [ar-improved/S01E04_aliens_of_london.improved.ar.srt](../ar-improved/S01E04_aliens_of_london.improved.ar.srt) | 7 |
| S01E05 | [ar-improved/S01E05_world_war_three.improved.ar.srt](../ar-improved/S01E05_world_war_three.improved.ar.srt) | 4 |
| S01E06 | [ar-improved/S01E06_dalek.improved.ar.srt](../ar-improved/S01E06_dalek.improved.ar.srt) | 3 |
| S01E07 | [ar-improved/S01E07_the_long_game.improved.ar.srt](../ar-improved/S01E07_the_long_game.improved.ar.srt) | 3 |
| S01E08 | [ar-improved/S01E08_fathers_day.improved.ar.srt](../ar-improved/S01E08_fathers_day.improved.ar.srt) | 1 |
| S01E09 | [ar-improved/S01E09_the_empty_child.improved.ar.srt](../ar-improved/S01E09_the_empty_child.improved.ar.srt) | 4 |
| S01E10 | [ar-improved/S01E10_the_doctor_dances.improved.ar.srt](../ar-improved/S01E10_the_doctor_dances.improved.ar.srt) | 5 |
| S01E12 | [ar-improved/S01E12_bad_wolf.improved.ar.srt](../ar-improved/S01E12_bad_wolf.improved.ar.srt) | 2 |
| S01E13 | [ar-improved/S01E13_the_parting_of_the_ways.improved.ar.srt](../ar-improved/S01E13_the_parting_of_the_ways.improved.ar.srt) | 1 |
| S01E15 | [ar-improved/S01E15_the_christmas_invasion_special.improved.ar.srt](../ar-improved/S01E15_the_christmas_invasion_special.improved.ar.srt) | 1 |
| S02E01 | [ar-improved/S02E01_new_earth.improved.ar.srt](../ar-improved/S02E01_new_earth.improved.ar.srt) | 2 |
| S02E02 | [ar-improved/S02E02_tooth_and_claw.improved.ar.srt](../ar-improved/S02E02_tooth_and_claw.improved.ar.srt) | 1 |
| S02E03 | [ar-improved/S02E03_school_reunion.improved.ar.srt](../ar-improved/S02E03_school_reunion.improved.ar.srt) | 8 |
| S02E04 | [ar-improved/S02E04_the_girl_in_the_fireplace.improved.ar.srt](../ar-improved/S02E04_the_girl_in_the_fireplace.improved.ar.srt) | 2 |
| S02E05 | [ar-improved/S02E05_rise_of_the_cybermen.improved.ar.srt](../ar-improved/S02E05_rise_of_the_cybermen.improved.ar.srt) | 9 |
| S02E06 | [ar-improved/S02E06_the_age_of_steel.improved.ar.srt](../ar-improved/S02E06_the_age_of_steel.improved.ar.srt) | 2 |
| S02E07 | [ar-improved/S02E07_the_idiots_lantern.improved.ar.srt](../ar-improved/S02E07_the_idiots_lantern.improved.ar.srt) | 5 |
| S02E08 | [ar-improved/S02E08_the_impossible_planet.improved.ar.srt](../ar-improved/S02E08_the_impossible_planet.improved.ar.srt) | 4 |
| S02E09 | [ar-improved/S02E09_the_satan_pit.improved.ar.srt](../ar-improved/S02E09_the_satan_pit.improved.ar.srt) | 2 |
| S02E10 | [ar-improved/S02E10_love_and_monsters.improved.ar.srt](../ar-improved/S02E10_love_and_monsters.improved.ar.srt) | 9 |
| S02E11 | [ar-improved/S02E11_fear_her.improved.ar.srt](../ar-improved/S02E11_fear_her.improved.ar.srt) | 7 |
| S02E12 | [ar-improved/S02E12_army_of_ghosts.improved.ar.srt](../ar-improved/S02E12_army_of_ghosts.improved.ar.srt) | 2 |
| S02E13 | [ar-improved/S02E13_doomsday.improved.ar.srt](../ar-improved/S02E13_doomsday.improved.ar.srt) | 1 |
| S02E14 | [ar-improved/S02E14_the_runaway_bride_special.improved.ar.srt](../ar-improved/S02E14_the_runaway_bride_special.improved.ar.srt) | 1 |

## Applied cue text

The table shows only lines that changed. The [approval manifest](arabic-pronoun-corrections.json) records the complete cue text, timestamps and original file hashes.

| Finding | Before | After |
|---|---|---|
| M1996-I-203 | اسمع يا كيرتس، | اسمعي يا كيرتس، |
| M1996-I-207 | لا تتصل بالشرطة | لا تتصلي بالشرطة |
| M1996-I-555 | - أتعلمين؟ فرويد أطلق اسمًا على هذا. | - أتعلم؟ فرويد أطلق اسمًا على هذا. |
| M1996-I-593 | انظري! | انظر! |
| M1996-I-596 | - لا تقلقي. / - لست قلقة. | - لا تقلق. / - لست قلقًا. |
| M1996-I-688 | أنت محظوظ | أنت محظوظة |
| S01E01-I-79 | أعطني إياها. | أعطيني إياها. |
| S01E01-I-86 | كنت على بُعد ثوانٍ | كانت على بُعد ثوانٍ |
| S01E01-I-122 | - ماذا تفعل هنا؟ | - ماذا تفعلين هنا؟ |
| S01E01-I-123 | - ولماذا تفعل هذا؟ | - ولماذا تفعلين هذا؟ |
| S01E01-I-243 | روز: لن تدخلي. | روز: لن تدخل. |
| S01E01-I-318 | هل تظنين أن عليّ | هل تظن أن عليّ |
| S01E01-I-323 | وانظري أين انتهى بي الحال. | وانظر أين انتهى بي الحال. |
| S01E01-I-488 | - ها أنت ذا! كنت سأتصل للتو. | - ها أنت ذي! كنت سأتصل للتو. |
| S01E02-I-36 | يهبط الآن المكوكين رقم خمسة وستة | يهبط الآن المكوكان رقم خمسة وستة |
| S01E02-I-75 | بما أنكم هنا فيجدر بكم البدء | بما أنكما هنا، فمن الأفضل أن نبدأ |
| S01E02-I-76 | استمتعوا | استمتعا |
| S01E02-I-123 | ولدوا على الأرض وكانوا آخر | وُلدا على الأرض وكانا آخر |
| S01E02-I-125 | ... وقد جئت لتكريمهم | ... وقد جئت لتكريمهما |
| S01E02-I-170 | - إذاً، أنت السباك؟ | - إذاً، أنت السباكة؟ |
| S01E02-I-171 | - إذاً، أنت السباك؟ | - إذاً، أنت السباكة؟ |
| S01E02-I-231 | - تدخل إلى عقلى بدون ان تستأذنى؟ | - تدخل إلى عقلى، وأنت لم تستأذنني؟ |
| S01E02-I-270 | انتظري حتى ترى الفاتورة | انتظري حتى تري الفاتورة |
| S01E02-I-402 | لا يصح إظهارهم علناً | لا يصح إظهار الأغصان علناً |
| S01E02-I-428 | - طبعاً، لابد أن تكون أنت | - طبعاً، لابد أن تكوني أنت |
| S01E02-I-468 | فكلكم تحملونهم على أنهم هدايا / وبهذا يمرون من اى نظام أمن | فكلكم تحملونها على أنها هدايا / وبهذا تتجاوز أي نظام أمني |
| S01E02-I-504 | باق على موت الأرض 2 دقيقة | بقيت دقيقتان على موت الأرض |
| S01E02-I-561 | المكوكين رقم 4 و 6 يغادران | المكوكان رقم 4 و 6 يغادران |
| S01E03-I-15 | ثبّت تلك! | ثبّتي تلك! |
| S01E03-I-161 | مهلًا! اتركها وشأنها. | مهلًا! اتركاها وشأنها. |
| S01E03-I-173 | أدخلوها في عربة الموتى! / أمسكوا ساقيها! | أدخليها في عربة الموتى! / أمسكي ساقيها! |
| S01E03-I-593 | دكتور، لا أستطيع! أنا آسفة. | دكتور، لا أستطيع! أنا آسف. |
| S01E03-I-621 | سنصير واحدًا منهم. | سنصبح منهم. |
| S01E04-I-27 | آسفة! | آسف! |
| S01E04-I-247 | تبًا، لقد كشفتِ خطتي الماكرة. | تبًا، لقد كشفت خطتي الماكرة. |
| S01E04-I-248 | اسمع، أنا آسفة، | اسمعي، أنا آسف، |
| S01E04-I-434 | إذن لم يكن وقتًا كافيًا لتشتاق إليّ. | إذن لم يكن وقتًا كافيًا لتشتاقي إليّ. |
| S01E04-I-547 | آسفة. رفيقتك | آسف. رفيقتك |
| S01E04-I-549 | آسفة يا دكتور. | آسف يا دكتور. |
| S01E04-I-558 | دع الأمر الآن! | دعي الأمر الآن! |
| S01E05-I-191 | آسفة. | آسف. |
| S01E05-I-304 | اذهب وانظر من الطارق. | اذهبي وانظري من الطارق. |
| S01E05-I-306 | حسنًا، اذهب وأخبرهم بذلك. | حسنًا، اذهبي وأخبريهم بذلك. |
| S01E05-I-660 | آسف. | آسفة. |
| S01E06-I-575 | أردتك أن تتحسن. أنا آسفة. | أردتك أن تتحسن. أنا آسف. |
| S01E06-I-576 | أنا آسفة جدًا. أقسم إنني أردتك أن تتكلم فحسب! | أنا آسف جدًا. أقسم إنني أردتك أن تتكلم فحسب! |
| S01E06-I-656 | قل له إذن أن يخرج ويقف في الخارج. | قولي له إذن أن يخرج ويقف في الخارج. |
| S01E07-I-5 | اذهب وجرّب تلك البوابة هناك! | اذهبي وجرّبي تلك البوابة هناك! |
| S01E07-I-672 | آسف، لم أستطع المقاومة. | آسفة، لم أستطع المقاومة. |
| S01E07-I-701 | لكن احذر مما تتمناه. | لكن احذري مما تتمنينه. |
| S01E08-I-388 | أنا آسفة. | أنا آسف. |
| S01E09-I-134 | آسف. كانت هناك مرحبًا مرتان. / ممل، لكنه دقيق، كما تعلمين. | آسفة. قلت «مرحبًا» مرتين. / مملّ، لكنه دقيق، كما تعلم. |
| S01E09-I-203 | هيا يا صغيري، علينا أن نذهب. | هيا يا صغيرتي، علينا أن نذهب. |
| S01E09-I-204 | خذ معطفك. هيا. | خذي معطفك. هيا. |
| S01E09-I-205 | اذهب. | اذهبي. |
| S01E10-I-306 | أنتم لطفاء جدًا. | أنتما لطيفان جدًا. |
| S01E10-I-385 | ثق بي، لست من النوع الذي يريده. | ثقي بي، لست من النوع الذي يريده. |
| S01E10-I-434 | قل لي، هل تظن | قولي لي، هل تظنين |
| S01E10-I-436 | - أنت مجنون! | - أنت مجنونة! |
| S01E10-I-442 | كيف يمكنك أن تقول ذلك؟ / انظر إليه. | كيف يمكنك أن تقولي ذلك؟ / انظري إليه. |
| S01E12-I-117 | - انتظري، دعيني أنهي هذا. | - انتظر، دعني أنهي هذا. |
| S01E12-I-396 | آسف، كنت فقط... | آسفة، كنت فقط... |
| S01E13-I-60 | آسفة. | آسف. |
| S01E15-I-725 | أنا آسف. | أنا آسفة. |
| S02E01-I-276 | ها أنت ذا. / تعال وانظر إلى هذا المريض. | ها أنت ذي. / تعالي وانظري إلى هذا المريض. |
| S02E01-I-435 | - آسفة، لا أستطيع تركها تهرب. | - آسف، لا أستطيع تركها تهرب. |
| S02E02-I-353 | - هل تظن أن هذا مضحك؟ | - هل تظنين أن هذا مضحك؟ |
| S02E03-I-128 | إذن، هل تعملين هنا منذ فترة طويلة؟ | إذن، هل تعمل هنا منذ فترة طويلة؟ |
| S02E03-I-130 | أوه، أنتِ جديدة إذن؟ فما رأيكِ في المدرسة؟ | أوه، أنت جديد إذن؟ فما رأيك في المدرسة؟ |
| S02E03-I-224 | روز: اسمع، لا أقصد الإهانة، ولكن هل يمكنكما التوقف عن الملاطفة لدقيقة؟ | روز: اسمعا، لا أقصد الإهانة، ولكن هل يمكنكما التوقف عن الملاطفة لدقيقة؟ |
| S02E03-I-225 | لا تهتموا بالكلب الآلي، نحن مشغولون. | لا تهتما بالكلب الآلي، نحن مشغولون. |
| S02E03-I-229 | والتي يمكنني أن أريكم إياها لاحقاً. | والتي يمكنني أن أريك إياها لاحقاً. |
| S02E03-I-482 | - نعم. أنا آسفة. | - نعم. أنا آسف. |
| S02E03-I-531 | - أنا آسفة. | - أنا آسف. |
| S02E03-I-567 | صحيح، نعم، آسفة. لم تتح لي الفرصة لأسأل... | صحيح، نعم، آسف. لم تتح لي الفرصة لأسأل... |
| S02E04-I-81 | - هل أنت خائفة من ساعة مكسورة؟ | - هل أنت خائف من ساعة مكسورة؟ |
| S02E04-I-185 | هل ستتوقفين عن ملاحقتي؟ أنا لست والدتكِ. | هل ستتوقف عن ملاحقتي؟ أنا لست والدتك. |
| S02E05-I-49 | أنا بخير، أنا بخير، آسفة، نعم. | أنا بخير، أنا بخير، آسف، نعم. |
| S02E05-I-73 | هل أنا محقة؟ مثل أرض موازية فقط لديهم مناطيد زبلن؟ | هل أنا محق؟ مثل أرض موازية فقط لديهم مناطيد زبلن؟ |
| S02E05-I-74 | - هل أنا محقة؟ أنا محقة، أليس كذلك؟ | - هل أنا محق؟ أنا محق، أليس كذلك؟ |
| S02E05-I-250 | أنا آسف، يجب أن أذهب. | أنا آسفة، يجب أن أذهب. |
| S02E05-I-251 | اذهبي، إذن. لا يوجد خيار، أليس كذلك؟ | اذهب، إذن. لا يوجد خيار، أليس كذلك؟ |
| S02E05-I-252 | يمكنكِ فقط ملاحقة واحد منا ولن يكون أنا أبداً، أليس كذلك؟ | لا يمكنك ملاحقة أكثر من واحد منا، ولن أكون أنا من تلاحقه، أليس كذلك؟ |
| S02E05-I-289 | - هل تعتقدين أنها لا تزال على قيد الحياة؟ جدته؟ | - هل تعتقد أنها لا تزال على قيد الحياة؟ جدته؟ |
| S02E05-I-304 | هاي، إنهم ليسوا فريقي. عالم مختلف، ألا تتذكرين؟ | هاي، إنهم ليسوا فريقي. عالم مختلف، ألا تتذكر؟ |
| S02E05-I-529 | هذا كل شيء، آسف. نعم. | هذا كل شيء، آسفة. نعم. |
| S02E06-I-4 | هل أنا محقة؟ أنا محقة، أليس كذلك؟ | هل أنا محق؟ أنا محق، أليس كذلك؟ |
| S02E06-I-135 | أنا ذاهبة معه. | أنا ذاهب معه. |
| S02E07-I-83 | أنا متفاجئ من أنهم لم يعودوا ويعتقلوك بسبب القيادة المتهورة. | أنا متفاجئة من أنهم لم يعودوا ويعتقلوك بسبب القيادة المتهورة. |
| S02E07-I-128 | من أنتم إذن؟ | من أنتما إذن؟ |
| S02E07-I-217 | أنت! اخرج بحق الجحيم من منزلي! | أنت! اخرجي بحق الجحيم من منزلي! |
| S02E07-I-218 | أنا ذاهب. لقد انتهيت. سعدت بلقائك يا "تومي". | أنا ذاهبة. لقد انتهيت. سعدت بلقائك يا "تومي". |
| S02E07-I-255 | حسناً إذن، أنا وأنتِ فقط. | حسناً إذن، أنا وأنت فقط. |
| S02E08-I-2 | - إذا كنتِ تعتقدين أن هناك مشكلة ستحدث، | - إذا كنت تعتقد أن هناك مشكلة ستحدث، |
| S02E08-I-8 | أنا سعيد لأننا في الداخل. يبدو أن هناك عاصفة في الخارج. | أنا سعيدة لأننا في الداخل. يبدو أن هناك عاصفة في الخارج. |
| S02E08-I-213 | رأيت تلك الحروف المكتوبة على الجدار، هل فعلتِ ذلك؟ | رأيت تلك الحروف المكتوبة على الجدار، هل فعلت ذلك؟ |
| S02E08-I-255 | انظر للأسفل. | انظري للأسفل. |
| S02E09-I-309 | - انتظر، أقوم بالتأكيد فقط. | - انتظري، أقوم بالتأكيد فقط. |
| S02E09-I-480 | أنا آسفة. | أنا آسف. |
| S02E10-I-14 | - لقد قلتِ أزرق. | - لقد قلتَ أزرق. |
| S02E10-I-281 | عذراً يا عزيزتي، ألا يمكنكِ إعطاؤنا جنيهاً مقابل خمسينين، أليس كذلك؟ | عذراً يا عزيزي، ألا يمكنك إعطاؤنا جنيهاً مقابل نصفَي جنيه، أليس كذلك؟ |
| S02E10-I-385 | أنت محق، الجو حار بعض الشيء، لكنه على وشك أن يصبح أكثر حرارة. | أنت محقة، الجو حار بعض الشيء، لكنه على وشك أن يصبح أكثر حرارة. |
| S02E10-I-515 | أوه! أوه! لا، لا، أرجوك لا تضربني! | أوه! أوه! لا، لا، أرجوك لا تضربيني! |
| S02E10-I-516 | انظر إلي، أنا وحش بطيء وأخرق جداً. | انظري إلي، أنا وحش بطيء وأخرق جداً. |
| S02E10-I-517 | أرجوك لا تضربني. | أرجوك لا تضربيني. |
| S02E10-I-525 | أنا آسف جداً لأنك لا تستطيع لمسني. | أنا آسفة جداً لأنك لا تستطيع لمسني. |
| S02E10-I-654 | هذه؟ إنها رسومات أطفال. الآن اخرج! | هذه؟ إنها رسومات أطفال. الآن اخرجي! |
| S02E10-I-656 | - اخرج! | - اخرجي! |
| S02E11-I-246 | - أنا آسف. | - أنا آسفة. |
| S02E11-I-247 | لما كنت آسفًا لو عرفته. | لما كنت آسفة لو عرفته. |
| S02E11-I-302 | اخرج من بيتي. | اخرجي من بيتي. |
| S02E11-I-307 | والآن اخرج! | والآن اخرجي! |
| S02E11-I-311 | - اخرج. | - اخرجي. |
| S02E11-I-503 | رائع. إذن أخبرني | رائع. إذن أخبريني |
| S02E11-I-575 | - آسفة، عليك المشاهدة من هنا. | - آسف، عليك المشاهدة من هنا. |
| S02E12-I-200 | - آسفان على التأخر. | - آسفة على تأخرنا. |
| S02E12-I-201 | - آسفان على التأخر. | - آسف على تأخرنا. |
| S02E13-I-665 | - من أنتِ؟ | - من أنت؟ |
| S02E14-I-4 | - من أنتِ؟ | - من أنت؟ |

## Remaining dispositions

17 findings remain pending verification, and four previously HIGH findings remain downgraded. The movie’s three earlier MEDIUM or LOW findings remain outside this correction batch. The single rejected proposal is M1996-I-473. Details are in the [audit report](arabic-pronoun-audit.md).

## Validation

- Passed after reattesting 28 Arabic warning-evidence source hashes. Recorded warning terms, actions, cue IDs, timing, and policy are identical.
- Passed. Eight accepted, zero rejected, and zero warnings. Generated validation report redirected to the backup directory.
- Passed. 207 Doctor Who and 40 Torchwood mappings validated with zero failures and warnings.
- Scoped before/after comparison on the 28 edited files found no failures and no new warnings. The standalone validator also ran with its default Torchwood scope and reported existing warnings.
- The default check treats existing CRLF as trailing whitespace on edited lines. The repeat with per-command core.whitespace=cr-at-eol and core.autocrlf=false passed.
- Complete Git subtitle diff matched all 125 approved replacement lines across 119 cues in 28 files. The byte-level check verified original text, cue IDs, times, counts, line counts, segmentation, BOM, line endings, and BiDi controls.
- In-player rendering was not exercised. Mixed-direction text was inspected and the original BiDi controls were preserved.
- Only the approved cues and related source digests in the warning-evidence audit changed. Subtitle mappings, streams, URLs, warning decisions, original and alternative Arabic, Torchwood, and later seasons were preserved.
- No commits were created and nothing was pushed. This targeted pass does not establish that every remaining pronoun error was found.
