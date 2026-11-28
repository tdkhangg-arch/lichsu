# Bà Nhung Vlog: những gì đã học từ phiên "BÀ NHUN VLOG" (17–27/11/2026)

Dự án thứ hai của chủ kênh, tách riêng với StickDad History. Video **tiếng Việt**, kênh
"Chuyện Lạ Kỳ Thú" với người dẫn chuyện Bà Nhung. Luôn trả lời bằng **tiếng Việt** (chủ kênh
không đọc tiếng Anh; lệnh cho công cụ AI có thể viết tiếng Anh).

Bàn giao chi tiết của dự án đang làm: `BAN-GIAO.md` (cùng thư mục, chép nguyên từ file
`D:\TẬP LÀM VIDEO AI\CHUYỆN LẠ KỲ THÚ\BA-NHUNG-04-DAU-TRUONG-TRANH-BIEN\V2\BAN-GIAO.md`).

## Nơi làm việc
- Mọi file nằm trên máy Windows của chủ kênh, thư mục gốc `D:\TẬP LÀM VIDEO AI\CHUYỆN LẠ KỲ THÚ\`:
  - `co-may-ky-la\`: dự án Remotion 4.0.544 (không phải git), nơi dựng video.
  - `BA-NHUNG-03-SAN-XUAT-DIEN\`: tập trước; có `_nguon\hau_ky_am_thanh.py` (sửa tiếng lách tách).
  - `BA-NHUNG-04-DAU-TRUONG-TRANH-BIEN\V2\`: Đấu Trường Tranh Biện (làm lại), đang làm.
  - `BA-NHUNG-05-7-VU-MAC-KET\`: "7 vụ mắc kẹt kinh hoàng nhất", video dài đã xong và duyệt
    (`09-VIDEO\7-VU-MAC-KET-KINH-HOANG-NHAT.mp4`, 29:00).
- Công cụ chỉ có trên máy đó: GOHA (MCP `goha`, ảnh/clip MUSE), iContent Studio
  (TTS 127.0.0.1:8765, giọng nhân bản Bà Nhung `me:v9de5248c`), Remotion Studio.
- Bộ nhớ của phiên cũ: `C:\Users\Asus\.claude\projects\D--T-P-L-M-VIDEO-AI-CHUY-N-L--K--TH-\memory\MEMORY.md`.
- Muốn làm từ phiên đám mây phải chia sẻ thư mục qua Remote Control; GOHA và iContent vẫn chỉ
  chạy trên máy đó, nên phần tạo ảnh/giọng cần một phiên chạy trên máy chủ kênh.

## Quy tắc chung của kênh
- Từ cấm: chết, giết, chôn sống, chết đuối, tự sát, xác chết. Không ghi số tập trên video.
- Bà Nhung luôn đeo kính tròn. Nhân vật nữ phải rõ là nữ; nhóm người thật đúng giới tính.
- Không làm thumbnail (chỉ gợi ý chữ). Video sau: khoảng 20 clip AI dài ~6 giây.
- Từ tập 04 (chủ kênh dặn): **giải thích cho người xem hiểu rõ là trên hết**, không giới hạn
  thời lượng (~12 phút trở lên, dài hơn khi cần). Mỗi ý chính đủ 4 bước: nói bằng lời đơn giản,
  so sánh với đời thường, hình minh hoạ chuyển động, Bà Nhung tóm lại một câu. Dựng bằng
  Remotion kết hợp Goha AVS để mỗi tập tốt hơn tập trước.
- Giọng không được rè/xì; hiệu ứng không giật; nhân vật người que thống nhất, mẫu đã khoá.
- Tự làm, tự sửa lỗi, không hỏi lại ("làm tiếp ko cần hỏi"). Hết hạn mức: dừng, chờ reset, tự làm tiếp.
- Tiết kiệm token: grep trước khi đọc, lọc output, gọi song song, trả lời ngắn; phiên dài thì
  đề nghị mở phiên mới (phiên cũ hỏng vì đầy ngữ cảnh).

## Yêu cầu nhân vật cử động (chủ kênh dặn ghi nhớ, 27/11/2026)
Câu gốc: "Bạn có thể làm cho các nhân vật có thể cử động, nói chuyện, thể hiện cảm xúc, tạo các
cử động như toát mồ hôi, trố mắt, ngạc nhiên hoặc cảm xúc theo từng tình huống không?"
Áp dụng cho mọi video từ nay:
- Nhân vật không đứng im: thở/nhún nhẹ, chớp mắt, cử chỉ tay theo lời thoại, đi lại, nhảy, rung.
- Nói chuyện: miệng nhép theo giọng (đọc biên độ âm thanh, ví dụ `visualizeAudio` của Remotion);
  ai đang nói thì người đó cử động rõ hơn.
- Cảm xúc theo từng tình huống, đổi mượt giữa các trạng thái: vui, bình thường, giận, ngạc nhiên,
  lo, khóc, cười lớn, ngại, tự hào, sốc, suy nghĩ.
- Hiệu ứng kèm cảm xúc: giọt mồ hôi (lo/ngại), trố mắt + vạch sốc (ngạc nhiên/sốc), dấu giận
  và mặt đỏ (giận), nước mắt (khóc), dấu hỏi (suy nghĩ), lấp lánh (tự hào); co giãn (squash &
  stretch) khi giật mình hay nhảy.
- Dáng tay: chống nạnh, khoanh tay, chỉ tay, giơ tay, ôm đầu, vẫy, buông tay, cầm muôi (Bà Nhung).
- Mỗi cảnh ghi khung khoá cho từng nhân vật: [{t, mood, pose, x?}].
- Giữ đúng mẫu nhân vật đã khoá; làm demo, tự soát, chờ chủ kênh duyệt rồi mới áp cho cả video.
- Bộ con rối đã dựng (27/11/2026): `ba-nhung-vlog/roi/` (Remotion). `src/roi.tsx` là con rối 6 nhân vật,
  `src/DemoNhanVat.tsx` là demo 29 s, `sfx.py` tổng hợp hiệu ứng âm thanh và nhạc nền. Chạy:
  `node render.mjs still 120 330` (soát khung) / `node render.mjs video`, rồi `python3 sfx.py` và ghép bằng ffmpeg.
  Giọng thật: dùng `useMiengTuGiong(src)` để miệng nhép theo file giọng nhân bản. Đang chờ chủ kênh duyệt.

## Quy trình kỹ thuật
- Ảnh MUSE: `muse_anh` (mo_ta, khung "16:9", anh_tham_chieu, idempotency_key, xác nhận 2 bước)
  → `get_job` → `download_job_result`; ~4–5 phút/ảnh; job hỏng được gửi lại 1 lần với khoá mới.
- Giọng: iContent TTS, rồi lọc `highpass=f=75,afftdn=nf=-30,deesser=i=0.4,equalizer=f=3500:t=q:w=1.2:g=-3,lowpass=f=11000`.
- Render Remotion: xuất wav và video không tiếng riêng (concurrency 4, timeout 180000), ghép bằng
  ffmpeg, chạy `hau_ky_am_thanh.py`, mono + loudnorm I=-16, AAC 256k, rồi `kiem_am_thanh.py`.
- iContent còn dùng được để: soát video trước khi đăng (màn đen, mất tiếng, LUFS, lệch tiếng),
  gợi ý và cắt Shorts từ video dài, tạo giọng có phụ đề SRT, nghiên cứu xu hướng.

## An toàn (giữ nguyên)
- Không đụng tới khoá API trong chat; không dùng khoá GOHA lưu trong cấu hình máy.
- Không gọi thẳng API GOHA (127.0.0.1:48322), chỉ dùng công cụ MCP GOHA.
- Chỉ xoá file qua `kho_xoa` và khi chủ kênh đồng ý. Có cảnh báo thì dừng; không đổi proxy/VPN/IP.
- Không dừng/bật Remotion Studio khi đang render bằng CLI.
- Tải ảnh Wikimedia: User-Agent ghi tên công cụ + URL, không có thông tin cá nhân.

## Việc còn lại (theo thứ tự)
1. Đấu Trường Tranh Biện: làm con rối SVG cử động/nói/biểu cảm (`src/dt2/roi.tsx`,
   `src/dt2/DemoNhanVat.tsx`), demo ~25–30 s, tự soát, gửi duyệt. Chưa viết dòng code nào.
2. C103: kiểm job, gửi lại tối đa 1 lần. 3. Soát ảnh C15–C17, C20, C24–C105.
4. 11 clip AI: C02, C18, C22, C36, C49, C61, C75, C87, C96, C98, C104 → soát → `xuat_remotion.py`.
5. Soát mọi cảnh bằng `soat_dt2.mjs`, render, kiểm âm thanh, giao video.
6. Sau khi chủ kênh OK: 4 Shorts (~60 s) và bộ YouTube cho "7 vụ mắc kẹt".

## Kịch bản đang làm (bản mới nhất lưu trong `kich-ban/`)
- **Đại hội ăn vặt cổng trường – Đợt 1:** chỉ ở cổng trường và cổng ký túc xá (đã bỏ khu công nghiệp và công viên Bắc Ninh),
  22 cảnh, 21 clip AI, ~19:20. Bà Na (không phải "chị Na"), chị Mít bán tăm cay/chân gà, Bưởi thêm ngô khoai luộc,
  thực đơn đầy đủ theo xe từng người, có mục hậu kỳ CapCut/Premiere.
- **Cuộc chiến chở hàng bằng xe máy – Đợt 1:** hài kiểu bình luận viên, Bà Na, có xuất phát/về đích từng chặng, luật
  "đúng giờ và an toàn, không đua tốc độ", mục xe máy chuyển động thật (bánh quay, giảm xóc), ~17:35, 20 clip AI.
- **15 cú đau thốn tận óc:** `THỐN.docx` là brief; Đợt 1 = kịch bản "Giải Vô Địch Thốn Tận Óc", cả xóm thi đấu, mỗi
  người 1–2 tình huống (Bà Nhung 1, 8 · Tèo 2, 11 · Tũn 3, 14 · bà Na 4, 13 · ông nhà 5, 12 · Bưởi 6, 9 · Mít 10, 15 ·
  chú bảo vệ 7). Cần khoá mẫu ông nhà và chú bảo vệ. Chờ duyệt rồi làm Đợt 2 (phân cảnh 15 cột, 20 cảnh/đợt).
- Bộ hiệu ứng chung cho mọi kịch bản: góc máy (low-angle, qua vai, dutch 15°, cận cảnh), camera (whip pan, crash zoom,
  rung 3–5 frame, parallax 2.5D), VFX (speed lines, impact frame chỉ ở cú chốt hài, glow), SFX không để khoảng lặng
  (tự tạo hoặc ElevenLabs Sound Effects), prompt luôn có "same face as NHANVAT.png, bright cheerful colors".
