# BACKLASH (MINKU, phim 2): ghi chú

Nguồn: `BACKLASH-v8.1-FULL.md` (chủ kênh gửi 02/01/2027, đủ 81 beat). `tach_beat.py` đọc ra `beats.json` (giờ, khung, người nói, lời, hình) và `hud_events.json` (bảng sức mạnh).

**Đã kiểm:** 81 beat liền nhau, hết ở 23:00; bảng sức mạnh khớp mọi mốc 4,2 tới 25,0 rồi về 3,0; không câu nào dài quá cảnh. F15: lời phải xong trước 21:12 (khoảng 15 giây lời cho 14 giây), đọc nhanh hơn chút hoặc bớt một câu.

**Dựng bằng bộ máy phim 1** (`ba-nhung-vlog/vo/`), không dùng Blender. Xuất 60 hình/giây như phim 1, mốc giờ theo kịch bản.
- Nhân vật: `src/bl_nguoi.ts` (thêm vào `GDZ`: `mk`, `mk12`; vào `HS`: arthur, thomas, elena, chloe, brock, julian, techA, techB, chair, nv1..nv4). Kiểu mới trong `dan.ts`: áo `lab`, `visor`, `vongCo`, `giapTay`, `huy`. Chữ phấn: `phan()`, vẽ trên lớp `h` (không vẽ trên `e`, sẽ loá).
- Bối cảnh: `phonglab` trong `noithat.ts` (sàn đấu r = 620 ở gốc toạ độ).
- Bảng xem: comp `BL-Bang`. Ảnh nét: `TL=1 LUC="..." node soat.mjs BL-Bang`.

- **Luật tạo hình (chủ kênh, 02/01/2027):** chỉ giữ khuôn mặt nhân vật chính, đổi trang phục (hoodie kem, gile lab xanh ngọc, quần than chì, giày trắng đế đỏ, băng tay trắng). Mọi nhân vật khác phải có tạo hình khác hẳn phim The Shadow: trường `bl` trong `Dan` (màu da, dáng đầu, hàm, mũi 3D, tai, mắt có tròng màu, kiểu tóc riêng), áo mới `mkh haihang luc lien lab`. Không dùng lại đầu tròn trắng, tóc, áo của phim 1. Mọi nhân vật khác mang **nét mặt kiểu người Đức** (chủ kênh, 02/01/2027): da sáng, mặt dài, gò má và hàm rõ, sống mũi cao thẳng, mắt xanh lam, xám, lục; tóc vàng, nâu, hung, bạc. Ảnh: `nhan-vat.jpg`, `can-mat.jpg`.

**Chưa có:** robot Sentinel X, nhà cũ và bếp, hố sụt, kho lưu trữ, phòng hội đồng, giọng đọc (MINKU tự kể, ngôi "tôi"), nhạc.

**Tiếp theo:** chủ kênh duyệt nhân vật, rồi dựng trận Brock (G01-G07, 2 phút) gửi duyệt, sau đó mới tới L, S, J, F.
