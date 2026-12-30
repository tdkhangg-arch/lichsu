# Fourth project: international "What If" channel (English)

Owner decision (Dec 2026): a separate channel for foreign viewers. New original protagonist, no link to Bà Nhung
and no Vietnamese village setting. Each story picks its own place and time. Reply to the owner in Vietnamese.

## Format
- Second person ("you"), 12-16 min, one self-contained film per video. Script and voice first, then pictures.
- Shape: 25 s cold open on the best moment, step back in time, small life, the change, rules, fun, cost, secret, choice, quiet ending.
- Something new every 35-45 s. Fights and flying are 3 or 4 peaks, not the whole film.
- Look: 2D character (code rig in `ba-nhung-vlog/vo/src/vo.tsx`) inside 3D toon sets (three.js), 60 fps.
- Original plots, titles, characters. YouTube limits generic, repetitive, mass-produced content: every film needs its own world and idea.

## Protagonist (chosen by the owner, 29 Dec 2026): `whatif/hero-sheet.jpg`
Head of option B with the clothes of option A. Code: `ba-nhung-vlog/vo/src/Hero.tsx` (`HERO`, `hero(lensColour)`).
- Curly blue hair, dark red round glasses, calm friendly face.
- Teal bomber with orange trim, cream shirt, yellow star; navy jeans with rolled cuffs; orange sneakers.
- One red sock, one yellow sock (small running detail).
- Signature: the lenses light up when a power switches on. Blue = flight, gold = strength, purple = time, green = shadow.
- Name (owner's choice): **Tun**, nicknamed **Zero** at the magic school because he has no magic. Unused options A and C stay in `Chinh.tsx`.

## First season ideas (not checked one by one against existing videos)
1. What If Your Shadow Had Been Training Without You? (Lisbon) - recommended pilot
2. What If Gravity Let Go of You for One Minute a Day? (New York)
3. What If You Aged Only When You Lied? (Paris)
4. What If You Could Borrow Any Skill for 60 Seconds? (Tokyo)
5. What If You Found Your Own Name on a 1912 Passenger List? (North Atlantic)
6. What If Your Grandfather's Lighthouse Kept Something In? (Scotland)
7. What If Every Door Opened One Day Later? (Prague)
8. What If the Desert Remembered Every Footprint? (Morocco)

## Film 1: "What If Your Shadow Trained While Everyone Bullied You?" (`whatif/01-shadow/`)
Owner brief (Dec 2026): boy with zero magic at a magic school, five S-rank bullies, pushed into an abyss, trained by his own
shadow, returns for a spectacular payback. Length up to 19 min is fine; the owner puts story and hooks above runtime.
Script: `script.py` (single source: English, Vietnamese, shot and effect notes), `build.py` writes `script.md` and the Word file.
Rule of the film: magic is inner light, so bright mages have starved shadows; each enemy loses to the logic of their own power.
Status: script approved by the owner (29 Dec 2026); cast drawn (`cast-sheet.jpg`, `school-sheet.jpg`, `zero-sheet.jpg`, code in
`ba-nhung-vlog/vo/src/Cast.tsx`: `SHADOW`, `ROOK`, `BRAM`, `ISOLDE`, `WREN`, `CASSIAN`, `PROF`, `STUDENT.*`, `zero(k, coat, lens)`).
Owner's wish: after seven years Zero's body is muscular and hard as steel. Next: voice and build chapter by chapter. Hero is Tun, nickname Zero: an insult that ends as a legend. Names not checked for conflicts.

### Overlap check for film 1 (29 Dec 2026, web search only; YouTube is poorly indexed, so not exhaustive)
- Very close outer frame, both about two weeks old: Bonko "What If You Only Trained Your BODY in a Magic School?" (o7p107MD95M,
  only zero-magic student, touches a "Lumen Stone", nothing happens) and Niko, same title (oSgkWVO6w-c).
- Shadow theme: only Shorts found ("What If Your Shadow Came to Life?", "...Had a Secret Life?") and one playlist blurb
  ("Grandma, grandpa, your shadow... who has been secretly training you?"); no full film found.
- Not found: our combination (shadow raised by the hero's lack of light, each S-rank beaten by the logic of their own power,
  the bullies' shadows testifying).
- Keep: shadow first in title, thumbnail and cold open. Avoid: zero-magic or body training as the selling point.

### Owner's changes (29 Dec 2026, later)
- The measuring crystal is now the Grand Gauge, a ten-storey brass machine built by the Mage Association. Hidden second needle:
  it measures the shadow, passes SS on Zero's return and wrecks the machine ("It had just been measuring the wrong one of you").
- Whenever Zero appears, everybody else's shadow trembles and hides while the people notice nothing; they stop shaking when his
  shadow holds out a hand before the combined attack.
- Every line has an expression note in `expr.py` (same order as `script.py`). New moods in `vo.tsx`: so, buon, khoc, kinh, gao, haha,
  nghi, diu, ngan, lecuoi, mong, docuoi. Sheets: `mood-sheet.jpg`, `gauge-scene.jpg` (code in `Cast.tsx`: `Gauge`, `MoodSheet`).

## Giọng đọc phim 1 (đã thu 29/12/2026)
- Bộ giọng chủ kênh duyệt: xem `PICK`/`AUDITION` trong `01-shadow/voices.py` (ElevenLabs eleven_v4, 1 take). 179/179 câu; 17,1 phút lời, ghép sát 18:46.
- `cut_voices.py` cắt đoạn thu thành từng câu (`build/audio/NNN.wav`, git-ignored) và ghi `timing.json` (mốc từng chữ, dùng cho khẩu hình + phụ đề). `listen.py` ghép bản nghe cả phim.
- File âm thanh gốc nằm trong flow "The Shadow - film voices" trên ElevenLabs; container mới thì tải lại từ đó, không thu lại.

## Yêu cầu dựng hình của chủ kênh (29/12/2026)
- Chuyển động mềm, có lấy đà, có trọng lượng; không được giống rô bốt/con rối.
- Chiêu của từng nhân vật hoành tráng, có hook: phun lửa, đóng băng, bay lượn, lao xuống đáp đất nứt nền.
- Nhà cửa/môi trường bị phá theo đúng kiểu từng chiêu (lửa cháy sập mái, băng phủ rồi vỡ, trọng lực lún nền nứt tường, chỉ cắt cột, tia nắng xuyên nhà); hư hại giữ nguyên đến hết trận.
- Làm đoạn mẫu cho duyệt trước, rồi mới dựng cả phim.
- Đoạn mẫu "năm chiêu, một con phố" (26 giây): mã ở `ba-nhung-vlog/vo/src/Hop.tsx` (diễn, chiêu, máy quay, co giãn thời gian `WARP`), `src/hop3d.ts` (phố phá được, mỗi viên gạch là hàm của thời gian), `sfx_hop.py` (tiếng động + nhạc). Xuất: `COMP=Shadow-Hop OUT=out/hop.mp4 node render.mjs video`, rồi `python3 sfx_hop.py` và ghép tiếng.

## Trận 1 "ZERO vs ROOK" (Shadow-Lua, 67,6 giây): mẫu phong cách mới, chờ duyệt
- Mã: `ba-nhung-vlog/vo/src/Lua.tsx` (kịch bản, máy quay, chó lửa, phượng hoàng, cửa bóng), `lualinh.ts` (lưỡi lửa), `quang.ts` (nhoè máy quay + bokeh theo chiều sâu, tia sáng), `ongkinh.ts` (vật tiền cảnh, chữ phấn). Tiếng: `sfx_lua.py`. Xuất: `lua.sh` (khoảng 55 phút).
- Yêu cầu của chủ kênh: trận đấu phải cho thấy sức mạnh áp đảo, không đổi đòn ngang nhau; chuyển động mềm, không giống con rối; sau trận Rook thì Zero cởi trần (`zeroBare`).
- Đề xuất kịch bản chờ duyệt: `01-shadow/khoa-hoc-va-nhip-cau.md`.

## Phong cách mới từ 29/12/2026 (chủ kênh yêu cầu, tham khảo cách làm của kênh Mr. Blank, không sao chép nhân vật hay cảnh)
- **Nhân vật 2D vẽ tay** (`vo/src/muc.ts`, `nguoi.ts`): màu loang cọ nước, bóng mềm lạnh, viền mực dày mỏng, nét trong mảnh, má gạch chéo, viền sáng phân phe (Zero cyan, Rook cam, Cái Bóng xanh lá). Rook mặc đầy đủ quần áo có màu như bản gốc (chủ kênh chốt 29/12/2026), không tô đen; chỉ Cái Bóng là dáng đen viền xanh. Tay chân uốn cong C/S; tóc, vạt áo, đuôi băng tay trễ theo sau; chớp mắt; đổi nét mặt chạy dần.
- **Bối cảnh 3D** (`canh.ts`, `quang.ts`): tô phẳng loang màu, viền mực tự động từ chiều sâu, sương ba lớp, đám đông nhân bản. Lửa phẳng ba màu (`lualinh.ts: ngon`).
- **Động tác**: lấy đà, bung 2-3 khung, giữ dáng. Đấm liên hoàn vẽ nhiều tay hình quạt, vệt chém trắng cyan. Khung va chạm trắng, đen, đỏ thẫm.
- **Bối cảnh phải đổi liên tục theo trận.** Kế hoạch trận Rook: phố đang cháy (bầy chó, bóng trồi lên) → mái nhà đêm trăng (bóng tóm chó giữa không trung) → xuyên mái rơi vào đại sảnh lâu đài (phượng hoàng lao dọc hành lang, một đấm) → sàn sập xuống hang dung nham (áo cháy, im lặng, thổi tắt ngọn lửa cuối) → búng tay, Rook bay ngược lên qua từng tầng, ra tận bầu trời.
- Tham khảo YouTube: chỉ xem được ảnh bìa và 3 khung hình qua i.ytimg.com, video bị chặn.

## Trận 1 bản vẽ tay (Shadow-Tran, 72 giây)
- `vo/src/Tran.tsx` (kịch bản, 53 góc máy), `cho.ts` (chó lửa), `phuong.ts` (phượng hoàng), `canh.ts` (mái nhà, đại sảnh có sàn sập + 3 cột vỡ + cờ, hang dung nham có xương rồng), `sfx_tran.py`, `tran.sh`. Ảnh soát quái: `Shadow-BangThu`.
- Bối cảnh: 0 phố cháy, 19,3 mái nhà đêm trăng, 33,4 đại sảnh, 40,45 hang dung nham, 61,95 bay ngược lên đại sảnh. Câu 95 dùng đủ: xuyên ba cột, dừng trong chính lá cờ của mình.
- Lưu ý từ lỗi cũ: bàn tay buông xuôi phải dùng aF [-34,-12]; không giơ một ngón tay sát mặt.

## KIỂU NHÂN VẬT CHỐT MỚI (30/12/2026, theo video tham khảo chủ kênh gửi): mô hình 3D tô phẳng + mặt vẽ tay
- Thay cho nhân vật 2D ghép mảng (`nguoi.ts`), vì chủ kênh thấy đi đứng "như người khuyết tật". Chỉ theo phong cách (đầu cầu trắng, viền tím than, tô phẳng), giữ tóc, kính, áo, sẹo riêng của mình; không chép nhân vật của họ.
- `vo/src/nhan3.ts`: khung xương 3D, ống mềm, viền mực, tóc, kính, bàn tay (`nam buong xoe tro tui`). `mat3.ts` + `mat.ts`: mặt dán lên đầu, 20 nét mặt. `dong.ts`: dáng then chốt bật nhanh rồi giữ, đi (`di`), chạy (`chay`), chân không trượt; `yaw` 0 = nhìn phải, 90 = nhìn máy quay, 180 = nhìn trái (quay người thật, không lật hình).
- Soát: `Shadow-Dong` (khung 540 bảng dáng, 541-542 bảng nét mặt). Đoạn diễn thử: `Dien.tsx` (`Shadow-Dien`), `sfx_dien.py`, `dien.sh`.
- Tránh: ngón tay đơn lẻ dựng lên cạnh mặt; tay xoè hai bên khi đứng (dùng đút túi `TUI` hoặc `DUNG`).
- Tóc Zero (chủ kênh yêu cầu 30/12/2026): xù bồng, nâu hạt dẻ (`TOC.nau` trong `nhan3.ts`; có sẵn mat, than, bac, xanh để đổi).
