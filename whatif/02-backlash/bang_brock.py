"""Ghép 16 khung hình mẫu trận Brock thành 2 trang có giờ và chú thích."""
import sys; from PIL import Image, ImageDraw, ImageFont
F, O, D = sys.argv[1:4]
C = [("3:50", "G01 · 4.2x", "Chloe vu MINKU làm vỡ mẫu vật. Máy lướt từ trên cao xuống, cả phòng cười."), ("3:56", "G01", "Góc thấp: Brock đập hai nắm thép toé lửa. “Let's see what you've got.”"), ("4:00", "G01 · 6.0x", "Cú đấm đầu nện vào tấm chắn. Đứng hình, giáp tay nứt, khói cầu đồng tâm."), ("4:04", "G02", "Đặc tả: nắm thép to gấp đôi tay cậu lao thẳng vào ống kính."), ("4:08", "G02 · 6.8x", "Ngả người né cú móc, nắm đấm lướt sát kính, quay chậm một nhịp."), ("4:14", "G02", "Nấp sau tấm chắn, bị dồn lùi, hai chân cày vệt trên sàn."), ("4:22", "G03 · 7.6x", "“A stain on this lab.” Brock nhấc cả bàn thép quá đầu ném tới."), ("4:28", "G03", "Trượt qua gầm bàn đang bay: vệt tốc độ trắng, xanh, vàng."), ("4:34", "G03 · 7.2x", "Bật dậy sau lưng, hai lòng bàn tay đẩy vào lõi giáp. Brock chúi về trước."), ("4:40", "G04 · 8.0x", "Máy nghiêng, mọi người chửi hùa. Băng tay rực lên, mặt cậu lại buồn."), ("4:48", "G04 · 7.6x", "Một tay đỡ gọn nắm thép. Sóng lực lan trên sàn. Cậu không muốn làm hắn đau."), ("4:54", "G04", "Giáp nháy đèn vàng, xì hơi. Brock kiệt sức vẫn nói: “Again.”"), ("4:57", "G05 · 7.6x", "Cậu chỉ xoay người. Brock lao vào đệm an toàn, giáp tự khoá."), ("5:04", "G05", "Trọng tài dừng trận. MINKU chìa tay cho người vừa đánh mình."), ("5:12", "G06 · 9.5x", "Julian giả vờ bênh vực, thì thầm “You're still pathetic.” Số vọt lên."), ("5:33", "G07", "Arthur hiền từ ở cửa. Thông báo KINDNESS ONLY. Nguồn sức mạnh sắp tắt.")]
f1, f2 = ImageFont.truetype(F, 30), ImageFont.truetype(F, 24)
def dong(d, s, w):
    L, c = [], ""
    for t in s.split():
        if d.textlength((c + " " + t).strip(), font=f2) > w: L.append(c); c = t
        else: c = (c + " " + t).strip()
    return L + [c]
for p in range(2):
    W = Image.new("RGB", (1680, 4 * 590 + 20), "#0f2236"); d = ImageDraw.Draw(W)
    for k in range(8):
        i = p * 8 + k; x, y = 20 + (k % 2) * 830, 20 + (k // 2) * 590; im = Image.open(f"{O}/soat-BL-BrockKH-{i * 60 + 30}.jpg").resize((810, 456)); W.paste(im, (x, y)); g, n, s = C[i]
        d.text((x + 4, y + 464), f"{i + 1}. {g}  {n}", font=f1, fill="#7ff4e8")
        for j, l in enumerate(dong(d, s, 800)[:2]): d.text((x + 4, y + 502 + j * 30), l, font=f2, fill="#ffffff")
    W.save(f"{D}/brock-khung-{p + 1}.jpg", quality=89)
