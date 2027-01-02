"""Đọc 81 beat trong BACKLASH-v8.1-FULL.md -> beats.json, hud_events.json; kiểm tra thời gian, bảng sức mạnh, độ dài lời."""
import re, json
S = open("BACKLASH-v8.1-FULL.md").read(); giay = lambda t: int(t[:2]) * 60 + int(t[3:5]); B = []
for l in S.split("\n"):
    m = re.match(r"\| ([HABGKLCSDJFE]\d\d) (\d\d:\d\d)–(\d\d:\d\d) \|(.*)\|\s*$", l)
    if not m: continue
    sp, en, vi, h = [x.strip() for x in m.group(4).split(" | ")]; a, b = giay(m.group(2)), giay(m.group(3))
    B.append(dict(id=m.group(1), a=a, b=b, f0=a * 24, f1=b * 24, speaker=[x.strip() for x in sp.split(" / ")], en=[x.strip().strip("*") for x in en.split(" / ")], vi=[x.strip() for x in vi.split(" / ")], visual=h))
loi = []
for p, q in zip(B, B[1:]):
    if p["b"] != q["a"]: loi.append(f"{p['id']}->{q['id']} hở {q['a'] - p['b']}s")
# bảng sức mạnh: (beat, cộng/trừ, lý do)
L = [("A01", 0, "nền", 3.0), ("A03", .6, "Chloe"), ("B06", .4, "Julian"), ("B06", .2, "Brock"), ("G01", 1.8, "nhân viên, đám đông (cảnh H01-H03)"), ("G02", .8, "Brock"), ("G03", .8, "Brock"), ("G03", -.4, "phản đòn"), ("G04", .4, "Brock"), ("G04", .4, "nhân viên"), ("G04", -.4, "phản đòn"), ("G06", 1.4, "đám đông"), ("G06", .5, "Julian"), ("K02", -.9, "rò"), ("K02", -1.6, "rò"), ("L02", -.5, "đánh ảo ảnh"), ("L03", -.5, "ảo ảnh"), ("L04", -.5, "cứu Chloe"), ("L05", -.5, "Brock đẩy"), ("C03", -.1, "rò"), ("S02", -.1, "đỡ"), ("S03", -.2, "bật lại"), ("S04", -.1, "né"), ("C04", -.1, "rò"), ("D02", 1.6, "Julian, Tech A"), ("D04", 4, "Arthur"), ("D05", 2, "Julian"), ("J02", 1, "Brock"), ("J03", 1, "Tech B"), ("J04", 1, "Julian"), ("J05", -1, "triệt nhau"), ("J06", -1, "phá khoá giáp"), ("J07", -1, "tắt vòng âm"), ("F01", -.5, "đỡ"), ("F02", -.5, "đỡ"), ("F03", -.5, "đỡ"), ("F05", .5, "Arthur"), ("F09", 3, "Arthur"), ("F11", 4, "Arthur"), ("F14", 7, "Arthur"), ("F15", -22, "xả một lần")]
KY = dict(A03=3.6, B06=4.2, G01=6.0, G02=6.8, G03=7.2, G04=7.6, G06=9.5, K02=7.0, L02=6.5, L03=6.0, L04=5.5, L05=5.0, C03=4.9, S02=4.8, S03=4.6, S04=4.5, C04=4.4, D02=6.0, D04=10, D05=12, J02=13, J03=14, J04=15, J05=14, J06=13, J07=12, F01=11.5, F02=11, F03=10.5, F05=11, F09=14, F11=18, F14=25, F15=3.0)
R = 3.0; H = []; T = {b["id"]: b for b in B}; cuoi = {}
for x in L: i, d, vs = x[:3]; r0 = R; R = round(R + d, 2); cuoi[i] = R; H.append(dict(id=i, t=T[i]["a"], delta=d, by=vs, raw0=r0, raw=R, P=min(R, 12.0), O=round(max(0, R - 12), 2)))
for k, v in KY.items():
    if abs(cuoi.get(k, -1) - v) > .01: loi.append(f"sức mạnh {k}: tính {cuoi.get(k)} khác kịch bản {v}")
json.dump(B, open("beats.json", "w"), ensure_ascii=False, indent=1); json.dump(H, open("hud_events.json", "w"), ensure_ascii=False, indent=1)
print(len(B), "beat, kết thúc", B[-1]["b"], "s; lỗi:", loi or "không")
n = 0
for b in B:
    w = sum(len(re.findall(r"[\w'’]+", e)) for e in b["en"]); n += len(" ".join(b["en"])); d = b["b"] - b["a"]; can = w / 2.55 + .35 * (len(b["en"]) - 1)
    if can > d - .6: print("chật lời", b["id"], f"{w} từ cần {can:.1f}s có {d}s")
print("tổng ký tự lời", n)
for b in B:
    if len(b["speaker"]) != len(b["en"]): print("lệch số người nói", b["id"], len(b["speaker"]), len(b["en"]))
