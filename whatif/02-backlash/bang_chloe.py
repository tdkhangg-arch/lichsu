"""Ghép 12 khung hình mẫu trận 2 (Chloe và Brock) thành 2 trang có chú thích. python3 bang_chloe.py FONT THU_MUC_ANH THU_MUC_RA"""
import sys; from PIL import Image, ImageDraw, ImageFont
F, O, D = sys.argv[1:4]
C = [("Thành phố đêm · 7.0x", "Đấu trường mô phỏng. Lấy đủ ba điểm mốc vàng trước khi cổng đóng. Hai đối thủ, không một lời sỉ nhục."), ("Thành phố đêm", "Chloe bay lên, tách một Brock thành năm. Chỉ một người là thật."), ("Thành phố đêm · 6.5x", "MINKU đấm thẳng, nắm tay xuyên qua người. “It wasn't real.” Mất lực vô ích."), ("Thành phố đêm", "Brock thật lao tới từ phía sau. MINKU tan thành ánh sáng, hiện ra sau lưng hắn."), ("Nền đổi sang rừng · +0.0", "Năm Chloe cùng cười lịch sự: “Good attempt. Try the next one.” Số không nhúc nhích."), ("Rừng · 1/3", "Ảo ảnh không có bóng trên sàn. Cậu nhận ra, bay tới chạm điểm mốc thật."), ("Nền đổi sang sa mạc · 6.0x", "Brock nện hai nắm thép, sóng cát dựng cao như tường. MINKU bật qua ngọn sóng."), ("Mô phỏng vỡ", "Nền bong từng ô. Tháp màn hình đổ về phía Chloe, trong khi điểm mốc vàng ngay tầm tay cậu."), ("Lưới trống · 5.7x", "Cậu bỏ điểm mốc, quay người lao đi như tia chớp."), ("Lưới trống · 5.5x", "Một mình đỡ cả toà tháp cho người từng vu oan mình. Chloe sững sờ."), ("Hết giờ · 5.0x", "Brock không hiểu chuyện, hất cậu văng vào đệm. “Assessment failed.”"), ("Đèn tắt", "“I wasn't going to let it fall on you.” Chloe nhìn lại tờ báo cáo: nó đã bị cắt mất một phần.")]
f1, f2 = ImageFont.truetype(F, 30), ImageFont.truetype(F, 24)
def dong(d, s, w):
    L, c = [], ""
    for t in s.split():
        if d.textlength((c + " " + t).strip(), font=f2) > w: L.append(c); c = t
        else: c = (c + " " + t).strip()
    return L + [c]
for p in range(2):
    W = Image.new("RGB", (1680, 3 * 590 + 20), "#171440"); d = ImageDraw.Draw(W)
    for k in range(6):
        i = p * 6 + k; x, y = 20 + (k % 2) * 830, 20 + (k // 2) * 590; W.paste(Image.open(f"{O}/soat-BL-ChloeKH-{i * 60 + 30}.jpg").resize((810, 456)), (x, y)); n, s = C[i]
        d.text((x + 4, y + 464), f"{i + 1}. {n}", font=f1, fill="#c8a4ff"); L = dong(d, s, 800); assert len(L) < 3, s
        for j, l in enumerate(L): d.text((x + 4, y + 502 + j * 30), l, font=f2, fill="#ffffff")
    W.save(f"{D}/chloe-khung-{p + 1}.jpg", quality=89)
