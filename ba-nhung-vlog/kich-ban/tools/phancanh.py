# Đợt 2: bảng phân cảnh 15 thông số từ kịch bản Đợt 1 (dot1.md) -> Excel + Word (chia đợt 20 cảnh).
import re, sys
from phancanh_data import PRE, XR, CH, S, CLIP

md = open("dot1.md", encoding="utf-8").read()
RATE = 0.28                 # giây mỗi chữ (~215 chữ/phút, nhịp kể chuyện hài)

def blocks():
    out = []
    for m in re.finditer(r"^### (.+?)\n(.*?)(?=^### |^## |\Z)", md, flags=re.S | re.M):
        title, body = m.group(1), m.group(2)
        f = {}
        for ln in body.splitlines():
            k = re.match(r"- \*\*(\[?[^\]*]+\]?):\*\* (.*)", ln)
            if k: f[k.group(1).strip("[]")] = k.group(2)
        out.append((title, f))
    return out

def quotes(s):
    q = re.findall(r'"([^"]+)"', s)
    return q

def markers(s):
    ms = re.findall(r"\[(NGẮT NGHỈ 1\.5 GIÂY|DỪNG NGHỈ 3 GIÂY[^\]]*)\]", s)
    pause = sum(1.5 if m.startswith("NGẮT") else 3.0 for m in ms)
    return ["[" + m + "]" for m in ms], pause

def clean(t):
    notes = re.findall(r"\[CẦN KIỂM[^\]]*\]", t)
    t = re.sub(r"\s*\[CẦN KIỂM[^\]]*\]", "", t)
    return t.strip(), notes

def sentences(t):
    return [x for x in re.split(r"(?<=[.!?…])\s+(?=[A-ZĐÀ-Ỹ\"'(])", t) if x.strip()]

def chunk(t, lo=18, hi=35):
    sents = []
    for s in sentences(t):
        w = s.split()
        if len(w) > hi:                      # câu quá dài: tách ở dấu phẩy
            part = []
            pieces = []
            for pc in re.split(r"(?<=[,;:])\s+", s):
                ww = pc.split()
                while len(ww) > hi:
                    pieces.append(" ".join(ww[:hi - 6])); ww = ww[hi - 6:]
                pieces.append(" ".join(ww))
            for piece in pieces:
                if part and len(" ".join(part + [piece]).split()) > hi:
                    sents.append(" ".join(part)); part = []
                part.append(piece)
            if part: sents.append(" ".join(part))
        else:
            sents.append(s)
    out, cur = [], []
    for s in sents:
        n = len(" ".join(cur).split())
        if cur and n + len(s.split()) > hi:
            out.append(" ".join(cur)); cur = []
        cur.append(s)
    if cur:
        if out and len(" ".join(cur).split()) < 10 and len((out[-1] + " " + " ".join(cur)).split()) <= hi:
            out[-1] += " " + " ".join(cur)
        else:
            out.append(" ".join(cur))
    i = 0                                   # gộp mẩu quá ngắn vào mẩu bên cạnh nếu vẫn vừa
    while i < len(out):
        if len(out[i].split()) < 18 and len(out) > 1:
            j = i - 1 if i > 0 and (i == len(out) - 1 or len(out[i - 1].split()) <= len(out[i + 1].split())) else i + 1
            if len((out[min(i, j)] + " " + out[max(i, j)]).split()) <= hi:
                a, b = min(i, j), max(i, j); out[a] = out[a] + " " + out[b]; del out[b]; i = 0; continue
        i += 1
    return out

ONO = re.compile(r"cốp|cạch|Cạch|bịch|Bịch|Xèo|xèo|xoẹt|Roẹt|rầm|Rầm|Hắt xì|cộp|co cứng|bay đẹp nhất|vào mắt|cắn một miếng to|chạy lên cổ")
rows = []

def add(**k): rows.append(k)

def stage_list(txt):
    return [x.strip() for x in txt.split("→")] if txt else []

def emotion(stage, default):
    m = re.findall(r"\(([^)]+)\)", stage)
    return m[-1] if m else default

for title, f in blocks():
    t = title
    if t.startswith("CẢNH MỞ"):
        q = " ".join(quotes(f["LỜI DẪN"])); mk, pause = markers(f["LỜI DẪN"])
        chunks = chunk(clean(q)[0])
        for i, c in enumerate(chunks):
            last = i == len(chunks) - 1
            clip = 1 if i == 0 else (2 if i == 1 else None)
            add(part="Mở đầu", text=c + (" " + " ".join(mk) if last else ""), pause=pause if last else 0,
                chars="Cả đội: Bà Nhung, Mít, Tèo, Tũn, Bưởi, bà Na, ông nhà, chú bảo vệ" if i else "Bà Nhung (lồng tiếng), montage 3 pha",
                action=["Montage 1 giây nhá 3 pha: ngón út, sợi măng rô, Tũn sắp hắt hơi", "Cả đội khởi động xếp hàng như đội tuyển, mỗi người vẫy/cúi chào kiểu riêng", "Bà Nhung cầm muôi gỗ như micro giới thiệu từng người", "Cả đội cùng rùng mình khi nghe 'thét không nổi'", "Bà Nhung giơ đèn pin X-Ray lên như kiếm"][min(i, 4)],
                face=["bí ẩn, hồi hộp", "hào hứng", "tự tin, nháy mắt", "rùng mình hài", "quyết tâm"][min(i, 4)],
                setting="Sân nhà Bà Nhung trang trí như sân vận động mini, băng rôn GIẢI VÔ ĐỊCH THỐN TẬN ÓC",
                visual="Băng rôn, cả đội xếp hàng, Mít cầm còi và thước đo độ thốn hình nhiệt kế",
                onscreen="GIẢI VÔ ĐỊCH THỐN TẬN ÓC" if i == 0 else ("15 CÚ ĐAU – 4 HIỆP – 8 VẬN ĐỘNG VIÊN" if last else "Tên từng vận động viên bật lên (NhanDan)"),
                sfx="Còi khai mạc, whoosh, pháo giấy; nhạc thể thao sôi động" if i else "Impact + bass ở mỗi pha nhá; nhạc bí ẩn nhẹ",
                trans="Montage cắt nhanh, impact frame 1 frame mỗi pha" if i == 0 else ("Whip pan lướt qua từng vận động viên, low-angle" if i < 3 else "Crash zoom vào cặp kính Bà Nhung, pháo giấy"),
                img=f"{PRE}, a backyard decorated like a mini stadium with a banner, " + ("a montage of three teaser moments" if i == 0 else f"the whole team in a row warming up like a sports team: {CH['Tèo']}, {CH['Tũn']}, {CH['Bưởi']}, {CH['Bà Na']}, {CH['Mít']}, {CH['Ông nhà']}, {CH['Chú bảo vệ']}, {CH['Bà Nhung']} holding a wooden ladle like a microphone, dynamic low-angle shot, confetti") + ", 16:9",
                clip=clip)
        continue
    if t.startswith("Mở hiệp"):
        q = " ".join(quotes(f["LỜI DẪN"])); chu = f.get("CHỮ TRÊN MÀN HÌNH", "")
        for i, c in enumerate(chunk(clean(q)[0])):
            add(part=t, text=c, pause=0, chars="Bà Nhung", action="Bà Nhung bật đèn pin X-Ray, chỉ vào tấm bảng tên hiệp", face="nghiêm túc pha tinh nghịch",
                setting="Sân vận động mini, bảng tên hiệp đấu", visual="Thẻ tiêu đề hiệp đấu do code vẽ, đèn pin X-Ray quét qua chữ",
                onscreen=chu, sfx="Còi Mít mở hiệp, whoosh chữ", trans="Thẻ tiêu đề trượt vào, whip pan",
                img=f"{PRE}, {CH['Bà Nhung']} pointing a glowing X-ray flashlight at a big title card in a mini stadium backyard, medium shot, 16:9", clip=None)
        continue
    m = re.match(r"TÌNH HUỐNG (\d+) – (.+?) \(", t)
    if m:
        n = int(m.group(1)); ath, set_vi, set_en, act, react, close, xray, tip_en, tip_vi, clips = S[n]
        stages = stage_list(f.get("CẢM XÚC & CHUYỂN ĐỘNG", ""))
        hinh = f.get("HÌNH ẢNH", "").split(";")
        hinh = [h.strip() for h in hinh]
        _h = f.get("HÌNH ẢNH", ""); xr_vi = _h[_h.find("X-Ray"):] if "X-Ray" in _h else hinh[-1]
        close_vi = next((h for h in hinh if "cận" in h.lower()), hinh[0])
        chu = [x.strip(' "“”.') for x in f.get("CHỮ TRÊN MÀN HÌNH", "").split("·")]
        effects = f.get("HIỆU ỨNG & CLIP AI", "").split("[CLIP AI")[0].strip()
        segs = []
        for key, beat in [("LỜI DẪN – PHA ĐAU", "pain"), ("THOẠI", "dialog"), ("LỜI DẪN – SOI X-RAY", "xray"), ("MẸO Y KHOA", "tip"), ("CÂU CHỐT", "punch")]:
            if key not in f: continue
            raw = f[key]; mk, pause = markers(raw)
            if beat == "dialog":
                lines = [x.strip() for x in raw.split(" / ")]
                for ln in lines:
                    who = re.match(r"([^(:\"]+)", ln).group(1).strip()
                    segs.append((beat, ln, [], 0, who, []))
                continue
            txt, notes = clean(" ".join(quotes(raw)))
            cs = chunk(txt)
            for i, c in enumerate(cs):
                last = i == len(cs) - 1
                segs.append((beat, c, mk if last else [], pause if last else 0, None, notes if i == 0 else []))
        pain_idx = [i for i, s in enumerate(segs) if s[0] == "pain"]
        impact = next((i for i in pain_idx if ONO.search(segs[i][1])), pain_idx[-1])
        xray_idx = [i for i, s in enumerate(segs) if s[0] == "xray"]
        for i, (beat, text, mk, pause, who, notes) in enumerate(segs):
            k = pain_idx.index(i) if beat == "pain" else 0
            note = (" · Ghi chú: " + " ".join(notes)) if notes else ""
            clip = None
            if beat == "pain" and i == impact and clips: clip = clips[0]
            if len(clips) > 1 and beat == "punch": clip = clips[1]
            if n == 1 and xray_idx and i == xray_idx[0]: clip = 20
            if beat == "pain":
                st = stages[min(round(k * (len(stages) - 1) / max(1, len(pain_idx) - 1)), len(stages) - 1)] if stages else ""
                is_imp = i == impact
                add(part=f"TH{n}", text=text, pause=pause, chars=ath, action=st, face=emotion(st, "thong thả, tự tin (trước cú đau)" if k == 0 and i != impact else "thốn tận óc, phóng đại"),
                    setting=set_vi, visual=("Cận cảnh 2D: " + close_vi) if is_imp else ("Toàn cảnh: " + hinh[0]),
                    onscreen=("THẺ CƠN ĐAU – " + f.get("Thẻ Cơn Đau", "")) if k == 0 else (f"Thước đo độ thốn vọt lên" if is_imp else ""),
                    sfx=(effects if is_imp else "Nhạc nhịp nhanh; Foley bước chân, động tác (không để lặng)"),
                    trans=(("Whip pan theo vật gây đau → cắt sang mặt, slow motion nhẹ (KHÔNG impact frame ở tình huống này)" if n in (5, 10, 15) else "Extreme close-up → impact frame 1–2 frame + rung 3 frame → crash zoom vào mặt") if is_imp else ("Whip pan vào cảnh, low-angle giới thiệu vận động viên" if k == 0 else "Dutch angle 15°, theo chuyển động")),
                    img=f"{PRE}, {set_en}, {CH[ath]} " + (f"{react}, {close}, extreme close-up then crash zoom, speed lines, camera shake" if is_imp else (f"{act}, wide shot, dynamic low-angle shot, 2.5D parallax" if k == 0 else f"{react}, medium shot, dutch angle 15 degrees")) + ", 16:9",
                    clip=clip)
            elif beat == "dialog":
                spk = who if who in CH else ("Bà Nhung" if "Bà Nhung" in who else ath)
                add(part=f"TH{n}", text=text, pause=0, chars=f"{spk} (nói), {ath}" if spk != ath else ath, action=f"{spk} nói thoại, cử chỉ theo lời", face=emotion(text, "biểu cảm theo câu thoại"),
                    setting=set_vi, visual="Trung cảnh nhân vật nói, miệng nhép theo giọng riêng", onscreen="", sfx="Giọng riêng của nhân vật; tiếng động nhỏ theo cử chỉ",
                    trans="Cắt thẳng, over-the-shoulder", img=f"{PRE}, {set_en}, {CH.get(spk, CH[ath])} talking, expressive face, medium over-the-shoulder shot, 16:9", clip=None)
            elif beat == "xray":
                j = xray_idx.index(i)
                add(part=f"TH{n}", text=text, pause=pause, chars=f"Bà Nhung (cầm đèn X-Ray), {ath}" if ath != "Bà Nhung" else "Bà Nhung (cầm đèn X-Ray)",
                    action="Bà Nhung soi đèn pin X-Ray, chỉ muôi gỗ vào sơ đồ, giải thích chậm rãi", face="chăm chú, hiền, gật gù",
                    setting=set_vi + " (lớp X-Ray)", visual=xr_vi + note, onscreen=" · ".join(chu[:-1]) if chu else "",
                    sfx=("Tiếng 'vèo' quét X-Ray; nhạc hạ nhẹ, trầm" if j == 0 else "Nhạc nhẹ, 'bíp' khi nhãn thuật ngữ bật lên"),
                    trans=("Chuyển X-Ray: đường quét sáng lướt ngang (CLIP AI #20 dùng chung)" if j == 0 else "Push-in chậm theo đường dây thần kinh phát sáng"),
                    img=f"{PRE}, {CH['Bà Nhung']} holding a glowing X-ray flashlight" + (f" beside {CH[ath]}" if ath != "Bà Nhung" else "") + f", {xray}, {XR}, 16:9", clip=clip)
            elif beat == "tip":
                add(part=f"TH{n}", text=text, pause=pause, chars=f"Bà Nhung, {ath}" if ath != "Bà Nhung" else "Bà Nhung, Mít",
                    action="Thị phạm cách xử lý: " + tip_vi, face="tươi tỉnh, yên tâm", setting=set_vi, visual="Minh hoạ mẹo: " + tip_vi + note,
                    onscreen=chu[-1] if chu else "", sfx="Pop khi chữ mẹo bật; nhạc ấm", trans="Cắt thẳng về cảnh thật, trung cảnh",
                    img=f"{PRE}, {set_en}, {tip_en}, warm light, medium shot, 16:9", clip=None)
            else:
                add(part=f"TH{n}", text=text + (" " + " ".join(mk) if mk else ""), pause=pause, chars=(f"{ath}, Bà Nhung, Mít" if ath not in ("Bà Nhung", "Mít") else "Bà Nhung, Mít"),
                    action="Vận động viên cười ngượng, Mít giơ thước đo độ thốn, Bà Nhung cười", face="cười tươi, tự trào",
                    setting=set_vi, visual="Trung cảnh cả nhóm, thước đo độ thốn hình nhiệt kế", onscreen="",
                    sfx="Tiếng cười, nhạc vui trở lại" + (" · giữ nhạc nền nhỏ trong lúc nghỉ" if pause else ""),
                    trans="Crash zoom nhẹ vào mặt vận động viên → whip pan sang phần tiếp theo",
                    img=f"{PRE}, {set_en}, {CH[ath]} grinning sheepishly while {CH['Mít']} raises a thermometer-shaped pain meter and {CH['Bà Nhung']} laughs, medium shot, 16:9", clip=clip)
        continue
    if t.startswith("Bảng xếp hạng"):
        q = " ".join(quotes(f["LỜI DẪN"]))
        cs = chunk(clean(q)[0])
        for i, c in enumerate(cs):
            clip = 18 if "Huy chương vàng" in c else (19 if i == len(cs) - 1 else None)
            add(part="Kết", text=c, pause=0, chars="Cả đội, Mít công bố, Bà Nhung dẫn", action=["Mít đọc kết quả, cả đội nín thở", "Ông nhà nhận huy chương vàng, vừa ngượng vừa tự hào", "Trao danh hiệu vui cho từng người", "Bà Nhung nghiêm lại dặn dò, đếm ngón tay", "Bà Nhung hỏi khán giả, chỉ tay ra màn hình", "Cả đội vẫy tay, nhảy cẫng"][min(i, 5)],
                face=["hồi hộp", "ngượng, tự hào", "vui", "hiền, nghiêm túc", "tinh nghịch", "vui mừng"][min(i, 5)],
                setting="Sân nhà sân vận động mini, bục trao giải", visual="Bảng xếp hạng độ thốn do code vẽ, mỗi người mang dấu ấn của mình (băng, đệm, mũ, còi)",
                onscreen=["BẢNG XẾP HẠNG ĐỘ THỐN", "HUY CHƯƠNG VÀNG: ÔNG NHÀ", "Danh hiệu từng người", "Mẹo tổng hợp", "Bạn đã dính mấy cú? Bình luận 1–15", "BÀ NHUNG VLOG – TÒ MÒ MỘT CHÚT, KHÁM PHÁ CẢ THẾ GIỚI!"][min(i, 5)],
                sfx="ChuoiSo nhảy điểm, kèn hài, pháo giấy; nhạc kết ấm", trans="Low-angle bục trao giải, crash zoom vào huy chương" if clip == 18 else "Cắt thẳng, pháo giấy",
                img=f"{PRE}, a backyard mini stadium with an award podium and a ranking board, the whole team: {CH['Ông nhà']} wearing a gold medal, {CH['Mít']} announcing, {CH['Bà Nhung']}, dynamic low-angle shot, glowing confetti, 16:9", clip=clip)
        for ln in [x.strip() for x in f["THOẠI"].split(" / ")]:
            add(part="Kết", text=ln, pause=0, chars="Ông nhà, cả đội", action="Ông nhà ôm quả bóng nói, cả đội đồng thanh", face="vui", setting="Sân nhà, bục trao giải",
                visual="Trung cảnh ông nhà, rồi toàn cảnh cả đội", onscreen="", sfx="Tiếng cười, pháo giấy", trans="Cắt thẳng",
                img=f"{PRE}, {CH['Ông nhà']} wearing a gold medal hugging a football, the team cheering behind, 16:9", clip=None)

# thời lượng, mốc giờ
def fmt(s):
    s = round(s); return f"{s // 60:02d}:{s % 60:02d}"
tcur = 0.0
for i, r in enumerate(rows, 1):
    w = len(re.sub(r"\[[^\]]*\]", "", r["text"]).split())
    dur = max(6.0 if not r["action"].endswith("nói thoại, cử chỉ theo lời") else 3.5, round(w * RATE, 1)) + r["pause"]
    dur = round(dur * 2) / 2
    r.update(code=f"C{i:03d}", start=fmt(tcur), end=fmt(tcur + dur), dur=f"{dur:.1f}s"); tcur += dur
    if r["clip"]:
        r["vid"] = f"[CLIP AI #{r['clip']}] {CLIP[r['clip']]}, 6 seconds"
    else:
        r["vid"] = "Không dùng clip AI – ảnh tĩnh + chuyển động dựng: " + ("nhân vật thở, chớp mắt, miệng nhép; camera push-in chậm" if "X-Ray" not in r["chars"] else "đường thần kinh phát sáng chạy theo lời giải thích, glow nhấp nháy, push-in chậm")
TOTAL = tcur
print(len(rows), "cảnh", fmt(TOTAL))

COLS = ["Mã cảnh", "Bắt đầu", "Kết thúc", "Thời lượng", "Lời thoại", "Nhân vật xuất hiện", "Hành động hài hước", "Biểu cảm phóng đại",
        "Bối cảnh", "Mô tả hình ảnh / cận cảnh 2D / X-Ray", "Chữ trên màn hình", "SFX & nhạc nền", "Chuyển cảnh & camera", "Prompt ảnh AI (EN)", "Prompt video AI (EN)"]
KEYS = ["code", "start", "end", "dur", "text", "chars", "action", "face", "setting", "visual", "onscreen", "sfx", "trans", "img", "vid"]

# ---------- Excel ----------
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
wb = Workbook(); ws = wb.active; ws.title = "Phân cảnh"
ws.append(["Phần"] + COLS)
for r in rows: ws.append([r["part"]] + [r[k] for k in KEYS])
widths = [9, 8, 8, 8, 9, 50, 22, 30, 22, 26, 40, 30, 32, 34, 70, 60]
for i, w in enumerate(widths, 1):
    ws.column_dimensions[ws.cell(1, i).column_letter].width = w
for c in ws[1]:
    c.font = Font(bold=True); c.fill = PatternFill("solid", fgColor="F2D48A"); c.alignment = Alignment(wrap_text=True, vertical="top")
for row in ws.iter_rows(min_row=2):
    for c in row: c.alignment = Alignment(wrap_text=True, vertical="top")
ws.freeze_panes = "C2"
wb.save("15 CÚ ĐAU THỐN TẬN ÓC - ĐỢT 2 - PHÂN CẢNH.xlsx")

# ---------- Word: mỗi cảnh một khối, chia đợt 20 cảnh ----------
import docx
from docx.shared import Pt, Cm
from docx.enum.section import WD_ORIENT
d = docx.Document()
st = d.styles["Normal"]; st.font.name = "Arial"; st.font.size = Pt(9)
sec = d.sections[0]; sec.orientation = WD_ORIENT.LANDSCAPE
sec.page_width, sec.page_height = sec.page_height, sec.page_width
for s in d.sections: s.left_margin = s.right_margin = s.top_margin = s.bottom_margin = Cm(1.5)
def para(text, size=9, bold=False):
    p = d.add_paragraph(); r = p.add_run(text); r.bold = bold; r.font.size = Pt(size); return p
para("15 CÚ ĐAU \"THỐN TẬN ÓC\" – ĐỢT 2: BẢNG PHÂN CẢNH CHI TIẾT (15 THÔNG SỐ)", 15, True)
para(f"Tổng: {len(rows)} cảnh, khoảng {fmt(TOTAL)} (tính theo tốc độ đọc khoảng 215 chữ/phút, cộng các ký hiệu ngắt nghỉ; mỗi cảnh 6–10 giây, riêng câu thoại ngắn 3,5–6 giây). 20 clip AI đánh dấu [CLIP AI #n]; các cảnh khác dùng ảnh tĩnh + chuyển động dựng. Bản Excel đi kèm có cùng nội dung để lọc, sắp xếp, sửa nhanh.", 10)
para("Lưu ý: ông nhà và chú bảo vệ cần khoá mẫu trước khi tạo ảnh; mọi prompt đã có \"same face as NHANVAT.png, bright cheerful colors\". Tình huống 5 không cận vùng kín. Mục [CẦN KIỂM] ghi ở cột hình ảnh, không đọc số khi chưa kiểm.", 10)
for b in range(0, len(rows), 20):
    grp = rows[b:b + 20]
    para(f"ĐỢT 2.{b // 20 + 1}: {grp[0]['code']}–{grp[-1]['code']} ({grp[0]['start']}–{grp[-1]['end']})", 13, True)
    for r in grp:
        L = [("Mã cảnh / thời gian", f"{r['code']} · {r['start']}–{r['end']} · {r['dur']} · {r['part']}", "Nhân vật", r["chars"]),
             ("Lời thoại", r["text"], None, None),
             ("Hành động hài", r["action"], "Biểu cảm", r["face"]),
             ("Bối cảnh", r["setting"], "Chữ trên màn hình", r["onscreen"]),
             ("Hình ảnh / cận cảnh / X-Ray", r["visual"], None, None),
             ("SFX & nhạc", r["sfx"], "Chuyển cảnh & camera", r["trans"]),
             ("Prompt ảnh AI (EN)", r["img"], None, None),
             ("Prompt video AI (EN)", r["vid"], None, None)]
        t = d.add_table(rows=len(L), cols=4); t.style = "Table Grid"
        for ri, (l1, v1, l2, v2) in enumerate(L):
            cs = t.rows[ri].cells
            if l2 is None:
                cs[1].merge(cs[3])
            def put(c, txt, bold=False, size=8.5):
                c.text = ""; rr = c.paragraphs[0].add_run(txt or ""); rr.bold = bold; rr.font.size = Pt(size)
            put(t.cell(ri, 0), l1, True, 8); put(t.cell(ri, 1), v1, l1 == "Lời thoại")
            if l2 is not None:
                put(t.cell(ri, 2), l2, True, 8); put(t.cell(ri, 3), v2)
        for rw in t.rows:
            for c, w in zip(rw.cells, [3.2, 9.8, 3.2, 9.8]): c.width = Cm(w)
        d.add_paragraph()
d.save("15 CÚ ĐAU THỐN TẬN ÓC - ĐỢT 2 - PHÂN CẢNH.docx")
print("ok")
