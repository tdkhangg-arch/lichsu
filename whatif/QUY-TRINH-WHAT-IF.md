# Quy trình làm phim What If (rút từ hướng dẫn "what-if-animation" chủ kênh gửi 30/12/2026)
Bản gốc viết cho Blender; mình dùng three.js + Remotion nên chỉ lấy nguyên tắc. Chỉ chép con số, không chép nhân vật, hình hay nhạc của kênh khác.

1. **Đo mẫu trước.** Video tham khảo của chủ kênh: 41 cảnh / 63,7 giây = 1,55 giây mỗi cảnh; nhân vật chừng 3 đầu; viền tím than đều; mặt dán lên đầu cầu.
2. **Ý tưởng:** một luật lạ, một giới hạn thời gian, một người nhân vật yêu. Phỏng vấn chủ kênh lấy chuyện thật của mình.
3. **Kịch bản:** có người nói trong 30 giây đầu; cho xem trước, giải thích sau (tối đa hai câu); nhân vật chính không vắng quá 30 giây; thoại dưới 8 chữ. Cảnh trước phải gây ra cảnh sau.
4. **Giọng:** thu theo đoạn dài; lặng quá 0,4 giây thì rút; mốc từng chữ quyết định độ dài cảnh.
5. **Nhân vật:** xem trước, bên, sau; một chi tiết dễ nhớ; chờ duyệt.
6. **Bản xám:** dựng cả phim bằng khối trơn, giọng thật, đúng nhịp, xuất độ phân giải thấp và CHỜ DUYỆT trước khi làm đẹp. (Áp dụng từ trận Bram trở đi.)
7. **Máy quay:** mỗi hành động lớn 4 cảnh: toàn (ở đâu), cận (cái gì đang tới), cú chạm, khuôn mặt (nặng cỡ nào). Giữ máy một phía của hai người. Kẻ tấn công phải chạy vào hình trước, không cắt tới lúc đã đứng sẵn.
8. **Chuyển động:** cú đấm tới đích chừng 3 khung ở 24 hình/giây; lực đi từ chân, hông, vai, tay; người kia phản ứng đúng khung bị trúng; có gió, bụi; không ai đứng đơ sau cú đánh. **Đo bằng `ba-nhung-vlog/vo/do.sh`:** chỗ giật, trượt chân, đứng im, khoảng cách nắm đấm tới mặt.
9. **Ánh sáng:** mỗi cảnh một nguồn chính, một màu, chạm vào mặt; có bóng dưới chân. Gom một khung mỗi cảnh vào một ảnh để duyệt trước khi xuất.
10. Góp ý cần ba thứ: giây thứ mấy, sai gì, muốn gì.

## Yêu cầu của chủ kênh cho cảnh đánh nhau (30/12/2026)
- **Đòn đánh phải co rồi mới duỗi rồi giật về** (`damK`, `daK` trong `vo/src/dong.ts`): khuỷu kéo sát hông, vai xoay, cẳng tay bật ra sau cùng; đá thì nhấc gối gập ống chân trước.
- **Trúng đòn thì bay xa**, rơi xuống cày một vệt dài lún đất đá (`ranh` trong `vo/src/bai.ts`).
- **Bãi chiến trường:** ngay từ đầu trận mặt đất đã nứt, có hố, gạch vụn, xà gỗ gãy; đánh tới đâu tan hoang tới đó và dấu vết giữ nguyên (`baiChien`). Nhà xuyên thủng rồi sập (`xuyen`, `sap`).
- Bối cảnh và góc máy đổi liên tục theo hướng người bị đánh văng.
- Mẫu: `Dien2.tsx` (`Shadow-Dien2`), `dien2.sh`, `sfx_dien2.py`.
