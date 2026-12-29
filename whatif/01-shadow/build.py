# python3 build.py -> script.md + KICH-BAN-CAI-BONG.docx
from script import CH, NAME, timed, fmt
from expr import E
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
TITLE = "What If Your Shadow Trained While Everyone Bullied You?"
O, T = timed(); _e = iter(E); assert len(E) == sum(len(c[4]) for c in O); O = [(a, b, c, d, [r + (next(_e),) for r in rows]) for a, b, c, d, rows in O]; words = sum(len(r[3].split()) for c in O for r in c[4]); chars = sum(len(r[3]) for c in O for r in c[4])
FIVE = [("Rook Ashdown", "Lửa", "Bầy chó lửa trắng; phượng hoàng lửa cao bằng đấu trường", "Mỗi ngọn lửa là một nguồn sáng, tạo thêm một cái bóng: 50 con chó thành 50 Tun", "Đốt ảnh mẹ → bị thổi tắt như nến", "Cam, trắng"),
 ("Bram Holt", "Trọng lực", "Kéo mây sập xuống; búa thiên thạch; bắt cả đấu trường quỳ", "Cái bóng không có trọng lượng", "Ép trán bạn chạm sàn → trán hắn chạm sàn", "Tím"),
 ("Isolde Frey", "Băng gương", "Đóng băng âm thanh; nghìn phân thân, nghìn ngọn giáo", "Hình trong gương không có bóng, chỉ người thật có", "Bắt bạn soi gương cả đêm → phải nhìn chính mình", "Xanh nhạt, bạc"),
 ("Wren Sable", "Tơ điều khiển", "Mười sợi tơ đỏ khóa cơ thể; giật dây cả nhà vua", "Cô ta chỉ điều khiển được cơ thể, còn cái bóng là người thứ hai", "Bắt bạn nhảy → phải cúi chào bạn", "Đỏ"),
 ("Cassian Vale", "Mặt trời (gần hạng SS)", "Mười hai vòng phép; tia sáng; rút mọi ánh sáng thành một ngọn giáo", "Hắn tắt hết ánh sáng, nên cả thế giới thành bóng của bạn", "Đẩy bạn bằng một ngón tay → được bạn chìa tay kéo lên, rồi thành số 0", "Vàng kim")]
HOOK = [("Mở màn", "Người đang cười, nhưng một trăm nghìn cái bóng đang run; cái bóng của Tun bẻ khớp tay"), ("Zero", "\"Nhớ cây lau nhà này nhé\""), ("The Five", "Đêm nào cũng có ai đó vạch một nét lên tường, không phải bạn"), ("Something is late", "Bạn ngủ, cái bóng thì không; tay nó quấn băng, tay bạn thì không"), ("One finger", "\"Goodnight, shadow.\" – \"Not tonight.\""), ("The bottom", "\"Cậu có biết thứ gì lớn lên trong mười sáu năm tối tuyệt đối không? Tớ.\""), ("Seven years in the dark", "Cái bóng giấu bàn tay đang mờ dần sau lưng"), ("Your statue", "Kẻ hại bạn dựng tượng bạn, còn tạc sai cặp kính"), ("The hand in the crowd", "Kim thứ hai vượt SS, cỗ máy khổng lồ sập; bóng của Cassian tìm cách chuồn"), ("One: Fire", "50 con chó săn, 50 bạn"), ("Two: Weight", "Một trăm nghìn người quỳ, một người đứng"), ("Three: Mirrors", "Đang bị vây thì tháo kính ra lau"), ("Four: Threads", "Bạn đang nhảy, cái bóng thì không"), ("All at once", "Trời sắp sập mà Tun vẫn cẩn thận gấp áo khoác"), ("Five: The Sun", "Thế giới tối đen, hai vòng kính bật sáng, rồi thứ khổng lồ mở mắt"), ("The witnesses", "Năm cái bóng đứng dậy làm chứng; cây lau nhà quay lại"), ("Goodnight", "Ai viết lá thư; cái bóng của cô bé có mực trên ngón tay")]
MYS = [("Chiếc kim thứ hai", "Chương 1: khẽ giật dưới lớp bụi", "Chương 8: quay vượt SS rồi bay xuyên tường. Máy đo đúng, chỉ là đo nhầm người"), ("Vì sao mọi cái bóng run sợ?", "Mở màn, phố mưa, đấu trường", "Trước chiêu hợp thể: bóng của Tun chìa tay, chúng thôi run và đứng thẳng dậy"), ("Biệt danh Zero", "Chương 1: cả trường gọi để cười nhạo", "Trận cuối: một trăm nghìn người hô vang; Cassian cũng thành số 0 nhưng \"cái tên đó có chủ rồi\""), ("Ai gửi thư cho một cậu bé số 0?", "Chương 1: nét chữ quen quen", "Chương cuối: chính cái bóng viết"), ("Ai đếm từng ngày trên tường?", "Chương 2: nét vạch không phải của bạn", "Chương 3: cái bóng thức mỗi đêm"), ("Cái bóng giấu điều gì?", "Chương 6: bàn tay mờ giấu sau lưng", "Trận Cassian: mỗi đòn đỡ thay bạn, nó mất đi một phần"), ("Cây lau nhà", "Chương 1: phần của Tun", "Chương 15: phần của Cassian"), ("Vua gật đầu lia lịa", "Chương 7: sợi tơ sau gáy", "Trận Wren: \"Ai ký hết đống này thế?\""), ("Bóng của pháp sư rất mờ", "Chương 2: bóng Cassian như khói", "Chương 5: ánh sáng bên trong ăn mòn cái bóng")]
VFX = [("Đại Thước của Hiệp hội", "Máy 3D bằng đồng cao mười tầng: mặt đồng hồ, bánh răng, còi hơi, hai chiếc kim; rung, xì khói, văng ốc rồi sập", "Mới"), ("Bóng run sợ", "Mỗi người có một cái bóng riêng tách khỏi chuyển động của chủ: mắt trắng, run, co lại, dạt ra khi Tun đi qua", "Mới, dùng khắp phim"), ("Cái Bóng", "Vẽ lại đúng bộ khung nhân vật bằng màu đen đặc, viền sáng xanh lá, hai vòng kính phát sáng; đứng dậy từ mặt đất bằng cách xoay mặt phẳng bóng 90 độ. Bản khổng lồ là cùng hình đó phóng to sau đường chân trời.", "Mới, nhưng dựa trên bộ khung có sẵn"),
 ("Lửa của Rook", "Chó lửa: khối 3D nhiều lớp cam, vàng, trắng, răng cưa đổi mỗi 2 khung. Phượng hoàng: cánh ghép từ vệt sáng.", "Mới"), ("Trọng lực của Bram", "Sàn lõm từng nấc, đá ép bẹp, mây kéo hình phễu, vòng tím nén xuống", "Có sẵn một phần: hố, nứt đất, đá bay"),
 ("Gương của Isolde", "Vách kính 3D phản chiếu hình 2D, xoay đồng loạt, vỡ dây chuyền", "Mới"), ("Tơ của Wren", "Đường cong đỏ căng chùng nối ngón tay với khớp nhân vật", "Mới, đơn giản"),
 ("Chiêu hợp thể", "Bốn vòng phép chồng nhau, quả cầu lửa bọc gương khâu tơ; bóng cả khán đài loang như mực về tay Tun; nổ thành mưa sao bốn màu", "Mới, cảnh nặng nhất trước trận cuối"), ("Ánh sáng của Cassian", "Mười hai vòng phép xoay, chùm tia, dải sáng rút khỏi thành phố", "Có sẵn một phần: chưởng, vòng sóng, nổ sáng, mây dạt"), ("Đánh trên không", "Rượt đuổi, va chạm chớp nhoáng, đấm liên hoàn", "Có sẵn từ demo Đại chiến trên không"), ("Kịch bóng nhân chứng", "Bóng đen trên tường trắng, chuyển động chậm, không nhạc", "Mới, đơn giản")]
AFTER = [("An toàn YouTube", "Không ai mất mạng, không máu. Tun trả từng món nợ đúng cách đã bị đối xử, rồi cứu Cassian. Không dùng từ \"kill\". Khi đăng chọn \"không dành riêng cho trẻ em\"."), ("Chớp sáng", "Mỗi đòn tối đa một chớp trắng ngắn; không nhấp nháy quá 3 lần mỗi giây."), ("Giọng", f"Khoảng {chars:,} ký tự. 1 người kể (Marcus, cùng giọng StickDad hoặc chọn giọng mới), Tun, Cái Bóng (giọng Tun hạ trầm), Cassian, Bram, Wren, giáo sư, người xướng lễ, vua.".replace(",", ".", 1)), ("Tên cần anh duyệt", "Tun và Zero do anh đặt. Suppose You, Vesper Academy, the Hollow và năm tên phản diện do em đặt. Tất cả chưa tra trùng."), ("Khác các phim phép thuật có sẵn", "Không dùng tên, câu chú, huy hiệu của truyện nào. Luật riêng của phim: phép thuật là ánh sáng, ai cháy sáng thì cái bóng gầy mòn.")]
TT = [TITLE, "What If You Had Zero Magic, But Your Shadow Was Beyond S-Rank?", "What If They Called You ZERO, Until Your Shadow Stood Up?"]
# ---- markdown ----
m = [f"# {TITLE}", "", f"Độ dài ước tính {fmt(T)} · {words} từ · {sum(len(c[4]) for c in O)} câu. Nguồn: `script.py`, xuất bằng `build.py`.", ""]
for i, (en, vi, a, b, rows) in enumerate(O): m += [f"## {i}. {en} ({fmt(a)}–{fmt(b)})", f"*{vi}*", ""] + [f"- **{NAME[s]}** ({fmt(t)}): {e}  \n  _{v}_  \n  Biểu cảm: {x}  \n  Hình: {p}" for t, d, s, e, v, p, x in rows] + [""]
open("script.md", "w").write("\n".join(m))
# ---- docx ----
D = Document(); S = D.sections[0]; S.orientation = WD_ORIENT.LANDSCAPE; S.page_width, S.page_height = Cm(29.7), Cm(21); S.left_margin = S.right_margin = Cm(1.5); S.top_margin = S.bottom_margin = Cm(1.4)
st = D.styles["Normal"]; st.font.name = "Arial"; st.font.size = Pt(10); st.element.rPr.rFonts.set(qn("w:eastAsia"), "Arial"); st.paragraph_format.space_after = Pt(4)
for n, z, c in (("Title", 24, "1F9E98"), ("Heading 1", 16, "1F9E98"), ("Heading 2", 13, "35507E")):
    h = D.styles[n]; h.font.name = "Arial"; h.font.size = Pt(z); h.font.bold = True; h.font.color.rgb = RGBColor.from_string(c); rf = h.element.get_or_add_rPr().get_or_add_rFonts(); [rf.set(qn("w:" + k), "Arial") for k in ("ascii", "hAnsi", "eastAsia", "cs")]; [rf.attrib.pop(qn("w:" + k), None) for k in ("asciiTheme", "hAnsiTheme", "eastAsiaTheme", "cstheme")]
def shade(c, x): e = OxmlElement("w:shd"); e.set(qn("w:val"), "clear"); e.set(qn("w:fill"), x); c._tc.get_or_add_tcPr().append(e)
def table(head, rows, w, size=9, bold0=True):
    t = D.add_table(1, len(head)); t.style = "Table Grid"; t.autofit = False
    [g.set(qn("w:w"), str(int(Cm(x).twips))) for g, x in zip(t._tbl.tblGrid.findall(qn("w:gridCol")), w)]
    e = OxmlElement("w:tblHeader"); e.set(qn("w:val"), "true"); t.rows[0]._tr.get_or_add_trPr().append(e)
    for i, r in enumerate([head] + rows):
        cs = t.rows[0].cells if i == 0 else t.add_row().cells
        if i: x = OxmlElement("w:cantSplit"); t.rows[-1]._tr.get_or_add_trPr().append(x)
        for j, v in enumerate(r):
            cs[j].width = Cm(w[j]); p = cs[j].paragraphs[0]; p.paragraph_format.space_after = Pt(1); q = p.add_run(v); q.font.size = Pt(size)
            if i == 0: q.bold = True; q.font.color.rgb = RGBColor(255, 255, 255); shade(cs[j], "35507E")
            elif j == 0 and bold0: q.bold = True
    D.add_paragraph(); return t
D.add_paragraph("CÁI BÓNG", style="Title"); D.add_paragraph(TITLE).runs[0].bold = True
D.add_paragraph(f"Phim số 1, kênh quốc tế (tiếng Anh). Độ dài ước tính {fmt(T)}, {words} từ, {len(O)} chương. Giọng kể gọi khán giả là \"you\". Nhân vật chính: Tun, biệt danh Zero.")
D.add_picture("zero-sheet.jpg", width=Cm(18))
D.add_page_break(); D.add_heading("Dàn nhân vật", 1); D.add_picture("cast-sheet.jpg", width=Cm(15)); D.add_picture("school-sheet.jpg", width=Cm(13))
D.add_page_break(); D.add_heading("Cỗ máy của Hiệp hội và những cái bóng run sợ", 1); D.add_picture("gauge-scene.jpg", width=Cm(24))
D.add_page_break(); D.add_heading("Bảng biểu cảm", 1); D.add_picture("mood-sheet.jpg", width=Cm(26))
D.add_page_break()
D.add_heading("Ý tưởng cốt lõi", 1)
for x in ("Phép thuật là ánh sáng ở bên trong. Pháp sư càng sáng thì cái bóng của họ càng gầy mòn. Tun không có chút phép nào, nên cái bóng của cậu lớn lên trong mười sáu năm tối tuyệt đối.", "Vì thế kẻ địch càng mạnh, ánh sáng càng chói, cái bóng càng đậm. Mỗi trận có một cách thắng riêng, không phải chỉ là đấm mạnh hơn.", "Năm món nợ được trả đúng theo cách Tun từng bị đối xử. Trận cuối không kết thúc bằng cú đấm, mà bằng việc sự thật bị phơi bày trước một trăm nghìn người.", "Phần tình cảm: cái bóng khổ luyện mười năm vì Tun là người duy nhất từng chúc nó ngủ ngon."): D.add_paragraph(x, style="List Bullet")
D.add_heading("Năm kẻ bắt nạt và cách Tun thắng", 1); table(["Tên", "Phép", "Chiêu đã mắt", "Vì sao cái bóng thắng", "Món nợ và cách trả", "Màu"], [list(r) for r in FIVE], [3, 2.8, 5.8, 6.2, 5.9, 2.7])
D.add_heading("Mốc thời gian", 1); table(["Bắt đầu", "Dài", "Chương", "Nội dung"], [[fmt(a), f"{round(b - a)} giây", en, vi] for en, vi, a, b, _ in O], [2.4, 2.6, 9, 12.4])
D.add_heading("Các điểm giữ người xem", 1); table(["Chương", "Khoảnh khắc"], [list(h) for h in HOOK], [7, 19.4])
D.add_heading("Bí ẩn gài và lời giải", 1); table(["Câu hỏi", "Gài ở đâu", "Lộ ở đâu"], [list(x) for x in MYS], [8, 9, 9.4])
D.add_page_break(); D.add_heading("Kịch bản chi tiết", 1)
for i, (en, vi, a, b, rows) in enumerate(O):
    D.add_heading(f"{i}. {en}  ·  {vi}  ·  {fmt(a)}–{fmt(b)}", 2)
    table(["Mốc", "Ai nói", "Lời tiếng Anh", "Bản dịch", "Biểu cảm", "Hình, máy quay, hiệu ứng, tiếng"], [[fmt(t), NAME[s], e, v, x, p] for t, d, s, e, v, p, x in rows], [1.3, 2.3, 6.1, 5.6, 5, 6.1], 8)
D.add_heading("Hiệu ứng cần dựng", 1); table(["Hiệu ứng", "Cách làm", "Tình trạng"], [list(v) for v in VFX], [4.4, 15, 7])
D.add_heading("Lưu ý sản xuất", 1); table(["Mục", "Ghi chú"], [list(v) for v in AFTER], [5.4, 21])
D.add_heading("Tiêu đề gợi ý", 1)
for x in TT: D.add_paragraph(x, style="List Number")
D.save("KICH-BAN-CAI-BONG.docx"); print("ok", fmt(T), words, chars)
