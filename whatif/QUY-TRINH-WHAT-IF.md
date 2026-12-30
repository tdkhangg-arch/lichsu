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

## Trận Rook trọn vẹn (`Shadow-Tran4`, 91 giây) – mẫu cho các trận sau
- **Cảnh phải nối tiếp:** khán giả luôn thấy nhân vật ĐI từ nơi này sang nơi kia, cùng bầu trời, cùng dấu đổ nát. Rook: phố -> bay lên mái -> phượng hoàng đâm thủng mái -> đại sảnh (lỗ trần còn nguyên) -> bị giáng xuyên sàn, móng, hầm rượu, đất rễ cây, xương cổ, đá tinh thể, đá nóng chảy -> hang dung nham -> bay ngược lên đúng cái giếng đó. Cấm cắt thẳng sang nơi mới, cấm chớp trắng để giấu chỗ nối.
- **Mã:** `Pho1.tsx` (phố), `TranB.tsx` (thân trận theo đồng hồ cũ), `Chen.tsx` (giếng xuyên đất, xuống và lên), `Tran4.tsx` (ghép dòng thời gian), `canh.ts` (`mai`, `sanh`, `gieng`, `ham`; `TANG` = các tầng đất). Xuất: `tran4.sh`.
- **Nét mặt:** `mat.ts` + `mat3.ts`. Mỗi cảm xúc một dáng riêng: `so` tái mặt, răng va lập cập, con ngươi co tí; `kinh` há vuông, tóc dựng; `khinh` sụp mí nhìn xuống, nhếch một bên mép; `hukh` nhếch hở răng; `choang` mắt xoáy ốc; `docuoi` cười gượng. Người diễn theo mặt (`dien2` trong TranB: khinh thì ngửa cằm, sợ thì rụt cổ và run).
- **Tiếng:** KHÔNG dùng tiếng tổng hợp sóng sin kiểu cũ (nghe giống các kênh khác). Kho riêng `vo/tieng/*.mp3` tạo bằng ElevenLabs Sound Effects v3 (mỗi tiếng một lời tả ngắn, 2-4 bản, rất rẻ), soi bằng `nghe.py`. `sfx_tran4.py` dựng như phim: mỗi cú đánh 3-5 lớp + nền trầm, điểm va canh đúng khung hình, vang riêng từng không gian, trái phải theo hình, lặng khoảng 0,1 giây trước cú lớn, nhạc hạ xuống dưới giọng.
- **Còn thiếu:** nhân vật quần chúng có mặt mũi, quần áo, biểu cảm riêng (khán giả sảnh hiện là bóng tối mắt sáng). Làm sau khi chốt trận Rook.
- **Mềm, không khô cứng (yêu cầu 30/12/2026):** khớp có lò xo (`lan` trong `dong.ts`: vào mềm, vọt quá, lắng lại, đã bù trễ nên điểm chạm vẫn đúng mốc); chó phi 60 hình có nhún thân; 50 bóng là vòng cử động 30 khung, bóng gần ống kính dựng trực tiếp; phượng hoàng đập xuống nhanh lên chậm, đuôi lượn sóng. Không dùng ảnh tĩnh cho nhân vật phụ.
- **Khói, bụi, lửa mỏng như thật:** `khoilua.ts`: đám lửa là một thân liền liếm lên rồi xé sợi (`lua2`/`dam`), khói nhiều làn mỏng nhìn xuyên được (`cot`, `khoi`), bụi có màn sương sát đất nối các cuộn (`bui`). Tránh cục tròn, viền cứng, chân lửa trắng bệt.

## Quy tắc dàn trận (chủ kênh góp ý sau trận Rook, 30/12/2026)
- **Mỗi lần đổi chỗ phải có lý do nhìn thấy được:** ai đuổi, ai chạy, bay từ đâu tới đâu. Mẫu (trận Rook, đã dựng): Rook bay lùi ra xa rồi gọi chó; nhân vật chính quỳ xuống giữa phố, nền loang ra mảng đen, 50 cái bóng trồi lên, đàn chó đứng xa mép mảng đen; chó lao tới thì bóng tan và nhân vật chính bay vút lên; Rook hả hê "Look! He's running away!"; chó đuổi lên mái; bóng hiện ra tóm cổ từng con.
- **Giữ khoảng cách trước chiêu lớn:** nhân vật chính bay tới thì đối thủ bay lùi ra xa rồi mới tung chiêu. Trên hình hai người cách nhau ít nhất nửa khung; quân của hai bên không chồng lên nhau trước lúc va chạm.
- Mỗi khung chỉ một điểm nhìn chính. Đối thủ không được lọt nửa người ở góc khung khi đang quay người khác.
- **Đòn kết hai nhịp:** búng tay một cái, đối thủ bay lên; nhân vật chính bay theo đấm thêm một cú, đối thủ bắn vào lá cờ biểu tượng của chính hắn.

## Hiệu ứng đòn đánh (chủ kênh yêu cầu 30/12/2026, dùng cho mọi trận)
Mỗi đòn có 4 lớp, làm bằng `ba-nhung-vlog/vo/src/chieu.ts`: (1) tụ sáng ở nắm tay hoặc bàn chân lúc lấy đà, (2) dải xé gió bám đúng đường tay chân, có sóng khí chẹn phía trước, (3) nhoè chuyển động thật lúc ra đòn (`mo()`), (4) trúng đòn: vòng hơi nước nở ra, tia văng, vệt loé ngang. Quay chậm một nhịp ngay trước cú lớn. Màu riêng từng người: nhân vật chính xanh ngọc, Rook lửa cam, bóng xanh lá; các đối thủ sau mỗi người một màu.
