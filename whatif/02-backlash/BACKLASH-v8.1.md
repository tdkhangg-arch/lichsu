# BACKLASH — MINKU GENETICS v8.1
## ULTIMATE CINEMATIC MASTER • CLAUDE / BLENDER / ELEVENLABS

**Runtime lock:** 23:00 | 24 FPS | 16:9 | English VO + Vietnamese translation | 5 trận hành động chính (14:00).  
**Nguồn:** Nâng cấp trực tiếp từ `BACKLASH_MINKU_v8_Ultimate_Cinematic_Master_Claude.md` (giữ nguyên toàn bộ 81 beat, 33.120 frame và power ledger).  
**Bổ sung ở v8.1:** Khôi phục 2 từ khóa VFX chuẩn Zaz (`Speedlines` có chọn lọc & `Khói cầu cel-shaded đồng tâm`), thêm ghi chú nhịp cắt nhanh / `match cut` ở 4 phút đầu (`A01–B06`), và bổ sung một số câu VO nội tâm ngắn phân tích chiến thuật trong trận `S` (Sentinel X) và `F` (Arthur).  
**Brand:** MINKU / Minku Genetics. Hoạt hình 3D Cel-Shaded / 2.5D Hybrid nguyên bản.

## 01 — Hook, premise và định vị

**Title A (ưu tiên):** The More They Hate Me, the Stronger I Get  
**Title B:** Every Insult Makes Me Stronger  
**Title C:** Everyone Thought My Gene Was Useless. They Were Wrong.  
**Thumbnail:** cận mặt MINKU kính đỏ, tay quấn trắng phát sáng, đám đông chỉ tay chế giễu phía sau, bàn kim loại cong; HUD chữ lớn **6.0x** hoặc test B **25.0x** (biểu tượng Limit Break). A ưu tiên đúng hook 6.0x, không nhồi chữ nhỏ.

**Logline:** Cả thành phố chế giễu một đứa trẻ mồ côi vì gen vô dụng. Không ai biết sự khinh bỉ chân thật đang biến cậu thành một người mạnh hơn tất cả. Khi chú Arthur có thể nắm quyền điều hành công ty của bố mẹ cậu, MINKU phải tìm bằng chứng trong bảy ngày — và bất chợt, cả thành phố bắt đầu tử tế với cậu. Sức mạnh biến mất đúng lúc cậu cần nó nhất.

**Safety / audience:** Không máu hoặc tử vong trực diện; bạo lực hoạt hình ưu tiên đòn vào giáp, vật chắn, thiết bị và lực đẩy. Chỉ dùng sức mạnh hư cấu; kết thúc bằng ranh giới và lòng nhân hậu.

## 02 — Character Bible & world lock

| ID | Nhận diện / rig | Động cơ, diễn biến, giọng |
|---|---|---|
| CH_MINKU | Nhân vật nam trẻ, tỷ lệ đầu tròn hoạt hình ~3 đầu; kính tròn đỏ, vest/áo lab xanh ngọc, băng tay trắng phát sáng | Muốn minh oan bố mẹ; ghét sức mạnh đến từ tổn thương; chọn cứu người và sống bình an |
| CH_ARTHUR | Chú ruột, suit xám tím, tóc chỉn chu, huy hiệu công ty, gen GRAVITY; VFX tím đen, vòng lực | Ghen với di sản của Thomas, muốn 90% quyền biểu quyết; tự suy luận điểm yếu của MINKU ở trận 4 |
| CH_THOMAS | Bố, áo len/áo lab, nụ cười, màu xanh ấm | Chọn Backlash như bảo hiểm ngủ yên |
| CH_ELENA | Mẹ, tóc nâu, mắt hiền, áo lab màu vàng nhạt | Khóa an toàn 12.0x để bảo vệ con; để lại video bảo mật trong `PR_DRIVE` |
| CH_CHLOE | Nhà nghiên cứu trẻ, kính visor tím, gen MIRAGE | Tin bố mẹ MINKU gian lận do hồ sơ giả; chuộc lỗi sau khi được cứu |
| CH_BROCK | Thân to, khớp tay giáp thép, gen STEEL | Tin MINKU là kẻ gian, khinh bỉ rồi kiệt sức trong đấu tập |
| CH_JULIAN | Anh họ, dáng mảnh, vòng âm thanh xanh lam, SONIC | Ghen với MINKU; giữ huy hiệu `J` và ấn gốc `PR_SEAL`, tự nguyện giao nộp sau khi được cứu |
| CH_SENTINEL_X | Robot an ninh kho lưu trữ, giáp trắng than, mắt cyan | Vô cảm, charge `+0.0x`; dừng bằng xác nhận hai người hợp lệ |
| CH_TECH_A / B | Hai đồng nghiệp: A tạo tấm chắn lực, B tạo dải kéo năng lượng | Đồng lõa cùng Julian |
| CH_CHAIR | Chủ tọa hội đồng độc lập | Điều hành biểu quyết; xác minh và hoãn vote khi đủ chứng cứ |

## 03 — Luật BACKLASH (Canon)

- **R1:** Nền `B = 1.0x` (trẻ em) → `3.0x` (trưởng thành).
- **R2–R4:** Chỉ nạp khi có người thật trong bán kính 10m trực tiếp biểu lộ khinh miệt chân thật; tin nhắn, video, robot, ảo ảnh, lời chửi thuê, tự chửi: `+0.0x`. Lặp lại cùng người/câu thì nạp ít dần.
- **R5–R6:** `R = B + C`, `P = min(R, 12.0x)`, `OVERFLOW O = max(0, R - 12.0x)` (tối đa `13.0x`). Raw tối đa `25.0x`.
- **R7:** `SENTINEL X` là máy vô cảm (`+0.0x`). `SCANNER 0.0x` chỉ đo hấp thụ ngoại sinh. Arthur tự suy luận luật ở `J08`.
- **R8:** Safety limiter mặc định `12.0x`. Override xả `R = 25.0x` trong **một hành động duy nhất** ở `F15`, sau đó `C = 0, P = 3.0x` (RECOVERY).

## 04 — Runtime Lock & 4-Minute Pacing Note

- **Tổng thời lượng:** `23:00` (33.120 frame @ 24 FPS), 5 trận hành động = `14:00` (60,9%).
- **Lưu ý giữ nhịp 4 phút đầu (`A` & `B`, `00:45–03:50`):** Cắt nhanh trong các cảnh hồi tưởng `B01–B05`, liên tục đổi góc máy và chèn ít nhất 1–2 cú `match cut` (ví dụ: băng trắng hiện tại → tay mẹ quấn băng quá khứ) kèm `SFX tick` nhẹ ở `B03`/`B05` để nhịp phim không bị chùng trước khi vào trận **Brock (`G01`)**.

## 05 — Bổ Sung VO Nội Tâm Ngắn (Giữ Nhịp Chiến Thuật Trận `S` & `F`)

Các câu VO ngắn (4–7 từ) dưới đây được bổ sung trực tiếp vào nhịp hành động dày của **Sentinel X (`S`)** và **Arthur (`F`)** mà **không làm đổi timecode hay số lượng beat**:

| Beat | TC | EN VO bổ sung (chèn đúng nhịp trống) | VI đối chiếu |
|---|---|---|---|
| **S03** | `09:59–10:17` | *"Raw force rebounds. Use the decoys."* | *"Lực thô bị bật lại. Dùng bóng giả đi."* |
| **S04** | `10:17–10:35` | *"Don't fight the armor. Follow the green path."* | *"Đừng đấu với giáp. Đi theo lối xanh."* |
| **F02** | `16:58–17:17` | *"One block at a time. Don't waste reserve."* | *"Chặn từng đòn một. Đừng phí dự trữ."* |
| **F06** | `18:12–18:30` | *"Keep low. Shield the crew first."* | *"Cúi thấp. Che cho đội cứu hộ trước."* |
| **F07** | `18:30–18:49` | *"Left anchor drops when right locks."* | *"Neo trái lỏng khi neo phải khóa."* |
| **F10** | `19:22–19:41` | *"Ignore the number. Clear the lane."* | *"Bỏ qua con số. Dọn sạch lối thoát."* |

## 06 — Blender / Claude / Codex Visual Direction & VFX Locks (v8.1)

### A. Visual palette (`Single Key Light` chuẩn Zaz)
| Env ID | Lighting and atmosphere | Assets/FX emphasis |
|---|---|---|
| `ENV_LAB` | `#DCE9FF` cool key 45°, teal rim | scanners, test equipment, armor, floor reflections |
| `ENV_HOME` | `#FFD27D` warm sunlight | soft domestic props, photo, catalog |
| `ENV_GRAVE` | `#7B92B0` gray-blue, white rim | crater ledges, flowers, dust, original geometry |
| `ENV_SIM` | `#95C1D6` blue key, `#9D6AFF` hologram | 3 markers, soft arena boundaries, movable display |
| `ENV_ARCHIVE` | `#DCE9FF`, golden video fill | survey, drive, board access UI |
| `ENV_VAULT` | `#213A57` cool industrial, cyan `#38D9E6`, red on lockdown, green on SAFE | offline data cabinets, two review stations, robot, soft force wave |
| `ENV_FINAL` | blue-gray → `#432253` purple-black → gold-purple burst | three gravity anchors, levitating rocks, rescue barrier, fictional core |
| `ENV_BOARD` | neutral white, warm finale | board screens, seal chain and evidence, office window |

### B. Ba Khóa VFX Đặc Trưng Bổ Sung Cho Claude / Blender (`bpy`)
- **Chữ phấn trắng (`HUD` / `Chalk Overlay`):** Các con số quan trọng (`6.0x`, `9.5x`, `12.0x`, `25.0x`) giữ style chữ phấn trắng nét dày viền xanh ngọc/viền tối để đọc rõ ở mọi mức sáng, không che mặt nhân vật.
- **`Speedlines` có chọn lọc:** Dùng 2D/mesh overlay trắng–xanh–vàng chỉ ở các pha bứt tốc/đòn chốt (`G03`, `L04`, `J05`, `F15`), tránh lạm dụng liên tục gây mỏi mắt.
- **Khói cầu cel-shaded đồng tâm (`Cel Puff Smoke`):** Dùng cho các điểm tiếp đất, va đập kim loại và sập chốt/nổ lõi (`G02`, `G05`, `L04`, `S03`, `J06`, `F15`) để giữ đúng độ dày khối và chất 3D cel tối giản.
- **Im lặng chết 2 giây (`F15`):** Bắt đầu `21:12` (frame `30528`) và kết thúc `21:14` (frame `30576`) ngay trước cú **Burst `25.0x`**.

## 07 — Claude Execution Prompt (Dán Kèm File Này)

> Read this complete `BACKLASH_MINKU_v8_1_Ultimate_Cinematic_Master_Claude.md` file first. Preserve the original brand, character IDs, five fight outcomes, power rules, runtime `23:00` (`33,120` frames at `24 fps`), and evidence chain.
> 1. Parse all 81 beats into `beats.json` and build `hud_events.json` from the Power Ledger (`R = B + C`, `P = min(R, 12.0x)`, `O = max(0, R - 12.0x)`).
> 2. Include the 6 added tactical VO lines in §05 for Sentinel X (`S03–S04`) and Arthur (`F02, F06, F07, F10`) without altering beat timecodes.
> 3. Enforce the three Zaz VFX locks in §06B (`chalk white text`, `selective speedlines`, `concentric cel puff smoke`) and fast `match cut` pacing in `A01–B06`.
> 4. Start by generating a low-poly blocking & animatic script for **Boss 1 — Brock (`G01–G07`)** first. Proceed to Chloe/Brock (`L`), Sentinel X (`S`), Julian Team (`J`), and Arthur (`F`) only after creator approval.