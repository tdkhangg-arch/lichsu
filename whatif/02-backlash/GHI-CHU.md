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

## Quần chúng (02/01/2027)
`HS` có `qc0`..`qc31` (32 người sinh theo số, mỗi người một mặt, tóc, tuổi, quần áo) và người có nghề: `nhabao quayphim canhsat cuuho cuuho2 tiembanh cogiao betrai begai`. Comp xem: `BL-QC`.

## Bối cảnh phải đổi liên tục (chủ kênh, 02/01/2027)
Không để một nền quá lâu: mỗi khối truyện có ít nhất hai góc hoặc hai nơi khác nhau, mỗi nơi một màu sáng, luôn có vật chuyển động (người đi lại, tàu, cờ, hơi nước, đèn), hư hại giữ nguyên từ cảnh trước sang cảnh sau.

| Khối | Nơi | Trạng thái |
|---|---|---|
| H, G | Phòng thí nghiệm `phonglab` (bàn ghế đổ, sàn nứt dần theo trận) | xong |
| A | Quảng trường `quangtruong` có phóng viên, rồi sảnh công ty | quảng trường xong |
| B | Bếp nhà `bepnha`, trường học, đường phố, đêm nhà sụt, lễ tang, nhà cũ ban ngày | bếp xong |
| K | Hành lang, căng tin, quảng trường; màu sáng dần giả tạo qua từng ngày | |
| L | Đấu trường mô phỏng `daumo` (nền ảo đổi cảnh liên tục: thành phố, rừng, sa mạc) | xong nền, phân cảnh chờ duyệt: `CHLOE-PHAN-CANH.md` |
| C1, C2 | Phòng hồ sơ, sân thượng lúc chiều, phòng riêng của MINKU | |
| S | Kho lưu trữ `kholuu` (cyan, báo động đỏ, xanh an toàn) | xong |
| D, J | Hố sụt ở nhà cũ, chiều muộn sang tối | |
| F | Hố sụt dưới giếng trọng lực: tím đen, đá bay, rồi bình minh vàng | |
| E | Phòng hội đồng, văn phòng nắng, quảng trường | |

## Máy quay và hiệu ứng đánh nhau (chủ kênh, 02/01/2027)
- **Bớt cận cảnh, máy lùi xa:** đa số cảnh thấy trọn người và cả phòng; cận mặt chỉ dùng khi thật cần (khoảng 1 trong 8 cảnh), không dùng đặc tả sát. `LUI` và `xaMay` trong `BrockA.tsx` là hệ số lùi máy từng cảnh.
- **Hiệu ứng như The Shadow:** hút năng lượng trước đòn (`tuLuc`), đứng hình, nổ nhiều lớp (`cuNo`), sóng bẻ cong (`beCong`), dải sáng theo nắm tay (`daiTay`), vòng gió khi né (`vongGio`), bóng mờ khi lao nhanh (`mo`), quay chậm đúng khoảnh khắc; cộng khói cầu, sao va, vệt tốc độ của phim này (`bl_hieuung.ts`). Brock = lửa cam trên thép, MINKU = ngọc.
- **Ánh sáng mềm, phát hào quang (chủ kênh, 02/01/2027):** `hao` (hào quang toả tia), `dom` (đốm sáng), `daiTay` (dải lụa lửa), `saoVa` (giờ là hào quang mềm), `toiNen` (phòng tối lại khi bùng nổ), `khien` (tấm chắn vẽ trước nhân vật) trong `bl_hieuung.ts`. Nền lab rất sáng nên luôn gọi `toiNen` trước vụ nổ, không thì ánh sáng bị nuốt.
- **Đoạn mẫu đã dựng:** `BL-BrockA` (`BrockA.tsx`, 36 giây, phim 4:04-4:40, tiếng `sfx_brockA.py`, chạy `python3 amnhac/tachchuoi.py hit1 dam no chuong vut set tiasang riser1 braam phale` trước). Giọng: Brock = "David - Space Adventurer Pirate" `PkXdd1CtcEwYvEaKpJSR`, MINKU = "Ryan V" `mzgws3Unv9H6dssSENOX` (chờ duyệt), tệp ở `giong/`. Nhạc trong mẫu mượn của phim 1, sẽ làm nhạc riêng.

## Bản một cú máy (chủ kênh góp ý 02/01/2027)
- `BL-BrockB` (`BrockB.tsx`, tiếng `sfx_brockB.py`) thay `BrockA`: một `Canh` duy nhất, người (`XB XM pB pM yB yM`), đồ vật (`BAN`, `KH`), vết vỡ (`hienTruong`) và máy quay (`KCAM`, đường cong liền) đều là hàm của thời gian. Quay chậm bằng `GIOTG` (không nhảy giờ). Các trận sau làm theo cách này.
- Công cụ mới trong `bl_hieuung.ts`: `khoiMin` (khói mịn), `ngonBau` (ngón tay bấu mép), `manhVo` (mảnh vỡ văng rồi nằm lại), `vetCay`; vật `banthep`, `chanban` trong `vatthe.ts`; `GIO.sach` (bụi trắng mịn cho nơi sạch). Dùng `tay: ["cam","cam"]` khi đã vẽ ngón bằng `ngonBau`.
- Trạng thái phòng lab cuối đoạn (G04 phải nối tiếp): sàn vỡ ở x -176, khiên nứt nằm ở x -750, bàn gãy ở x -950, vết cày; Brock ở (-430, 0, 0), MINKU ở (378, 0, 30).

## Trọn trận Brock G01-G07 (02/01/2027): `BL-BrockF`
- `BrockF.tsx` (68,3 giây, một cú máy liền, 4098 khung), tiếng `sfx_brockF.py`, tệp `TRAN-BROCK-A.mp4`. Ngắn hơn bảng beat (120 giây) vì chủ kênh muốn nhịp nhanh: các cảnh sau trong phim phải dời giờ theo.
- Hai đồng hồ: `TG(t)` đổi giờ phim sang giờ trận (bảng `WT` chỉnh nhanh chậm từng đoạn), `GIOTG` thêm quay chậm; tệp tiếng đọc thẳng bảng `WT` nên chỉnh nhịp là tiếng tự theo.
- Chiêu biến mất: `VAN` (lúc tan, lúc hiện), `tanSang`, `vetChop`, loạt chớp `CHOP`.
- Giọng: Julian = "Leo" `xnU1wcYgM5PoDa3ASLsH`, Arthur = "Harcourt" `tialVtm9Mnp6DPzBFp3K`, nhân viên nữ = "Veronika" `OKGMpOFvhRDBGmrIHdgO` (chờ duyệt). Nhạc riêng: `ba-nhung-vlog/amnhac/nhac/bl_brock.mp3`.
- Kết thúc: Brock ngồi dựa đệm x 765, MINKU (545, 0, 30), Julian (300, 0, 20), Arthur (-10, 0, -40), bảng thông báo nội bộ; sàn vỡ ở x -176, 190, 330, 640.
- **Khoảng dừng và gió (chủ kênh nhắc 02/01/2027, như phim 1):** mọi cú chạm tự khựng 3-6 khung (`mocKhung`), cú thật mạnh dài gấp 1,9 lần (`may.khungK`). Gió nền `may.gio` 1,15; mỗi vụ nổ thổi tóc áo ra xa tâm (`NO_GIO`, `GIO.giat`), giấy tờ bay rồi nằm lại (`giayBay`). Không bao giờ hạ gió xuống gần 0 trong cảnh đánh nhau.
