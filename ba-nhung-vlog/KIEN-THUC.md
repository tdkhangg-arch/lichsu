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
