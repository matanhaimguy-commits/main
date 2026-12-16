# MaxDigital: "a store someone else builds and runs for you" (Hebrew, 16:9)

## Brief (2026-11-17)
- Ask (owner): watch the Readymerce explainer "How to own an online store without the hassle of building it yourself"
  (64 s, English, cartoon explainer) and recreate it in Hebrew as motion graphics with a voiceover, no talking head.
- Brand: MaxDigital (maxdigital.co.il). Owner: "yes it's the same" (same offer and claims as the original ad).
- Format: 16:9 like the original (owner's choice). Voice: male narrator (owner's choice). Look: motion graphics.
- CTA: "לחצו למטה" (points at the ad's own button), as in the original.

## Decisions taken by default (autopilot), logged
| Decision | Choice | Why |
|---|---|---|
| Grammatical person | plural אתם | maxdigital.co.il speaks to "אתם" throughout |
| Voice | ElevenLabs library voice "Nimrod - Warm and Confident" (ZiofZHcEBTn5sRySe5h8), eleven_v3, 2 takes, take 1 chosen | native Israeli male, made for commercials; take 1 clearer in the hearing pass |
| Claims | the original's claims only; no numbers, no income, no results | owner confirmed the offer is the same; no number appears on screen |
| Script edits for the voice | "שאף אחד אחר לא עושה" -> "שאחרים לא עושים"; "כמעט לא" -> "בקושי" | he_lint (homograph עושה) and the hedge check |
| Engine | motion-studio canvas engine, 1920x1080, 30 fps, 2 subframes | one style, pure function of time |
| Signature device | every object draws itself as a sky-blue outline, then fills | the original's sketch-to-colour reveal, translated to motion graphics |
| Music | ElevenLabs music_v1, instrumental bed (prompt in CREDITS.md) | no licensed track supplied |

## Brand capture (maxdigital.co.il, 2026-11-17, Firecrawl branding)
- Colours: primary #00A4F0, secondary #00172E; logo colours #7DCEF4 and #1D2088. Site font "Discovery" (not available
  to us): Heebo (OFL) used for Hebrew. Logo: https://maxdigital.co.il/logo_contract.png (official file, unmodified),
  mark: https://maxdigital.co.il/favicon.png.

## Open
- A native Hebrew speaker must listen to the voice (machine hearing is unreliable in Hebrew).
- Nobody has listened to the mix.

## v2 (2026-11-17), owner notes
Owner: add trust elements ("ולא מפסיקים עד שזה עובד" after "מנהלים לך את החנות", with a popup); the voice was tired and
flat; motion graphics alone were boring: make real-looking images on Higgsfield (a store, its products, Facebook ads of
the same store, layered with entrance animations); more SFX and camera moves.

| Decision | Choice |
|---|---|
| Script | one line added, the owner's words: "...מנהלים אותה בשבילכם, ולא מפסיקים עד שזה עובד." |
| Voice | 3 takes (eleven_v3, stability 0 "creative"): Nimrod, Dorian, Nimrod+[excited]. Energy score (organic-engine audio_energy_gate.py): Dorian 61.7, others 30.9 / 27.4. Dorian (PBHwEnXdzx0yfhIO2UCH) chosen; pauses tightened (hook 110 ms, body 180 ms), speed 1.14 (house ceiling 1.16). Final: 43.8 s, 3.35 words a second, energy 65.2 |
| Example store | "VELORA" (skincare), invented for the film and labelled "חנות לדוגמה" on screen; it is not a MaxDigital client |
| Images | Higgsfield GPT Image 2.6 (2k, high): store on a laptop, product page on a phone, 2 packshots, 2 Facebook ad creatives, a night desk, a packing station, an office desk with order notifications; backgrounds removed from the laptop and the packing box for layers. An invented "4.9 rating" badge was edited out of one ad |
| Trust popups (source: maxdigital.co.il, captured 2026-11-17) | "ולא מפסיקים עד שזה עובד" (owner's line); "צוות תפעול 24/7"; "מנהל תיק קבוע"; "חנות מוכנה תוך 7 עד 15 ימים" (site: "חנות מוכנה תוך 7–15 ימים"); "בבעלות מלאה שלכם" (site: "בבעלותכם המלאה"); "500+ חנויות נבנו ומנוהלות" (site: "500+ חנויות שנבנו ומנוהלות"); "דוח ביצועים כל יום" (site: "דוחות ביצועים יומיים") |
| Camera | hook punch-in at 0 s, 10 punch-ins on key words, shakes on 5 stamps, 8 whip pans with motion blur, slow pushes on photos, a push into the phone on "keep your job" |
| Sound | ElevenLabs music_v1 bed, 122 BPM, drop on the brand; 60 effect events (Earshot code-made bank + Kenney CC0) |

## v3 (2026-11-17), owner: "the voice sounds very rushed and robotic; use the Brandify Eagle voice with emotions"
| Decision | Choice |
|---|---|
| Voice | Brandify Eagle (Y5opOXX7EecGzeA6UzMF), eleven_v3, an emotion tag per line ([warmly] [curious], [serious], [frustrated], [sighs] [tired], [excited], [confident], [proudly], [emphatic], [relaxed], [sincere]), script in audio/v3/script_tagged.txt |
| Takes | 3 (stability 0.0, 0.0, 0.5). Energy: take 3 59.6, take 1 59.1, take 2 54.6; hearing match take 3 0.88, take 1 0.83; no tag read aloud. Take 3 chosen |
| Pace | pauses over 340 ms trimmed (hook 200 ms), speed 1.07 (v2 was 1.14). 56.7 s, speech pace 2.68 words a second (v1 2.2, v2 3.35), pitch spread 21 semitones, energy 63.4 |
| Music | new ElevenLabs music_v1 bed, 108 BPM, emotional build, drop on the brand at 18.7 s |
| Picture | unchanged from v2; every cue follows the new word timings |

## v4 (2026-11-17), owner: "don't say we do everything; add that we also teach how to do it"
| Line | v3 | v4 |
|---|---|---|
| Brand | במקס דיגיטל לוקחים מכם את כל זה. | במקס דיגיטל עושים את זה איתכם. |
| Step 1 | ובונים לכם את כל החנות. מיתוג, דפי מוצר, ספקים. הכול. | ובונים לכם את החנות. מיתוג, דפי מוצר, ספקים. |
| Step 3 | החנות שלכם, המכירות שלכם, ואתם בקושי מרימים אצבע. | בזמן שאנחנו מפעילים, אנחנו גם מלמדים אתכם איך לעשות את זה בעצמכם. החנות שלכם, המכירות שלכם, והידע שלכם. |
| Reframe | ...חנות מנוהלת עד הסוף, בנויה, משווקת ומופעלת בשבילכם... | אתם לא מנהלים עסק בצד לבד. יש לכם צוות שמפעיל את החנות ומלמד אתכם לנהל אותה... |

Source for the teaching claim and the training card (maxdigital.co.il, 2026-11-17): "החנות שלכם, אנחנו מפעילים — ומלמדים אתכם
לנהל אותה בעצמכם"; "הכשרה מסודרת בניהול חנות, שיווק ממומן ואורגני ומיתוג"; "הכשרה דיגיטלית — כלולה"; "מנהל תיק קבוע".
Picture: step 3 is now a training card whose four modules tick on the spoken words, then the store, sales and "והידע שלכם"
with a key stamp; the closing badges are מפעיל / מלמד / מלווה. Voice: Eagle, emotion tags, v4 take 2 of 3 (energy 61.5,
hearing match 0.89), pauses over 340 ms trimmed, speed 1.07, 59.4 s voice, 62 s film. New music bed for the new length.

## v5 (2026-11-18), owner: "the uplifting music from the end, running from the start, a feeling of growth"
- Found: the v4 bed from ElevenLabs came back 91.6 s long (asked for 62 s), so the film only used its first 62 s; its
  uplifting section starts with a drop at 48.92 s of that track.
- New bed (audio/v4/music_growth.wav, built from music.mp3, nothing generated): bars from the uplifting section
  (from the downbeat at 55.61 s) play from 0.00 s; at the brand reveal (18.79 s) a 120 ms crossfade lands on the drop
  (48.92 s) under the brand flash and impact; one bar (75.60 to 77.83 s) is repeated on the downbeat so the track's own
  resolved ending falls on the end card. Picture unchanged from v4; mix audio/v4/mix_growth.py.

## v6 (2026-11-30), owner: "recreate the explainer, MaxDigital changed its model (not only online stores)"
New model (maxdigital.co.il, captured 2026-11-30, Firecrawl): "משכיר לעצמאי בעידן ה-AI". Two tracks: a business that sells
AI-made marketing services to local businesses, or an online store. Owner's intake answers: services first, store as an
option; use the site's 500 -> 9,000 ₪ example, labelled; 16:9, about 60-75 s; keep the v5 style.

| Decision | Choice |
|---|---|
| Person | singular "אתה" (the new site speaks to "אתה") |
| Script | audio/v6/script_warm.txt, 187 words, he_lint PASS, 14 lines: team then -> AI now -> knowing AI is not earning -> the clinic example -> the math -> store option -> brand -> three pillars -> learn -> safety net -> no experience -> free 90-day plan |
| Voice, first pass | Brandify Eagle, eleven_v3, dramatic tags ([serious], [excited], [sincere]): 2 takes, 91 s. Owner: "too dramatic; more human, close, energetic and warm" |
| Voice, final | Same voice, friendly tags ([friendly], [upbeat], [warm], [conversational]), fewer pause commas. 4 takes (eleven_v4 x2, eleven_v3 x2). Chosen: eleven_v4 take w4b, best hearing match (0.93), fewest long pauses, narrowest pitch swing (18.1 semitones, the least dramatic). Pauses over 300 ms trimmed (hook 200 ms), speed 1.10: 71.3 s voice, 73.7 s film |
| Images | Real from maxdigital.co.il: hero (laptop by the sea), team photo, 6 store screenshots (Balmor, LUMA, BeardAwake, HUSH, VEYRA, Lymphelle), shown with the site's own caption "צילומי מסך אמיתיים מחנויות שהצוות שלנו בנה במסלול החנויות". New on Higgsfield (GPT Image 2.6): a street clinic, its website on a laptop, an ad photo; "Flow Physio" is an invented example name, the clinic frames carry "דוגמה להמחשה" |
| Music | audio/v6/build_music.py from the v4 ElevenLabs track: uplifting bars loop from 0 s, the track's drop lands on the brand (39.2 s), 4 bars removed so its ending lands on the end card. Nothing new generated |
| Engine | canvas engine, v5 primitives and camera; 13 scenes; signature device kept (UI draws as a sky outline, then fills) |

### Every claim and number on screen, with its source (maxdigital.co.il, captured 2026-11-30)
| On screen | Site wording |
|---|---|
| 3,000 ₪ בחודש; 500 ₪ בפרסום; 10 מתעניינים; לקוח 1 ל-3 חודשים; 9,000 ₪ הכנסות | "המתמטיקה הפשוטה": 50 ₪ למתעניין, 500 ₪ = 10 מתעניינים, 3,000 ₪ בחודש למשך 3 חודשים, 9,000 ₪ הכנסות בדוגמה |
| "דוגמה להמחשה בלבד · הכנסות לפני הוצאות, לא רווח ולא תחזית" | "תרחיש להמחשה ... ההכנסות אינן רווח"; "המספרים הם דוגמה בלבד למחזור מכירות לפני הוצאות, ולא תחזית הכנסה" |
| הצוות בונה את האתר או החנות; עושים איתך, קמפיין ראשון בפגישה אישית; AI חוסך לך עבודה, הוראות מוכנות בכל שלב | "אנחנו בונים עבורך", "אנחנו עושים איתך ... מקימים את הקמפיין הראשון שלך בפגישה אישית", "AI חוסך לך עבודה ... הוראות מוכנות" |
| שמונת שלבי השינוי (8 titles) | the site's 8 stage titles, word for word |
| ממשיכים לעבוד איתך, בלי תשלום נוסף על השירות; 45 יום להקמת העסק; 90 יום של עבודה על השגת לקוחות; *בכפוף לתנאים שיוגדרו מראש. אין הבטחת הכנסה או רווח. | the guarantee block: "45 יום להקמת העסק", "90 יום של עבודה על השגת לקוחות", "תקבל עבודה נוספת עם הצוות ללא תשלום נוסף על השירות", "*התחייבויות בכפוף לתנאים שיוגדרו מראש ... אין הבטחת הכנסה או רווח" |
| בלי ניסיון; במקביל לעבודה | "אפשר להתחיל ללא ניסיון", "אפשר להתחיל במקביל לעבודה" |
| תוכנית אישית ל-90 הימים הראשונים; חודש 1 בוחרים ומתכננים / חודש 2 בונים / חודש 3 יוצאים לשוק; "דוגמה למבנה התוכנית"; פגישת MAX 90 · ללא עלות למועמדים מתאימים | the MAX 90 block and its example plan ("דוגמה למבנה התוכנית, לא תוכנית של לקוח אמיתי"); "ללא עלות למועמדים מתאימים" |
| "הוראה מוכנה ל-AI · שלב 5" prompt card ("כתוב לי 3 מודעות לקליניקה...") | illustration of "הוראות מוכנות ל-AI" written for the film; not a real product screen |

### Open
- Nobody has listened to the v6 mix; a native Hebrew speaker should check the voice.
- audio_qa: low-mid build-up warning at 5 one-second windows (voice body); loudness, peak, dropouts and the voice-over-music gap pass.
