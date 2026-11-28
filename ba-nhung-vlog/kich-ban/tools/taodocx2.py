# Markdown đơn giản -> docx (Arial): #, ##, ###, "- ", **đậm**, bảng "|a|b|" (dòng đầu là tiêu đề).
import re, sys
import docx
from docx.shared import Pt, Cm, RGBColor
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

src, dst = sys.argv[1], sys.argv[2]
d = docx.Document()
st = d.styles["Normal"]; st.font.name = "Arial"; st.font.size = Pt(12)
st.element.rPr.rFonts.set(qn("w:eastAsia"), "Arial")
for s in d.sections:
    s.left_margin = s.right_margin = Cm(2); s.top_margin = s.bottom_margin = Cm(2)

def runs(p, text, size=12, bold=False):
    for part in re.split(r"(\*\*.+?\*\*)", text):
        if not part: continue
        b = part.startswith("**") and part.endswith("**")
        r = p.add_run(part[2:-2] if b else part); r.bold = bold or b; r.font.size = Pt(size); r.font.name = "Arial"

def shade(cell, color):
    tcPr = cell._tc.get_or_add_tcPr(); sh = OxmlElement("w:shd")
    sh.set(qn("w:val"), "clear"); sh.set(qn("w:color"), "auto"); sh.set(qn("w:fill"), color); tcPr.append(sh)

lines = open(src, encoding="utf-8").read().replace("`", "").splitlines()
i = 0
while i < len(lines):
    ln = lines[i]
    if ln.startswith("|"):
        rows = []
        while i < len(lines) and lines[i].startswith("|"):
            rows.append([c.strip() for c in lines[i].strip("|").split("|")]); i += 1
        t = d.add_table(rows=len(rows), cols=len(rows[0])); t.style = "Table Grid"
        for r, row in enumerate(rows):
            for c, val in enumerate(row):
                cell = t.cell(r, c); cell.text = ""
                runs(cell.paragraphs[0], val, size=10, bold=(r == 0))
                if r == 0: shade(cell, "F2D48A")
        W = {5: [3.2, 2.4, 1.6, 5.0, 4.8], }.get(len(rows[0]))
        if rows[0][0] == "#": W = [0.8, 3.0, 5.2, 4.2, 3.8]
        if W:
            for r in t.rows:
                for c, w in zip(r.cells, W): c.width = Cm(w)
        d.add_paragraph()
        continue
    if not ln.strip():
        i += 1; continue
    if ln.startswith("# "):
        p = d.add_paragraph(); runs(p, ln[2:], 16, True)
    elif ln.startswith("## "):
        p = d.add_paragraph(); p.paragraph_format.space_before = Pt(12); runs(p, ln[3:], 14, True)
    elif ln.startswith("### "):
        p = d.add_paragraph(); p.paragraph_format.space_before = Pt(6); runs(p, ln[4:], 12, True)
    elif ln.startswith("- "):
        p = d.add_paragraph(); p.paragraph_format.left_indent = Cm(0.6); runs(p, "• " + ln[2:])
    else:
        p = d.add_paragraph(); runs(p, ln)
    i += 1
d.save(dst)
print("ok", dst)
