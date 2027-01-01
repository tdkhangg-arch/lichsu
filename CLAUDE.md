# StickDad History: YouTube history channel (project "Lịch Sử Các Nước")

English-language animated history videos for viewers in the US, UK, Canada and Australia.
The owner writes in Vietnamese; reply in Vietnamese, but write all video scripts, titles and
descriptions in English.

Channel name: **StickDad History** (handle @StickDadHistory if available). Channel art in
`channel/`: `stickdad-banner.png` (2560×1440), `stickdad-logo.png` / `stickdad-logo-800.png`.
From episode 2 on, the father can mention the channel name in the outro.

All of the owner's video-making reminders for every channel are summarised in Vietnamese in `LUU-Y-LAM-VIDEO.md`; add each new reminder there too.

## Style
- Stick-figure characters: big round white head with a lavender crescent shadow, thick black
  ink outlines, stick arms and legs, black dot hands, white oval feet, detailed period costumes.
- Characters and backgrounds are drawn by code in `index.html` (Xưởng Nhân Vật Sử). New scenes
  go in its `SCENES` table; new parts in `HAIR`, `HATS`, `OUTFITS`, `PROPS`.
- European episodes: keep the two sides visually distinct. England = white surcoat with the red
  St George cross (`knight_en`, `archer` with a cross badge, `stgeorge` banner); France = royal blue
  with gold fleurs-de-lis (`knight_fr`, `fleur` banner); Henry V = `knight_royal` + `royalhelm`.
  English archers look ragged and muddy, French knights shiny. Henry V has `scar: true` (Shrewsbury
  arrow, 1403). Scenes: `field`, `hall`, `siege`, `river`, `camp`, `parchment` (use it instead of
  `paper` for infographics). Effects: `shot.fx` (`stakes`, `arrowstorm`, `groundarrows`, `campfire`,
  `splash`, `rays` for Joan's voices, evidence visuals `route`/`pin` (on `map1429`, pass `dy: 16`),
  `doc` (old document card: title, quote, seal, the clerk's sketch of Joan), `timeline`, `crowd` for army size, `label` for infographic captions) and per character `mud` (0..1), `shiver`, `rot` (-84 = fallen face down). Owner chose the original wide-shot style
  (not the close-up test in `episodes/03-agincourt/style-test-closeup.png`).
- Narration voice: calm documentary narrator, light dry humor, serious at sad moments.
- Framing (since episode 1 revision): a modern-day father tells the story to his 16-year-old
  son in their living room. Intro: son plays a samurai game on his phone, father asks if he
  knows about real samurai, invites him to sit and listen. Outro: back on the sofa, father asks
  if he wants the next story and tells viewers to like and subscribe. Dialogue shots have
  `id` ("intro-1"…), `speaker` ("father" = Charon, also the narrator; "son" = Puck) and use
  the `livingroom` scene, `tshirt`/`hoodie` outfits, `glasses`, `book`, `phone`, `sit` pose.
- From episode 4 on (owner's request): at the big dramatic moments father and son also step into the
  historical scene (ids `talk-<place>-1/2`, standing in the foreground) and discuss it: the son asks,
  the father gives a concrete opinion or analysis. Back up key facts with evidence visuals (maps,
  routes, documents, timelines), all drawn by our code.
- YouTube safety: no graphic violence or crude words. Avoid "kill", "murder", "head" (as a
  trophy), "blood", "suicide" described graphically. Use "fell", "struck down", "was gone".
- Copyright: scripts are original; images are drawn by our code; music is synthesized by
  `tools/make-music.py`. Never add downloaded music, images or clips.

## Episodes
Folder numbers are the order they were written; **upload order** is what viewers see.

| Upload | Folder | Topic | Status |
|---|---|---|---|
| **1st** | `episodes/02-okehazama` | Battle of Okehazama (1560), "2,000 vs 25,000" | Channel opener. Intro written as the first meeting (son playing a samurai game). Script and frames done; render with ElevenLabs |
| **2nd** | `episodes/01-47-ronin` | The 47 Ronin (1701–1703) | Final video done (Gemini voice, father/son intro and outro, 3 Shorts). Owner wants it kept as is; do not re-voice with ElevenLabs |
| 3rd | `episodes/03-agincourt` | Battle of Agincourt (1415), first European episode | Video done (10:21, ElevenLabs voice, medieval music). Intro refers back to Okehazama; ends teasing Joan of Arc |
| 4th | `episodes/04-joan-of-arc` | Joan of Arc (1429–1431), continues Agincourt | Script (owner's rewrite) and frames done. Intro picks up the "farm girl" question; outro teases Alexander the Great at Gaugamela. Music stops for the darkest day (2.5 s lead). Video done (12:11, ElevenLabs voice, one take per shot) |
| 5th | `episodes/05-gaugamela` | Alexander the Great, Battle of Gaugamela (331 BC) | Owner's Vietnamese script adapted to English with father/son framing. Video done (10:06, ElevenLabs, one take per shot, `ancient` music palette). Evidence: campaign map, battle maps, Babylonian clay tablet, Pompeii mosaic. Outro teases the Honnō-ji Incident |
| 6th (special) | `episodes/06-tyre` | Alexander and the Siege of Tyre (332 BC) | Owner's Vietnamese script adapted to English and extended at the owner's request to show Alexander's strategy, creativity and speed. Video done (9:43). First episode with real animation (tools/build-anim.js) and more evidence visuals (Arrian quote, wall height comparison, murex dye snail, siege timeline, causeway map then/now, PNAS 2007 drill-core section). ElevenLabs, `ancient` music. Outro teases the Empty Fort Strategy (Three Kingdoms legend) and promises Japan later |
| 7th | (next) | Empty Fort Strategy (Zhuge Liang, legend from Romance of the Three Kingdoms) | Teased at the end of Tyre; treat as legend, say how much is true |
| later | (ideas) | Honnō-ji Incident (1582) | Mentioned in the Okehazama ending; teased at the end of Gaugamela |

## Pipeline (run from the repo root)
1. Write `episodes/<NN-name>/shots.js` (narration, scene notes, characters, YouTube package,
   `music_moods`). Copy the structure of episode 2.
2. `node tools/build-episode.js episodes/<NN-name>/shots.js` → 1920×1080 frames + `episode.json` + `voiceover.txt`
3. `node tools/build-prompts.js episodes/<NN-name>` → `prompts.jsonl` (one AI prompt per shot)
4. `node tools/build-script.js episodes/<NN-name>` → `scripts/<NN-name>.md`
5. `python3 tools/make-video.py episodes/<NN-name> --model gemini-3.1-flash-tts-preview`
   → `<NN-name>.mp4` with Gemini voice (voice Charon). Dialogue shots use
   `--dialogue-model` (default gemini-3.8-flash-tts) to spread the free quota. Voices one request per section and splits
   at pauses, to fit the free tier; falls back to other TTS models on blocks or quota.
6. `python3 tools/make-music.py episodes/<NN-name>` → `<NN-name>-music.mp4` (final video).
   Music stays at one fixed level, 18 dB under the voice (owner asked for no ducking).
   The voice is extracted with `aresample=async` so it cannot drift ahead of the picture (fixed Nov 2026;
   episodes 2–4 were re-mixed).
   Final loudness −14 LUFS. Palette from `music_palette` in shots.js: default Japanese (koto,
   shakuhachi, taiko); `"medieval"` for European episodes, `"ancient"` (same instruments on the Hijaz scale) for the ancient Near East (lute, recorder, hurdy-gurdy, war drum,
   tabor, choir, church bell, horn; D Dorian). `--music-only` writes `build/music-preview.mp3`
   from the estimated timing, before any voice exists. Mood `"silence"` stops the music for a section
   (the previous section fades out at the boundary); medieval mood `"triumph"` is a heroic return
   ending on a D major chord. A shot's `lead: 2.5` adds seconds of silence before its narration.

6b. Animation (from the Tyre episode on): a shot can define `anim: (t, sec) => ({ fx, characters, background, ... })`
   for t = 0..1 over the shot. `node tools/build-anim.js episodes/<NN-name> --fps 15` renders frames to
   `build/anim/<id>/` (needs `episode.timed.json`, so run make-video once first); make-video.py then uses
   them instead of the still. Every shot also gets ambient motion: drifting waves, flickering flames,
   bobbing ships, falling rain and sand, breathing characters. Drawing code reads the clock as `ANIM`/`ASEC()`.
   Useful animated FX: `route`/`arrow` with `p` (draw themselves), `mole`/`causeway` growth, `volley`
   (arrows in flight), `breach`, `craneship`, `ramship`, evidence cards `heightcompare`, `murex`, `coresection`,
   `doc`, `timeline`, and engineering diagrams `blueprint` (white-on-blue; modes `piles`, `crane`, `chains`).
6c. Sound effects (synthesized in make-music.py, never downloaded): a shot can list
   `sfx: [{ type, at, every, until, gain }]` with types `hammer`, `boom`, `fire`, `thunder`, `whoosh`;
   they are mixed about 10 dB under the voice.

7. Shorts: `python3 tools/make-short.py episodes/<NN-name> --shots ... --title ... --out ...`
   (vertical 1080×1920 cut from the finished video; see `episodes/01-47-ronin/shorts.md`).

Rendered videos and `build/` are git-ignored; send finished videos to the owner as files.

## Animation toolkit (optional, installed Nov 2026 at the owner's request)
- Agent skills in `.claude/skills/`: official Remotion skills (`remotion-*`, from remotion-dev/skills) and
  GSAP skills (`gsap-*`, from greensock/gsap-skills, MIT).
- npm libraries in `tools/motion/` (own package.json; run `npm ci --prefix tools/motion` in a fresh container):
  SVGO, Satori (SVG); GSAP, Anime.js, Motion, dotLottie (animation); Remotion, Motion Canvas (video);
  Three.js, React Three Fiber, Drei, Rapier, Postprocessing (3D). The main pipeline (build-episode,
  make-video, make-music) does not depend on them. Remotion is free for individuals and companies of up
  to 3 people; larger teams need a company license.
- Keep the channel style: characters and scenes still come from `index.html`; these tools only animate them.

## Environment notes
- Voice engines:
  - **ElevenLabs connector (preferred from episode 2; owner has a paid plan).** Run in a session on
    the `lichsu` environment, which allows `elevenlabsusercontent.com` so generated audio can be
    downloaded. For every shot in episode.json: `creative_generate_speech` with model `eleven_v4`,
    voice = narrator/father "Marcus K - Calm Documentary Narrator" (3H55HGnNE1XjYxigHSAS) or
    son "Brayden - Conversational Older Teen" (3XOBzXhnDY98yeWQ3GdM); reuse one flow per episode;
    poll `creative_get_flow_run_status`; download the first take's `content_url` with curl to
    `episodes/<NN>/build/audio/<shot id>.mp3`. Then `python3 tools/make-video.py episodes/<NN> --engine files`.
    Costs about 1 credit per character per take (the son's voice costs about 2.4×). To save credits
    (owner's preference from episode 3 on) pass `generations_count: 1`: one take per shot halves the cost.
    eleven_v4, flash and multilingual cost the same, so keep eleven_v4 for a consistent voice.
  - Direct ElevenLabs API (`--engine elevenlabs`, env var `ELEVENLABS_API_KEY`) also works if a key is added.
  - Gemini (free fallback, env var `KEY`): see step 5.
- Free tier: 10 TTS requests per day per model; resets at midnight Pacific time.
- Python needs `scipy` (`pip install scipy`); ffmpeg and Playwright are preinstalled.
- Work branch: `add-47-ronin-script` on github.com/tdkhangg-arch/lichsu.

## Second project: Bà Nhung Vlog (Vietnamese)
The owner also runs "Bà Nhung Vlog" (Vietnamese videos, files on the owner's Windows PC under
`D:\TẬP LÀM VIDEO AI\CHUYỆN LẠ KỲ THÚ\`). Everything learned from that project's session is in
`ba-nhung-vlog/KIEN-THUC.md` and the handoff `ba-nhung-vlog/BAN-GIAO.md`; read them before working
on it. Its rules (Vietnamese, banned words, GOHA/iContent tools) differ from StickDad History.

## Third project: World Disasters channel (English, separate channel)
A separate YouTube channel about real disasters around the world (name not chosen yet; proposal
"Moments Before"). Narrator only, no father/son framing. Stricter tone and safety rules than the
history channel. Plan, channel name ideas and the first-season episode list: `disasters/PLAN.md`.
Scripts in `disasters/scripts/`. Episode 1: Halifax Explosion (Canada, 1917), narration written.
Reuse `index.html` and `tools/` for visuals, voice and music.

## Fourth project: MINKU, international "What If" channel (English, separate channel)
Channel name **MINKU** (owner, 30 Dec 2026). The protagonist has **no name and never speaks**: everything he says is told by the
narrator as "you". "Zero" is only the nickname the arena laughs at and later chants. Film 1 "The Shadow": current script is version 2
(`whatif/01-shadow/script2.py` → `script-ban2.md`, `KICH-BAN-CAI-BONG-BAN-2.docx`, built with `build2.py`); version 1 is kept. All voices are
recorded (raw takes in `whatif/01-shadow/giong/`, cut with `cut_voices.py` and `thu2.py`; full read-through: `nghe2.py`). Channel art: `whatif/channel/`.
Rook fight (97.66 s, `ba-nhung-vlog/vo/`, comp `Shadow-Tran4`, `tran4.sh`): re-staged version with strike effects **approved by the owner 30 Dec 2026**; keep as is (31 Dec: owner also declined a re-render with wind).
Crowd characters and bridge scenes approved 30 Dec 2026. Owner feedback applied: fire hounds are now 3D (`cho3.ts`), gallop on the ground and leap only when ZERO flies; crowd always stays inside the stands; a hit must really connect (hound rams ZERO's belly), never pass by.
Built the same day, waiting for the owner's review: bridge `Shadow-NoiDong`, fight 2 `Shadow-Bram` (purple), fight 3 `Shadow-Isolde` (ice), fight 4 `Shadow-Wren` (red). Each is `src/Tran*.tsx` + `sfx_*.py` (shared sound kit `tiengkit.py`), rendered with `noi.sh COMP FRAMES CHUNKS WAV NAME`. Shared pieces: `NoiDong.tsx` (engine `dungPhim`), `vatthe.ts` (3D props), `sanbong.ts` (floor shadows, cracks), `guong.ts` (mirrors), `dan.ts` `CHU` (bosses, king). "All at once" is built: `Shadow-TatCa` (`TranTat.tsx`, 77.6 s, `sfx_tatca.py`), between Wren and Cassian; ZERO flies up to the stands and hands his glasses to a guard in the front row, so he has none against Cassian; at the end Cassian sweeps one arm and a golden whirlwind throws all four bosses over the wall. Next: join the whole film. Never run more than 4 renderers at once (memory).
Avoid single raised fingers in close-up (reads as a rude gesture).

**Owner's rules for the fights (30 Dec 2026, evening; keep for every later scene):**
- The base is what was learned from the MIKO channel (cutting rhythm, coiled punches, constantly changing camera, weight in flights and landings). Tricks from elsewhere (e.g. the owner's `cartoon-shorts.zip`: eyes react first, then head, then arms; a shockwave makes things react when it reaches them) are only added where they fit. That zip is licensed for private use: never commit its files.
- Fights must feel cinematic, smooth and soft, never stiff: anticipation, full extension, follow-through, recovery, motion blur, slow-motion at the key moment.
- Every opponent has their own set of moves: Rook fire and hounds, Bram gravity and rocks, Isolde ice and mirrors, Wren threads and puppets. Do not repeat moves between them.
- Every character must be built like ZERO: volume, visible shoulder, elbow, hip and knee joints, hair and clothes that swing with the motion (see `isd`/`isw`/`tocD` in `nhan3.ts`, `mem` and `quan` in `TranIsolde.tsx`). No flat "paper" people, no long rigid cone skirts that hide the legs.
- ZERO's shadow moves like flowing ink: it slithers, wraps around and swallows (`muc3`, `bongZ` in `TranBram.tsx`, `ranMuc` in `TranIsolde2.tsx`). Pits and craters are big, deep and 3D.
- **General camera rule for every scene of every fight (owner, 30 Dec 2026, late evening):** the cutting must alternate wide, medium, close and extreme close-up (eyes, fists, feet, hilt); never two similar framings in a row, no shot stands still, and viewers love eye-catching camera moves and beautiful effects: crash zoom, whip pan, orbit, low and high angle, slow motion at the climax, god rays, bloom, dust, blurred foreground. Tools: `Nan` list and `may` options of `dungPhim` in `NoiDong.tsx` (`nan`, `vut` whip-pan cuts, `ngang` letterbox, `bui`; hits automatically punch the zoom and blur). **Before rendering any fight, run `node soat.mjs COMP`** (contact sheet, two frames per shot) and check the rhythm, faces covered by effects, camera inside walls, empty frames. Only then render.
- Hands really hold things: fingers wrap the grip (`kiemHS` with `canh`, tay `cam`), never a prop glued to a fist. Entrances of bosses are grand (see `TranIsoMo.tsx`). ZERO's big shadow is the 3D ink dragon `ran.ts` (`mangXa`). Backgrounds must be crisp, not blurry.
- **Distance and power (owner, 31 Dec 2026):** keep the two fighters clearly apart; when they are too close the picture gets messy. Energy attacks must be huge and spectacular (a ball is held overhead, never a small horizontal beam). Flying, falling and landing get their own cinematic shots.
- **Varied moves (owner, 31 Dec 2026):** no long stretches of close-range punching and kicking. Each exchange is a different trick (illusions, thrown weapons, shadow hands, dragon riding, teleport clashes) and uses the set. Flying must be soft: use `bay.ts` (`bayP` body follows the path, `cong` smooth curves). Magic circles behind a boss always face the camera from behind him (`VPH`).
- **Damage persists between scenes and fights (owner, 31 Dec 2026):** arena damage is 3D in `canh.ts` (`VET.lv`: 1 after Rook, 1.1 Bram, 1.2 Isolde, 1.3 Wren, 1.4 TatCa, 1.5 wall hole by Cassian, 1.6 after Cassian 2); harbour damage in `cang.ts` (`VOC` times; scene `ten: "cang"`, T = seconds of part 1, 100 + t in part 2, 200 in part 3). The place outside the arena in the Cassian fight is this white harbour town, never Rook's brown street.
- **Wind (owner, 31 Dec 2026):** every scene has wind moving hair, capes and trouser legs, plus dust, leaf bits and wind streaks (`gio.ts`, on by default in `dungPhim`; per scene `gio: 0..`, per film `may.gio`, `may.tuyet` for snow; underwater = 0).
- A fall needs a cause: while ZERO mourns his shadow (Cassian 2, 68-72 s) Cassian rises behind him and slams a sun ball into his back, that is why he falls.
- When the shadow takes a hit it must be readable: it arrives before the hit, holds, burns away (`chayDan`), then is gone.
- **Approved scenes stay untouched (owner, 31 Dec 2026):** the Rook fight is final, without the new wind. Never re-render or change an approved fight unless the owner asks.
- Light must look soft and radiant, never coarse or blocky. Hands near a face are closed fists or a real grip, never a loose finger. Spectators must not appear huge in front of ZERO.
- **MINKU formula (owner, 31 Dec 2026):** MIKO (power, cinematic speed, strong contrast) + TOI (simple, readable, warm humour, soft light) = stylised stickman with volume, action plus What If, cel-shaded cinematic light, narration that follows the emotion. Every strike has all stages: drop the weight and coil, hip rotation, accelerating reach, exact contact, **freeze on impact**, recoil of the opponent, follow-through and recovery; hair, clothes, dust and ground react. Camera library: low angle, bird's eye, extreme close-up, Dutch angle, orbit, whip pan, tracking, crash zoom. Pace: action 0.8-2 s per shot, story 2.5-4 s, climax longer or in slow motion. Effects interact with space, ground, light and characters.
- The impact freeze is automatic in `dungPhim` (`mocKhung`/`khungT`: every sudden jump of a scene's `rung` freezes the acting 3-6 frames, then catches up; sound stays in sync; `may.khung: false` turns it off). Dutch angles: `{ tu, g: [14, 8] }` in a `NAN` list. In pitch-dark scenes turn the wind down (`may.gio`), otherwise dust glows.
- **Chapter 7 "Your statue" (owner, 1 Jan 2027):** the unveiling takes place in the academy courtyard where ZERO first walked in (set `truong`), not in a rain town: people rush out to look, crowd gossips and whispers all around. Add a scene where ZERO smashes his own statue to pieces, which makes the five who wronged him furious.
- **Save tokens without lowering quality (owner, 1 Jan 2027):** call a helper agent, tool or voice recording only for a concrete, named job, otherwise do the work directly. Read only the code lines needed, never whole files; write a whole scene first, then check it in at most two contact-sheet rounds (one sheet per round, 12-18 frames) plus one check after rendering; batch all fixes together; render once; keep progress messages short.
- **The training rock lies at the foot of a giant mountain (owner, 1 Jan 2027):** he hits it every day; on the last day of year 7 one gathered punch blows the whole mountain away (`DauNui.tsx`, comp `Shadow-C6N`, set `channui` and `NUI` in `demvuc.ts`). It replaces the small exploding boulder and the old punch at the sky in chapter 6.
- **Real expressions for every situation (owner, 31 Dec 2026):** never one mood for a whole scene. Emotion follows the beat: wary before a blow, one eye shut on impact, then pain, then teeth gritted; holding back tears before crying; stunned before grieving; panting when worn out; squinting at light. ZERO may stay deadpan in the comic early fights, but reacts when something really happens. Moods live in `mat.ts` (`nham trung gong choi ngo sung nen khoc thuong lo canh kiet nhenhom kieu dien hoi ne tap` plus the older ones); `nhin` makes the eyes react first, then brows, then mouth, slow for sad moods, and adds blinking and breathing. A mood name that does not exist silently shows a blank face: check names. Sheet of all faces: comp `Shadow-Mat`. Check chosen seconds with `LUC="1.2 3.4" RA=file.jpg node soat.mjs COMP`, and a few consecutive frames for a transition.
- Before sending any render: check length, loudness and black frames and look at the contact sheet (`bash kt.sh FILE NAME` in `ba-nhung-vlog/`), then send the file. Say plainly that motion and sound were not watched or heard, only stills and measurements.
- Render status 31 Dec 2026: versions with wind and the new expressions are rendered (restarted from the beginning) one by one by `ba-nhung-vlog/hang5.sh` (list `hang5.txt`, log `vo/out/hang.log`) in the order Cas2, Cas1, Cas3, TatCa, Wren2, Isolde3, Bram2. The outputs are git-ignored and are lost with the container, so send each one to the owner as soon as it is done. The bridge `Shadow-NoiDong` has no wind version yet. After the owner's review: join the whole film.
- **Flight follows the blow (owner, 31 Dec 2026):** the body must fly exactly along the direction of the punch (a diagonal punch sends the opponent diagonally, never straight up).
- **Climax effects must be massive (owner, 31 Dec 2026):** layer several at once instead of a few thin bolts and rings. Shader kit `sam.ts`: `tranBao` (swirling storm ceiling with flashes and a hole), `khiPlasma` (aura around a flying body), `noPlasma` (plasma blast), `beCong` (shockwave that bends the picture). A big explosion has stages: cracks, light beams, implosion, silence, blast, slow-motion wide shot.
- **Cassian 3 is final: approved by the owner 31 Dec 2026** (`TRAN-CASSIAN-3D.mp4`, 117.15 s). Do not change or re-render it unless the owner asks.
- **Owner, 31 Dec 2026: "các trận tạm ok"** (provisional OK for the fights sent so far: TatCa, Cassian 1 and 2; Cassian 3 is final). The new Wren, Isolde and Bram versions (2C/3C) were still rendering at that moment, so they still need the owner's look.
- **Story parts (owner, 31 Dec 2026: "em tự dựng tự sửa trước"):** the assistant builds and self-reviews the non-fight chapters of `script2.py` before sending. Built: cold open `Shadow-MoDau` (`MoDau.tsx`, 39.4 s, `sfx_modau.py`, output `xd6/out/MO-DAU-A.mp4`): the standing Grand Gauge is in `vatthe.ts` (kinds `thuoc`, `kim`, `brang`, `tru`), `THUOC.dung` in `canh.ts` hides its wreck; scared shadows behind the laughing crowd `bongTuong`; cliff push flashback. On-screen words appear exactly when the narrator says them. Next: chapters 1-8, 15, 16 (not built yet).
- **Decisive blows of Wren, Isolde, Bram (owner agreed 31 Dec 2026):** `caotrao.ts` adds layered climax effects, one step lighter than Cassian: `tuLuc` (energy sucked in), `cuNo` (blast, lightning, shockwave, embers), `khiBay` (aura on a falling body), plus one signature each: `toTung` red silk (Wren), `bangBung` ice needles (Isolde), `trongLuc` gravity lens (Bram). Sound: `noTo` in `tiengkit.py`. Never let the flash cover a face in close-up (`sau: true`). Queue `hang7.sh`, outputs `xd4/out/TRAN-WREN-2C`, `TRAN-ISOLDE-3C`, `TRAN-BRAM-2C`.
- Status 31 Dec 2026, 20:20 UTC: `TRAN-WREN-2C`, `TRAN-ISOLDE-3C`, `TRAN-BRAM-2C` and the cold open `MO-DAU-A` are rendered, checked and sent; the owner has not reviewed them yet. The render queue is empty. Chapters 1-8, 15, 16 wait for the owner's OK on the storytelling style of the cold open.
- **ZERO's look follows his age (owner, 31 Dec 2026):** in the cold open he is a weak boy without any power, never the muscular fighter. 3D stages in `GDZ` (`nhan3.ts`), used as character keys in `nguoi`: `z13` (arrival), `z16` (thin, small, old patched uniform, odd socks; cold open and cliff), `z18` (year 2), `z21` (year 5), `zero`/`tran` (23, the return and all fights). Ages follow the recorded voice (13, 16, plus seven years). The five as students: `rookH`, `bramH`, `cassianH`, `isoldeH`, `wrenH`, for every scene before the fall. Sheet: comp `Shadow-Tuoi`, `whatif/01-shadow/zero-3d-theo-tuoi.jpg`, `hoc-sinh-3d.jpg`. Weak body language: hunched, hands clutched (`RUT` in `MoDau.tsx`). The weak look belongs to the past only; he returns to the arena at 23 in the teal jacket. 
- **Cold open, version E (owner, 31 Dec 2026), 64.65 s, `MO-DAU-E` (`hang8.sh`, replaces A-D):** seen through ZERO's own eyes while he falls ("every time you blink, you remember why"). Every scene change is a real blink (eyelids close and open, blur: `mi`, `veMi`, `nhoe` in `MoDau.tsx`) and opens on one memory from when he was 16: the crowd laughs and he measures 0; Cassian reaches S and stops just short of SS (needle and glass never bend or break); his shadow secretly measures itself past SS ("SHADOW: ???"); the other four each get an S over the head; the push at night. At the bottom a stain of darkness spreads (`loangMuc`), opens two eyes, the shadow rises out of it and catches him in its arms (`canhDo`, old line 45 "Something catches you. It has your hands."). Then he wakes at the bottom of the abyss (`dayVuc`) lying down while his shadow stands, cracks its knuckles, title. In memories the five are students (`rookH`...). Each scene group is written in its own local time and shifted by `KU`/`DV`/`DD`/`DB`/`DT` (`doi`; `OFF` in `sfx_modau.py`). Unused finished shots for chapter 8 (scared crowd shadows, shadow crawling toward the sun) are kept in `CSCU`. **To fix when building later chapters:** "Ten years earlier" becomes "Three years earlier"; the three "back in the arena" lines (second needle D, B, A) and chapters 4, 5, 8 must not repeat the fall, the waking or the shadow measuring itself.
- **Living worlds (owner, 1 Jan 2027; every street, school and town scene):** a place is never a plain backdrop with characters pasted on it. Everything around breathes like an animated film: trees and grass sway in the same wind as hair and clothes, leaves fall, birds, clouds and their shadows, flags, smoke, water, lit windows; people live their own lives in several depth layers (walking, chatting, sweeping, running, looking out of windows) and react to what happens; foreground objects pass close to the lens; light, floor shadows, dust and depth of field tie the characters to the place.
- **As in real life (owner, 1 Jan 2027; every scene):** whatever happens on screen must work the way it does in reality: people look where they walk and keep a natural distance, feet do not slide, things have weight, water, cloth, smoke, birds and light behave as they really do, everyone does something a real person would do there. Fantasy only where the story asks for magic. For people walking away, the rig turns heads toward the camera: cancel it as `veNguoi` in `Truong.tsx` does.
- The school is called **MINKU Academy** (owner, 1 Jan 2027), never Vesper. The recorded line "Vesper Academy sits on a mountain..." must be re-recorded when chapter 1 is built.
- **MINKU Academy is huge (owner, 1 Jan 2027):** show its scale with aerial and travelling shots, and always the arena next door. Scene `ten: "toan"` (`toancanh.ts`): three-tier castle on a mountain, long stone bridge to the gate, the Hollow, a giant colosseum on the next peak joined by a bridge, clouds, waterfalls, balloons, tiny walking people (characters there use `ck` 0.12). Scene `ten: "truong"` (`truong.ts`): the courtyard with living trees, fountain, pigeons, tall keep behind, right side open to a balustrade and the arena. People and their business: `LOP`, `veNguoi` in `Truong.tsx` (depth sorting plus `cheKhuat` so walls, trunks and lamps really hide them). Tests: `Shadow-Truong` (16 s), `Shadow-TruongLon` (24 s, `hang9.sh`, output `xd7/out/TRUONG-LON-A.mp4`).
- **Chapter 1 "Zero" built (1 Jan 2027, owner approved the school look: "Ok e. Làm tiếp cảnh tiếp theo"):** comp `Shadow-C1` (`Chuong1.tsx`, 67.6 s, `sfx_c1.py`, queue `hang9.sh`, output `xd8/out/CHUONG-1-B.mp4`, sent 1 Jan 2027). Interiors in `noithat.ts`: `lesanh` (great hall with the Gauge, tables, floating candles), `nhatam` (hot baths), `gacmai` (attic). Planted: the letter's signature is ink that opens two eyes, the second needle under cobwebs, the boy's shadow on the attic wall twirling the mop like a staff. Inserts (letter, ledger, bench) must be drawn on the character layer `h`, not on `e` (bloom washes them out). Students `sv0`..`sv17`, `giaosu`, `kysu` in `HS`. Anything in `canh.ts`/`toancanh.ts` that depends on a global (`TRANH`, `CUA.g`) must be set in the scene's `cam`, otherwise render chunks differ.
- **Chapter 2 "The Five" (1 Jan 2027, the bullying chapter):** comp `Shadow-C2` (`Chuong2.tsx`, 62 s, `sfx_c2.py`, queue `hang10.sh`, version C rebuilt after owner feedback, output `xd9/out/CHUONG-2-E.mp4`). Each of the five gets a name plate with an S and a cruelty of his or her own: Rook burns homework, shoes, then the only photo of ZERO's mother (the photo is an insert that burns in real time, music stops); Bram presses his forehead to the floor; Isolde freezes him to an ice mirror all night (the shadow's eyes open behind his reflection); Wren makes him dance on a dining table while the hall claps; Cassian only holds the door open (new set `khocho` in `noithat.ts`). Ends in the attic: chalk tally, and the shadow on the wall holds the chalk. The old last line ("Back in the arena...") is dropped. ZERO's mother = `me` in `HS`.
- **Chapter 3 "Something is late" (1 Jan 2027):** comp `Shadow-C3` (`Chuong3.tsx`, 69.7 s, `sfx_c3.py`, queue `hang10.sh`, output `xd10/out/CHUONG-3-D.mp4`). New sets in `noithat.ts`: `phongbe` (bedroom at six, same bed position as `gacmai`, star lamp `SAO`), `lophoc` (classroom, desks `BANH`). Sleeping is always `ngu()` + quilt `chan()` from `Chuong2.tsx` (lying along the bed under the quilt). Shadow on a wall = `bongV`, shadow in the flesh = `bong3`, floor shadow = `bongNen` in `Chuong3.tsx` (the ink shadow laid on the floor; `bongSan` is the old flat blob). Students seen from behind need `che: undefined`. 
- **Chapter 4 "One finger" (1 Jan 2027):** comp `Shadow-C4` (`Chuong4.tsx`, 51.6 s, `sfx_c4.py`, queue `hang10.sh`, output `xd11/out/CHUONG-4-A.mp4`). New night sets in `demvuc.ts`: `maingoi` (academy roof, moon, lit castle) and `mepvuc` (cliff edge: land z > 0, abyss z < 0, rock face straight down); `TROID.do` 0..1 turns the sky from blue to betrayal red, `TROID.roi` = 1 below the edge (both set in `cam`). Cassian offers the hand he refused in chapter 2; the shadow tugs ZERO's coat, he goes anyway; four "locks" (hounds, ice, threads, weight), each with a click; one finger in side profile against the huge moon; the shadow left on the grass turns demon with rage, dives after him, hears "goodnight, shadow", softens to jade, "Not tonight". Ends on two hands almost touching and a jade flash. The old "Hold that thought" line is dropped. Generic floor shadow: `bongDat` in `bongma.ts`; `troi: true` for a shadow in the air. Side silhouettes may use the painted moon of shot 17. Next: see chapter 5.
- **Chapter 5 "The bottom" (1 Jan 2027):** comp `Shadow-C5` (`Chuong5.tsx`, 52.4 s, `sfx_c5.py`, queue `hang10.sh`, output `xd12/out/CHUONG-5-B.mp4`). New set `dayvuc` in `demvuc.ts` (bottom of the abyss: shallow pool, moon shaft, glowing mushrooms, drops, star slit above; `DAY.khoe` lights everything up, `DAY.tr` = moon shaft strength; camera must call `dat()`). Calm chapter, three memory inserts (`kyUc`). The shadow is `bongMa` with `thuan` 0.88 and glasses drawn in jade light (`kinh`, from "Same glasses" on); sulks, sits down at eye level, "People step on shadows. You wished me sweet dreams." with a jade tear; Cassian's inner fire eats his shadow thin; "Me." = giant shadow (`ck` 6.3). Ends on tying the shoelaces (`giay`) and both in the same stance. Next: see chapter 6.
- **Chapter 6 "Seven years in the dark" (1 Jan 2027):** comp `Shadow-C6` (`Chuong6.tsx`, 75.6 s, `sfx_c6.py`, queue `hang10.sh`, output `xd13/out/CHUONG-6-A.mp4`). Four lessons in the `dayvuc` set: falling (fast-cut falls `veCu`, counter `dem`), walking off a ledge until he forgets to fall, shadow size follows the light (ZERO holds a glowing mushroom: raised = tiny shadow, on the floor = giant; the giant copies his punch and breaks the cliff wall), hitting one boulder at 16, 18, 21 and 23 until it explodes. Year 7: a punch straight up cracks the lid of darkness (`napToi`, `chumNang` sunbeams): first sky, happy tears. Mystery planted: the back of the pocket gauge has a black dot spinning (`thuocTui`). The shadow's fingertips dissolve, it hides the hand, and its jade glasses go out, so it wears none from chapter 7 on. Strikes use `zd` + `DOND` (fight engine), acting uses `ze`. The old "In the arena" line is dropped. **Owner asked (1 Jan 2027) for a duel ZERO vs his own shadow before the chapter ends:** `Shadow-C6D` (`DauBong.tsx`, 49.4 s, six new voice lines `giong/chuong6-bong-1..6.mp3`), inserted around the "Year seven" shot by `ghep6.sh`, shared sound `sfx_c6b.py`; the full chapter is 125 s, output `xd13/out/CHUONG-6-B.mp4`. He loses for six years (counter LOSSES 1 to 2,190: ink puddle, mirror kick, ink tentacles, five clones, giant slam), then in year seven wins: ink blades, ink dragon chase up the well, "a shadow can only follow, so you move first", dives through the dragon, last punch stops a hand's breadth from its face and the wind breaks the wall. The shadow smiles and kneels; ZERO kneels too. Later scenes may refer to this kneeling. Next: chapter 7 "Your statue" (rain town), then 8, 15, 16.
- Cassian 3 from 1:02 (Dec 31): the sun implodes and explodes, ZERO leaves the giant shadow (which turns into the ink dragon) and punches Cassian himself diagonally into the clouds; `DN`/`DT` in `TranCas3.tsx` are inserted seconds. Partial re-render: `noi_cas3.sh`.
- **Owner, 1 Jan 2027, feedback on chapter 2 ("sao em toàn quên lời anh dặn"): check this list before every render of every scene, not only fights.**
  - *No puppet motion:* never pass a bare pose. Give `nguoi` a time function `pf` (plus `Xf` when moving) or use `veNhom`; both run the spring engine `mem3.ts` (`lo`: torso leads, shoulders, forearms, head follow and overshoot; hair and clothes lag). `lx` = stiffness (1 soft, 1.5-2 quick acting, 3 clapping or strikes). Every pose change has anticipation and settle. Crowd laughter = `CUOID`/`cuoiD` (bouts, shaking shoulders, holding belly, bending over), never a sine wobble. Check 10 consecutive frames 0.05 s apart, not only single stills.
  - *Human sounds must be real:* laughs and claps come from ElevenLabs SFX recordings in `vo/tieng` (`cuoidam cuoinhom cuoikhay vomot vohoan vonhip ongo naclen mucchay`), placed with `that()` in `sfx_c2.py`, which never changes the pitch. Never use the old `cuoi1-3`, never pitch-shift a voice (it sounded like a goat), never synthesise claps from noise.
  - *The shadow* in story chapters is `bongMa` (`bongma.ts`): deep violet ink body with faint stars, flowing ink hair, scarf and cloak, almond eyes, feet dissolving into mist; mysterious, beautiful, soft. Never a stick figure or a flat blob.
  - *The shadow was a demon, tamed by kindness (owner, 1 Jan 2027):* it crawled out of the dark with horns, claws, red eyes and a jagged grin to swallow the six-year-old; he said goodnight to it, so it stayed, and night after night it lost the horns and claws and grew to look like ZERO (told at the start of chapter 3, new voice lines in `giong/chuong3-quy.mp3`). In code: `thuan` of `bongMa` (0 demon, 0.33 eyes turn from red to jade, 0.6 no horns left, 0.8 default = ZERO's hair and jade outline, 1 = the `bong` of the abyss and the fights). Use `thuan` by story time: night 1 = 0.16, night 1,000 = 0.45, age 16 = 0.8, abyss and later = the 3D `bong`. A flash of the old demon may return when ZERO is in mortal danger.
  - *Bullying must hurt:* show ZERO's pain in close-up (`nuocMat`, moods `nen khoc cuoiep`), hope first and then taken away, and the five enjoying it or not caring, so the viewer is angry for him.
  - *Do it right the first time:* the owner does not want to lose time on repeated versions.
- **Lessons from Zaz, "What If the FINAL BOSS Was Your Dad?" (analysis sent by the owner 1 Jan 2027; apply to what is being built and later scenes, never redo finished parts):** bird's eye down through the clouds, then cut to floor-level low angle; camera tracks a falling punch through layers of debris; side-profile clash with a fixed axis and clear silhouettes; **pre-hit zoom** on the opponent's shocked face one beat before the final blow; white and cyan speed lines along fists and feet; round cel-shaded smoke puffs and concentric dust instead of heavy smoke; **impact frame** 1-3 frames (dark violet background, yellow-white star at the exact contact point: `khungVa` in `Chuong2.tsx`), then **hold the pose 0.2-0.4 s**; sky and light change colour with the emotion (violet dusk, gold rim light); coil, strike in 3-4 frames, hold; headband and clothes drag behind; every landing foot kicks up dust and cracks the floor; small deadpan gags between tense moments.
- An area effect covers the whole arena (when Isolde freezes the crowd, everybody and everything freezes).

Version 2 of the fights follows the owner's own scripts: `Shadow-Bram2` (84.68 s, with a 3D tornado `loc.ts` and ZERO's shader beam `luong.ts`/`chuong` holding back the hammer, `sfx_bram2.py`), `Shadow-Isolde2` (87 s, `sfx_isolde2.py`), `Shadow-Wren2` (73.77 s, `sfx_wren2.py`); Isolde is now `Shadow-Isolde3` (91.6 s, new entrance `TranIsoMo.tsx` + `Shadow-Isolde2` from 2.7 s, `sfx_isolde3.py`); they replace `Shadow-Bram`, `Shadow-Isolde`, `Shadow-Wren` but reuse scenes from those files, so keep them.
Work on new scenes in the copy `ba-nhung-vlog/lam/` (git-ignored) while `vo/` is rendering, because every render chunk re-bundles `src/`; copy back afterwards.

Final fight ZERO vs CASSIAN: choreography approved 30 Dec 2026 (`whatif/01-shadow/KICH-BAN-TRAN-CUOI.md`, about 4 minutes, longest fight, ZERO is overpowered and thrown first). Built in parts: `TranCas1.tsx` + `BenCang.tsx` (76.9 s: arena, illusion, 12 hits, harbour: illusions, discs, anchor, sword waves, shadow burns blocking the sword, giant sword caught with both hands, long trench, light rope, dragon, teleport clashes), part 2 `TranCas2.tsx` + `TroiMay.tsx` (90.75 s, now with a neck grab, a dive to the sea bed `nuoc.ts` and a farewell where the shadow burns away; older outline: beam takes the shadow's arm, sky chase, sword rain, lighthouse, forty blows, noon, falls back into the arena), `sfx_cas2.py`; part 3 `TranCas3.tsx` (112.3 s, version 2 of 31 Dec 2026 after owner feedback: Cassian gathers all light into a huge plasma sun over his head, `cau.ts`; ZERO stands inside the giant shadow's chest, `HOA`; both throw one punch, shatter the sun and knock Cassian up through the clouds into the real sun, which takes his light and spits him out; ZERO dives down and lands; 5/5), `sfx_cas3.py`. **Owner's final decision (31 Dec 2026): Cassian LIVES. The sun strips his light and throws him back; he falls, no longer glowing, so chapters 15-16 of `script2.py` (cliff, witnesses, mop) stay as written.** Shadow with a missing arm: `CUT.k` in `nhan3.ts`; lighthouse: `vatthe` kind `hdang`. Paired-fight engine `vodoi.ts` (beats: who, which strike, how the other reacts), Cassian's light effects `anhsang.ts`. Owner asked for a knight's sword (`kiemHS`) and for Cassian's light to look radiant and real: use the shaders in `nang.ts` (`nang` sun glow with god rays, `luongNang` sun beams) plus `vungNang` and `buiVang`; glow goes behind the characters, never over faces. Sky/sea of clouds/ocean set for parts 2 and 3: `bien.ts` (scene `ten: "bien"`). ZERO wears no glasses here (`KINH.an`).

Animated second-person "What If" stories for foreign viewers, new original protagonist, settings that change per story
(not Vietnam, not Bà Nhung). Plan, protagonist options and pilot ideas: `whatif/PLAN.md`. Channel research:
`ba-nhung-vlog/NGHIEN-CUU-KENH.md`. Animation code (2D rig in 3D sets, flying, fights): `ba-nhung-vlog/vo/`.
