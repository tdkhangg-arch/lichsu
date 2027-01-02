# python3 build2.py -> script-ban2.md + KICH-BAN-CAI-BONG-BAN-2.docx (kịch bản bản 2, có cột chữ phấn và ghi rõ câu nào phải thu giọng lại)
from script2 import timed2, NAME, fmt
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
TITLE = "What If Your Shadow Trained While Everyone Bullied You?"; O, T = timed2(); R = [r for c in O for _, _, r in c[4]]; moi = [r for r in R if r["cu"] is None]; TN = {**NAME, "*": "TRẬN ĐÃ DỰNG"}
gi = lambda r: "trận đã dựng" if r["ai"] == "*" else "giọng mới" if r["cu"] is None else "giọng cũ"
SUA = [("1. Rút phần quá khứ", "Phần quá khứ gọn còn khoảng 6 phút, và bị cắt làm ba khúc: cứ khoảng 2 phút lại quay về đấu trường một lần, chiếc kim thứ hai nhích thêm: D, B, A, rồi còi hú ở S."), ("2. Một con số xuyên suốt", "Chiếc kim thứ hai trên máy đo, cùng chữ phấn hiện trên hình ở các mốc: NIGHT 1 → 3,650, FALLS 11,000, SHADOWS 1 → 50 → 100,000, và đếm ngược FIVE LEFT → NONE LEFT."), ("3. Câu ngắn, không bỏ quên \"bạn\"", "Lời kể không còn câu nào quá 14 từ. Cassian, Bram, Wren, nhà vua đều nói dưới 8 từ mỗi câu. Giáo sư và lời tâm sự của Cái Bóng được giữ dài hơn vì là chỗ gài và chỗ xúc động."), ("4. Nối trận Rook", "Chó lửa húc bạn bay khỏi đấu trường xuống khu phố cổ, khán giả chạy ra tường thành xem, bạn đút tay túi quần đi trở lại: khớp thẳng vào giây đầu của trận đã dựng. Hang lửa được gài từ chương 1 (cái hố dùng để đun nước tắm), đại sảnh chính là nhà ăn nơi bạn bị bắt nhảy."), ("5. Áo cháy", "Cảnh gấp áo khoác đổi thành tháo kính, gấp gọn, đưa lính gác; cuối phim người lính trả lại, lau sạch hơn."), ("Thêm theo yêu cầu", "Nhân vật chính không có tên, không tự nói; mọi lời là giọng kể gọi \"you\". \"Zero\" chỉ là biệt danh. Tên kênh: MINKU.")]
with open("script-ban2.md", "w") as f:
    f.write(f"# {TITLE}\n\nBản 2 (30/12/2026) · dài {fmt(T)} tính theo giọng thật · {len(R)} dòng · thu mới {len(moi)} câu ({sum(len(r['en']) for r in moi)} ký tự). Nguồn: `script2.py`, xuất bằng `build2.py`. Bản 1 giữ nguyên ở `script.md`.\n\n## Đã sửa gì\n" + "".join(f"- **{a}:** {b}\n" for a, b in SUA))
    for k, (en, vi, a, b, rows) in enumerate(O):
        f.write(f"\n## {k}. {en} ({fmt(a)}–{fmt(b)})\n*{vi}*\n\n")
        for t, d, r in rows: f.write(f"- **{TN[r['ai']]}** ({fmt(t)}) [{gi(r)}]: {r['en']}  \n  _{r['vi']}_  \n" + (f"  Chữ phấn: `{r['phan']}`  \n" if r["phan"] else "") + f"  Biểu cảm: {r['bc']}  \n  Hình: {r['hinh']}\n")
D = Document(); s = D.sections[0]; s.orientation = WD_ORIENT.LANDSCAPE; s.page_width, s.page_height = Cm(29.7), Cm(21); s.left_margin = s.right_margin = Cm(1.5); s.top_margin = s.bottom_margin = Cm(1.4); st = D.styles["Normal"]; st.font.name = "Calibri"; st.font.size = Pt(10); st.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
def to(c, h): e = OxmlElement("w:shd"); e.set(qn("w:val"), "clear"); e.set(qn("w:color"), "auto"); e.set(qn("w:fill"), h); c._tc.get_or_add_tcPr().append(e)
def chu(c, t, b=False, i=False, mau=None, co=None, moi=False): p = c.add_paragraph() if moi else c.paragraphs[0]; p.paragraph_format.space_after = Pt(1); q = p.add_run(t); q.bold = b; q.italic = i; q.font.size = Pt(co) if co else None; q.font.color.rgb = RGBColor.from_string(mau) if mau else None
D.add_heading(TITLE, 0); D.add_paragraph(f"Kênh MINKU · Kịch bản bản 2 · dài {fmt(T)} (tính theo giọng thật) · {len(R)} dòng · {len(moi)} câu phải thu giọng mới (tô vàng, đã thu 30/12/2026)")
D.add_heading("Đã sửa gì so với bản 1", 1)
for a, b in SUA: p = D.add_paragraph(style="List Bullet"); p.add_run(a + ": ").bold = True; p.add_run(b)
D.add_heading("Mục lục", 1); tb = D.add_table(1, 4); tb.style = "Light Grid Accent 1"
for c, x in zip(tb.rows[0].cells, ("Chương", "Bắt đầu", "Dài", "Tên tiếng Việt")): chu(c, x, True)
for k, (en, vi, a, b, _) in enumerate(O):
    for c, x in zip(tb.add_row().cells, (f"{k}. {en}", fmt(a), f"{round(b - a)} giây", vi)): chu(c, x)
W = [Cm(1.6), Cm(2.2), Cm(8.2), Cm(6.6), Cm(8.0)]
for k, (en, vi, a, b, rows) in enumerate(O):
    D.add_heading(f"{k}. {en} · {vi} ({fmt(a)}–{fmt(b)})", 1); t2 = D.add_table(1, 5); t2.style = "Table Grid"; t2.autofit = False; [x.set(qn("w:w"), str(int(w.twips))) for x, w in zip(t2._tbl.tblGrid.findall(qn("w:gridCol")), W)]; h = t2.rows[0]; e = OxmlElement("w:tblHeader"); e.set(qn("w:val"), "true"); h._tr.get_or_add_trPr().append(e)
    for c, x, w in zip(h.cells, ("Giây", "Người nói", "Lời tiếng Anh", "Bản dịch", "Hình, biểu cảm, chữ phấn"), W): c.width = w; chu(c, x, True, mau="FFFFFF"); to(c, "2A1068")
    for t, d, r in rows:
        rw = t2.add_row(); e = OxmlElement("w:cantSplit"); e.set(qn("w:val"), "true"); rw._tr.get_or_add_trPr().append(e); C = rw.cells
        for c, w in zip(C, W): c.width = w
        chu(C[0], fmt(t)); chu(C[1], TN[r["ai"]], True); chu(C[1], gi(r), co=8, mau="8A8A8A", moi=True); L = r["en"].split(" / ")
        for i, x in enumerate(L): chu(C[2], x, co=10.5, moi=i > 0)
        for i, x in enumerate(r["vi"].split(" / ")): chu(C[3], x, i=True, moi=i > 0)
        chu(C[4], r["hinh"]); chu(C[4], "Biểu cảm: " + r["bc"], mau="6A4A8A", co=9, moi=True)
        if r["phan"]: chu(C[4], "Chữ phấn: " + r["phan"], True, mau="B0501A", co=9.5, moi=True)
        if gi(r) == "giọng mới": to(C[2], "FFF3C4")
D.save("KICH-BAN-CAI-BONG-BAN-2.docx"); print("dài", fmt(T), "| dòng", len(R), "| thu mới", len(moi))
