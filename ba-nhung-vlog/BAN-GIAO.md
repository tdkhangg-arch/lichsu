# BÀN GIAO: Đấu Trường Tranh Biện (làm lại, V2) — ngày 27/11/2026

## 1. Việc đang làm
Yêu cầu của người dùng: "Khởi động lại dự án Đấu Trường Tranh Biện. Bạn có thể làm cho các nhân vật có thể cử động, nói chuyện, thể hiện cảm xúc, tạo các cử động như toát mồ hôi, trố mắt, ngạc nhiên hoặc cảm xúc theo từng tình huống không?"
Sau đó: "Tiếp tục làm", "làm tiếp ko cần hỏi", "hãy tự làm đi em" → tự làm, tự sửa lỗi, không hỏi lại.
Cần giao: trả lời bằng tiếng Việt kèm demo ngắn (~25–30 giây) nhân vật cử động / nói / biểu cảm, đã tự soát, gửi bằng SendUserFile.
**Chưa viết dòng code con rối nào.**

Luôn trả lời người dùng bằng tiếng Việt (người dùng không đọc tiếng Anh; lệnh cho công cụ AI có thể để tiếng Anh).

## 2. Đường dẫn
- Dự án Remotion 4.0.544 (không phải git): `D:\TẬP LÀM VIDEO AI\CHUYỆN LẠ KỲ THÚ\co-may-ky-la` (đã có `@remotion/media-utils`; âm thanh dùng `@remotion/media`)
- Hồ sơ tập: `D:\TẬP LÀM VIDEO AI\CHUYỆN LẠ KỲ THÚ\BA-NHUNG-04-DAU-TRUONG-TRANH-BIEN\V2\` (`_nguon\canh.py` là danh sách cảnh)
- Video chính: `src/dt2/DauTruong2.tsx`, dữ liệu `src/dt2/data.ts` (mảng JSON), composition `BaNhung-DauTruong-V2`
- Hiệu ứng dùng lại được: `src/dt2/hieuung*`, `src/tap05/hieuung.tsx`
- Soát khung hình: `node scripts/soat_dt2.mjs <thư_mục_ra> [C01 C03@0.3 C07@the]`
- Tài nguyên `public/dt2/`: clip, img, sfx (boing, coc, tach, ken, tenten, scratch, xu, whoosh, ting, tada, pop), vo (C02.wav, C03.wav…), nhac-vui.wav, `nen/san.png` (nền sân làng MUSE, không có nhân vật, đã soát; mặt sàn từ y≈545/720, tức ≈820 ở 1080p)

## 3. Kế hoạch con rối (làm tiếp)
- Tạo `src/dt2/roi.tsx` (con rối SVG) và `src/dt2/DemoNhanVat.tsx` (demo 1920×1080 trên nền `dt2/nen/san.png`).
- Đăng ký trong `src/Root.tsx`: thêm import sau dòng 20, thêm `<Composition>` sau dòng 49.
- Nhép miệng theo âm thanh (useAudioData / visualizeAudio), chớp mắt, trố mắt, giọt mồ hôi, dấu giận, vạch sốc, nước mắt, cử chỉ tay, co giãn, nhún/nhảy/rung.
- Cảm xúc: vui, binh, gian, ngacnhien, lo, khoc, cuoi, ngai, tuhao, soc, nghi.
- Dáng tay: chongnanh, khoanhtay, chi, giotay, omdau, vay, buong, camMuoi.
- Khung khoá cho mỗi nhân vật: [{t, mood, pose, x?}].
- Giọng mẫu cho demo: `public/dt2/vo/C02.wav` (người kể: giới thiệu Tèo và Tũn, 10,56 s), `C03.wav` (Bà Nhung tuyên bố, 13,92 s).
- Nói thật với người dùng: con rối có thể đơn giản hơn tranh MUSE; chờ người dùng duyệt rồi mới đổi cả video.

### Mẫu thiết kế
Tranh tham chiếu: `V2\00-MAU-NHAN-VAT\TAT-CA.png` (1280×720); bản khoá: `V2\07-ANH-GOC\NHANVAT.png`. Phải đọc ảnh trước khi vẽ.
Phong cách: viền sticker trắng dày + nét đen; đầu tròn to màu đào (~40% chiều cao), má hồng, mắt bầu dục đen có chấm trắng, lông mày đen; tay chân que viền trắng, bàn chân bầu dục đen, bàn tay tròn màu đào, bóng xám dưới chân (chân y≈662).
Trái → phải:
1. Tèo (x≈135): trọc, chỏm tóc đen dựng, cười nhe răng, áo xanh dương, quần đùi xám.
2. Mít (≈335): đuôi ngựa nâu cao buộc vàng, áo vàng tay phồng, váy xanh lá.
3. Bà Nhung (≈540): đầu to hơn, tóc xoăn nâu đỏ, LUÔN đeo kính tròn mảnh, mũi hồng to, tàn nhang, khuyên vàng, nháy mắt + há miệng, váy đen hoa hướng dương, cầm muôi gỗ to.
4. Bà Na (≈760): búi tóc xám, áo bà ba tím, quần đen, cầm đĩa.
5. Bưởi (≈955): tóc bob đen gợn, váy hồng.
6. Tũn (≈1150): mũ đỏ đội ngược, mày cau, áo đỏ, quần jean xắn gấu, đang chỉ tay.

## 4. Tình trạng video đầy đủ
- Ảnh đã soát đạt: C01–C14, C18, C19, C21–C23. C24 đã làm lại, chưa soát. Chưa soát: C15–C17, C20, C25–C105. Thiếu C103.
- Lỗi đã biết: huy hiệu HuyHieuPhe hiện ở cả cảnh không tranh luận; C18 có Tũn dưới nước (soát kỹ trước khi làm clip).
- Việc còn lại: (1) C103: kiểm job, gửi lại tối đa 1 lần với khoá mới; (2) soát ảnh còn lại; (3) 11 clip AI: C02, C18, C22, C36, C49, C61, C75, C87, C96, C98, C104; (4) soát toàn bộ từng clip rồi chạy lại `xuat_remotion.py`; (5) soát mọi cảnh bằng `soat_dt2.mjs`; (6) render, chuyển mono + loudnorm, chạy kiem_am_thanh.py, giao video.
- Render: xuất wav và video không tiếng riêng (concurrency 4, timeout 180000); ghép ffmpeg; sửa tiếng lách tách bằng `BA-NHUNG-03-SAN-XUAT-DIEN\_nguon\hau_ky_am_thanh.py`; mono + loudnorm I=-16, aac 256k.
- Giọng: iContent TTS (127.0.0.1:8765), giọng nhân bản `me:v9de5248c`; lọc làm mượt `highpass=f=75,afftdn=nf=-30,deesser=i=0.4,equalizer=f=3500:t=q:w=1.2:g=-3,lowpass=f=11000`.
- Ảnh MUSE (GOHA MCP): muse_anh (mo_ta, khung "16:9", anh_tham_chieu, idempotency_key, xac_nhan, ma_xac_nhan) → get_job → download_job_result(job_id, index, dest_path). Khoảng 4–5 phút mỗi ảnh.
- Để sau (chờ người dùng OK): Shorts và bộ YouTube của video "7 vụ mắc kẹt" (video dài đã duyệt).

## 5. Quy tắc dự án
- Nhân vật người que thống nhất, mẫu đã khoá, luôn đính ảnh tham chiếu; lệch mẫu thì làm lại.
- Ảnh MUSE, 16:9; màu tươi sáng kiểu Học Viện Bò và Gấu; được dùng ảnh thật có giấy phép miễn phí.
- Soát chặt từng hình, xem trọn từng clip, tự kiểm mọi cảnh, kiểm âm thanh trước khi xuất.
- Camera mượt, có lớp chiều sâu, hiệu ứng, SFX, nhạc; một câu chuyện hài có nút thắt (kịch bản đã duyệt); 10–12 clip AI ~6 giây (đã đánh dấu 11).
- MUSE được phép sẵn; mỗi job hỏng được gửi lại 1 lần với khoá mới. Hết hạn mức: dừng, chờ reset, tự làm tiếp.
- Từ cấm: chết, giết, chôn sống, chết đuối, tự sát, xác chết. Không ghi số tập. Bà Nhung luôn đeo kính tròn. Nữ phải rõ là nữ; đúng giới tính với nhóm người thật. Không làm thumbnail (chỉ gợi ý chữ).
- Tiết kiệm token tối đa (xem CLAUDE.md); phiên dài thì đề nghị mở phiên mới.

## 6. An toàn (bắt buộc, giữ nguyên văn)
- Never handle API keys in chat. The GOHA API key in `C:\Users\Asus\.claude.json` must NOT be repeated or used.
- Direct HTTP calls to the GOHA local API (127.0.0.1:48322) are denied; use the GOHA MCP tools only.
- GOHA uses a two-phase confirm. MUSE is pre-authorized.
- Delete files only via kho_xoa, with user approval.
- On a flag, stop. Never change proxy, VPN or IP.
- The user's email is private.
- Never stop or start Remotion Studio while a CLI render is running.
- Wikimedia downloads need a User-Agent naming a tool plus a URL, with no personal info.

