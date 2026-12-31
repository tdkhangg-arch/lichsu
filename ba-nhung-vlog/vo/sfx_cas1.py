# Tiếng cho trận cuối phần 1 (Shadow-Cas1, 76 s) -> out/sfx_cas1.wav. Mốc đòn đọc thẳng từ TranCas1.tsx để luôn khớp hình.
import os, re, json; os.environ["DAI"] = "76.9"
from tiengkit import *
src = open("src/TranCas1.tsx").read(); A1, A2, G = "../../whatif/01-shadow/build/audio/", "../../whatif/01-shadow/build/audio2/", "giong/cas-"
def beats(ten): return [(float(t), a, r, d) for t, a, r, d in re.findall(r'\{ t: ([\d.]+), ai: "(\w)", ra: "(\w+)", do: "(\w+)"', re.search(ten + r"(?:: Beat\[\])? = \[(.*?)\]", src, re.S).group(1))]
def chuong(t, f, g, d=1.4, pan=0, v=.6): n = int(d * SR); x = np.arange(n) / SR; y = sum(a * np.sin(2 * np.pi * f * r * x + r) * np.exp(-x * k / d) for r, a, k in ((1, 1, 4.5), (2.0, .5, 6), (3.01, .3, 8), (5.4, .15, 12))); y *= np.minimum(1, x / .003); dat(t, y * .15, g, pan, "fx", v)
def nang(t0, t1, g, f=220, pan=0):                            # tiếng ngân của ánh sáng: hợp âm lấp lánh
    n = int((t1 - t0) * SR); x = np.arange(n) / SR; y = sum(np.sin(2 * np.pi * f * r * x * (1 + .002 * np.sin(5 * x + i))) * (.5 + .5 * np.sin(2 * np.pi * (3 + i) * x + i)) for i, r in enumerate((1, 1.5, 2, 3, 4.02, 6))); y *= np.minimum(1, x / .25) * np.minimum(1, (n / SR - x) / .2); dat(t0, y * .035, g, pan, "fx", .7)
def thep(t, g=0, pan=0, p=1.0): n = int(1.0 * SR); x = np.arange(n) / SR; y = sum(a * np.sin(2 * np.pi * f * p * x + i) * np.exp(-x * k) for i, (f, a, k) in enumerate(((1780, 1, 6), (2810, .7, 9), (4390, .5, 13), (6900, .3, 20)))); y *= np.minimum(1, x / .001); dat(t, y * .13, g, pan, "fx", .5)
VUNG = {"damF": .95, "damB": 1.0, "moc": .85, "len": .75, "da": .7, "goi": .9, "cui": 1.0, "quet": .65, "xoay": .6, "bo": .6}
def danh(L, kiem=()):
    for i, (t, a, r, d) in enumerate(L):
        p = -.15 if a == "C" else .15; P(t - .06, "vung" + str(1 + i % 4), -5 if d in ("trung", "bung", "do") else -2, p, VUNG[r] * 1.25, .3, dai=.35); a == "C" and chuong(t - .03, 1200 + 90 * (i % 5), -17, .5, p)
        if i in kiem: P(t - .05, "ao3", -4, p, .7); thep(t - .02, -11, p, .7); continue
        if d == "trung": P(t, "dam" + str(1 + i % 4), 1, p, 1.0 + .05 * (i % 3), .4); P(t, "dam3", -4, p, .7, dai=.3); tram(t, -7, 62, .5)
        elif d == "bung": P(t, "dam3", 1, p, .75, .4); P(t, "bung2", -4, p, .8, dai=.4); tram(t, -6, 54, .6)
        elif d == "do": P(t, "namtay" + str(1 + i % 2), 0, p, .85, .35); P(t, "dam" + str(1 + (i + 1) % 4), -8, p, 1.4, dai=.2)
        else: P(t + .03, "ao" + str(1 + i % 3), -6, -p, 1.3, dai=.3)
        r in ("quet", "da", "xoay") and P(t + .22, "buoc1", -11, p, dai=.2)
# --- 1. bậc nắng, vòng phép
nen("damdong1", 0, 9.4, -20, .7, 2000, ra=.4); nang(0, 6.0, -6, 196); nen("hangtinh1", 0, 9.5, -19, .7, vao=.8, ra=.4)
for i in range(9): t = .45 + 5.4 * i / 9; chuong(t + .1, 523 * 2 ** ((0, 2, 4, 7, 9, 12, 14, 16, 19)[8 - i] / 12), -7, 1.6, -.4 + .04 * i)
for i in range(5): t = .95 + .95 * i; P(t, "cay2", -8, -.3, 1.5, .8, dai=.12); P(t, "dam4", -14, -.3, 2.2, .8, dai=.08)
for i in range(12): P(6.0 + .08 * i, "ao" + str(1 + i % 3), -13, -.3 + .05 * i, 1.6, dai=.2); chuong(6.05 + .08 * i, 392 * 2 ** ((i * 5 % 12) / 12), -10, 1.8, -.3 + .05 * i)
nang(6.0, 9.6, -4, 147); day(0, 5.8, (-14, -7, -2), -12, 1, .4); day(5.8, 8.9, (-17, -10, -5, 2), -10, .5, .1); ken(6.0, -17, -6)
# --- 2. ảo ảnh
P(9.0, "batnhay1", -1, .3, .9); P(9.05, "vung1", 0, .2, .7); P(9.1, "gioroi1", -5, .3, 1.4, va=False, dai=.5, vao=.05, ra=.05, pan2=-.2); LANG.append((AO := 9.6, 9.62)) if False else None
P(9.6, "kinh1", -2, -.1, 1.3, .7); [chuong(9.6 + .02 * i, 880 * 2 ** (i * 3 / 12), -6, 1.8, -.2) for i in range(6)]; P(9.65, "ao1", -4, -.1, 1.2); tram(9.6, -10, 70, .5); chuong(11.1, 1568, -7, 1.6, -.5); P(11.05, "vung4", -9, -.5, 1.8, dai=.3)
# --- 3. mười hai đòn
LANG.append((13.0, 13.2)); CD = [13.3 + .24 * i + (.05 if i > 2 else 0) for i in range(12)]
for i, t in enumerate(CD): q = (-.5, .5, -.5, .5, .4, -.5, -.4, .5, -.5, .5, .3, -.5)[i]; P(t - .08, "vung" + str(1 + i % 4), -3, q, 1.7, .4, dai=.2); chuong(t - .04, 1318 * 2 ** ((i % 5) / 12), -10, .5, q); (P(t, "namtay" + str(1 + i % 2), 2, q, .8) if i < 3 else (P(t, "dam" + str(1 + i % 4), 1, q, .95), P(t, "dam3", -5, q, .7, dai=.3))); tram(t, -7, 58, .4)
dap(13.25, 16.1, 172, -2, -7, True); P(16.35, "gioroi1", -7, -.2, .7, va=False, dai=1.0, vao=.8, ra=.03); LANG.append((17.32, 17.395))
lon(17.4, [("dam1", 3, .55), ("no2", 1, .6), ("bung2", 0, .6)], 5, 38, 2.6); P(17.45, "gioroi1", -8, 0, .4, .8, va=False, dai=2.0, vao=.1, ra=.6); nang(17.45, 19.3, -8, 98); day(17.5, 19.6, (-19, -12), -12, .3, .1)
P(19.5, "vung1", 1, 0, .6); P(19.52, "gioroi1", -1, 0, 1.3, tu=.6, dai=.38, vao=.05, ra=.02, va=False, pan2=.5); LANG.append((19.85, 19.895)); lon(19.9, [("tuong1", 3, .7), ("sapnha1", 1, .85), ("no1", 0, .7)], 6, 36, 2.6, .4); ken(19.92, -21, -3)
for i, t in enumerate((21.62, 21.98, 22.34)): lon(t, [("tuong" + str(1 + i), 1, .75), ("sapnha" + str(1 + i % 2), -2, 1.05), ("kinh" + str(1 + i % 2), -7, .9)], 2, 42, 1.4, -.5 + .35 * i)
P(21.4, "gioroi1", -3, -.6, 1.2, va=False, dai=1.2, vao=.05, ra=.1, pan2=.2); lon(22.62, [("dapdat4", 2, .6), ("no3", -1, .7)], 5, 38, 2.0); nen("runso1", 22.65, 23.75, -4, .65, bus="fx", vao=.05, ra=.4); [P(22.65 + .085 * i, "da" + str(1 + i % 3), -5 - .4 * i, .1, .75, dai=.45) for i in range(12)]; P(23.9, "soi1", -12, .1); P(24.2, "soi2", -16, .3)
# --- 4. đứng dậy
nen("gioroi2", 23.8, 30.2, -23, .55, 900); P(25.2, "da2", -14, .2, .8, dai=.4); P(26.1, "da1", -14, .2, .9, dai=.4); P(27.0, "ao2", -13, .2, 1.1, dai=.3); day(24.6, 30.3, (-19, -12, -7), -14, 2, .3); [trong(t, -12 + i, 1) for i, t in enumerate((26.4, 27.2, 28.0, 28.6, 29.2, 29.8, 30.1))]; nang(27.4, 28.7, -8, 294); lon(28.5, [("tiepdat1", -4, .8)], -8, 60, .6, -.2); chuong(28.52, 784, -8, 1.8, -.2); P(29.35, "ao1", -13, -.2, 1.3, dai=.2)
# --- 5. bến cảng: ảo ảnh và gai bóng, mưa đĩa, tay bóng, mỏ neo, va trên không
[(P(30.45 + .05 * i, "ao" + str(1 + i % 3), -9, .6 * (-1) ** i, 1.5, dai=.2), chuong(30.47 + .05 * i, 784 * 2 ** (i * 2 / 12), -10, .9, .6 * (-1) ** i)) for i in range(6)]; nang(30.8, 31.2, -6, 330); P(30.75, "muc1", -5, 0, .7); LANG.append((31.16, 31.215)); lon(31.22, [("bung2", 2, .7), ("dungnham1", -3, .9)], 2, 40, 1.6); P(31.22, "bongluot1", 0, 0, 1.0); [(P(31.25 + .02 * i, "kinh" + str(1 + i % 2), -5, .6 * (-1) ** i, 1.1 + .06 * i), chuong(31.26 + .03 * i, 1318 * 2 ** (i * 2 / 12), -11, 1.2)) for i in range(6)]
[P(31.8 + .093 * i, "buoc" + str(1 + i % 2), -7, .3 - .04 * i, 1.4, dai=.15) for i in range(17)]; [(P(32.0 + .17 * i - .28, "ao3", -5, .3 - .1 * i, 1.7, dai=.3), lon(32.0 + .17 * i, [("no3", -4, 1.2)], -5, 60, .8, .3 - .1 * i), thep(32.0 + .17 * i, -13, .3 - .1 * i, 1.2)) for i in range(7)]; P(32.55, "tuong2", -5, -.2, 1.0); P(32.7, "keo2", -7, -.3, .5, va=False, dai=.8)
P(33.4, "muc2", -2, -.2, .7); P(33.62, "bongluot2", 0, -.2, .7); P(33.75, "batnhay1", 0, -.1, .7); P(33.8, "gioroi1", -7, 0, 1.2, va=False, dai=.6, vao=.05, ra=.05); P(34.42, "ao1", -3, .1, 1.3); P(34.44, "da2", -6, .1, .8); lon(34.78, [("dam1", 1, .75), ("dam3", 0, .7)], 0, 50, 1.0); chuong(34.6, 1568, -9, .8); P(34.85, "gioroi1", -8, .2, 1.4, va=False, dai=.5, vao=.03, ra=.05); lon(35.4, [("tiepdat1", 0, .8), ("dapdat3", -4, .9)], -3, 56, .8, .3)
P(35.75, "keo1", -5, .2, .6, va=False, dai=.7); [P(35.8 + .07 * i, "cay2", -9, .3, .7, .8, dai=.1) for i in range(8)]; [P(t, "vung" + str(1 + i % 3), 0, p, .5, .3) for i, (t, p) in enumerate(((35.9, .4), (36.1, -.4), (36.25, .3)))]; lon(36.38, [("thet2", 2, .6), ("no1", 0, .8), ("tuong1", -2, .8)], 4, 38, 2.0, -.2); thep(36.38, 2, -.2, .45); nen("runso1", 36.4, 37.0, -8, .9, bus="fx", vao=.03, ra=.3)
P(37.3, "batnhay1", 0, .3, .8); P(37.32, "gioroi1", -2, 0, 1.2, va=False, dai=.5, vao=.35, ra=.02); LANG.append((37.76, 37.81)); lon(37.82, [("dam1", 3, .6), ("no1", 2, .75), ("bung2", 1, .6)], 5, 36, 2.4); ken(37.84, -14, -4); [P(38.82, "tiepdat1", -4, p, .8) for p in (-.5, .5)]; nen("runso1", 38.82, 39.2, -13, .9, bus="fx", vao=.03, ra=.2); dap(30.2, 39.1, 160, 1, -6, True)
# --- 6. kiếm nắng
nang(39.7, 42.3, 0, 262); P(39.8, "gioroi1", -6, -.1, .8, va=False, dai=1.9, vao=1.4, ra=.15); [chuong(39.85 + .16 * i, 523 * 2 ** ((0, 4, 7, 11, 12, 16, 19, 23, 24, 28)[i] / 12), -7, 1.5, -.1) for i in range(10)]; thep(41.4, 1, -.1, .9); lon(41.4, [("no2", -4, 1.1)], -2, 56, 1.0); P(41.65, "vung1", -1, -.1, .7); day(39.5, 42.6, (-13, -6, -1), -11, 1.4, .3)
# --- 6b. kiếm khí, tháp chuông, cái bóng cháy
[(P(t - .07, "vung4", -1, -.3, .7, .4), thep(t, -6, -.3, .9 + .1 * i), P(t + .02, "gioroi1", -6, -.3, 1.7, va=False, dai=.45, vao=.02, ra=.1, pan2=.5)) for i, t in enumerate((42.15, 42.75, 43.45))]; P(42.4, "batnhay1", -4, .3, 1.0); P(43.0, "soi1", -7, .3, 1.2); P(43.55, "ao3", -2, .3, .8); lon(43.7, [("tuong2", 1, .8), ("thet1", -5, .8)], 1, 46, 1.4, .4); [chuong(43.75 + .28 * i, 330 * (1 - .06 * i), 0 - 3 * i, 2.8, .4) for i in range(4)]; P(44.0, "keo1", -5, .4, .4, va=False, dai=1.1); lon(45.0, [("sapnha1", -3, .8), ("no3", -5, .6)], -2, 38, 1.8, .5); dap(41.9, 44.7, 160, 0, -8, True)
P(44.95, "batnhay1", -3, -.3, .9); P(45.05, "vung1", 0, -.2, .6); P(44.95, "muc1", -3, .1, 1.0); lon(45.22, [("thet2", 2, .7), ("no3", -2, .9)], 2, 44, 1.6); thep(45.22, 3, 0, .7); nang(45.3, 47.35, -9, 98); [thep(45.6 + .22 * i, -15 + i, 0, 1.3 + .05 * i) for i in range(8)]; nen("runso1", 45.4, 47.3, -15, 1.3, bus="fx", vao=1.0, ra=.1); nen("gioroi2", 45.8, 47.6, -10, 1.8, 5000, vao=1.2, ra=.3); day(45.3, 47.4, (-19, -16, -12), -12, .6, .3); [chuong(46.0 + .22 * i, (988, 880, 784, 659, 587, 494, 392)[i], -11, 1.6, .2 * (-1) ** i) for i in range(7)]; P(47.35, "bongluot3", -4, .1, .7); P(47.4, "ao2", -5, .1, .8)
# kiếm khổng lồ, kẹp bằng hai tay, quật ngược
P(47.72, "batnhay1", 0, -.3, .7); nang(47.75, 48.6, -1, 82); nen("runso1", 47.8, 48.58, -5, .8, bus="fx", vao=.6, ra=.02); day(47.7, 48.58, (-12, -5, 0), -8, .7, .03); P(48.4, "vung1", 3, -.1, .45); LANG.append((48.55, 48.61)); lon(48.62, [("namtay2", 3, .6), ("no1", 1, .7), ("thet2", 1, .6)], 6, 34, 2.4); ken(48.64, -14, -2); nen("dungnham1", 48.7, 49.3, -7, .9, bus="fx", vao=.05, ra=.05); [thep(48.8 + .12 * i, -11, .1, 1.1) for i in range(4)]
P(49.4, "keo1", -2, 0, .5, va=False, dai=.4); P(49.5, "vung1", 3, .1, .45); P(49.7, "gioroi1", -1, .2, 1.1, va=False, dai=.45, vao=.03, ra=.03, pan2=.6); lon(50.1, [("dapdat4", 0, .8), ("no3", -5, .8)], 0, 44, 1.2, .5); P(50.28, "gioroi1", 0, -.3, 1.5, va=False, dai=.42, vao=.2, ra=.02, pan2=.3); LANG.append((50.63, 50.675)); lon(50.68, [("dam1", 4, .6), ("thet2", 2, .6)], 4, 40, 1.4, .3); thep(50.68, 2, .3, .6); [P(50.74 + .07 * i, "kinh2", -9 + i, .3, 1.5, dai=.2) for i in range(4)]
lon(51.02, [("no1", 3, .65), ("bung2", 1, .6)], 6, 34, 2.6, .3); P(51.05, "gioroi1", 0, .3, .9, va=False, dai=.8, vao=.02, ra=.2, pan2=.7); [lon(t, [("tuong" + str(1 + i), 0, .8), ("sapnha" + str(1 + i % 2), -3, 1.0)], 0, 44, 1.2, .5) for i, t in enumerate((51.24, 51.55, 51.95))]; nen("runso1", 51.3, 52.3, -3, .7, bus="fx", vao=.03, ra=.5); [P(51.36 + .085 * i, "da" + str(1 + i % 3), -5 - .4 * i, .5, .75, dai=.45) for i in range(13)]
P(52.7, "soi1", -11, .3); nang(52.55, 53.0, -18, 392); lon(53.0, [("kinh1", -9, 1.0)], -14, 70, .8, .2); [chuong(53.0 + .05 * i, 1760 * 2 ** (-(i * 3 % 14) / 12), -17, 1.4, .5 - .1 * i) for i in range(10)]
# --- 7. dây ánh sáng
nang(53.5, 56.2, -6, 330); nen("gioroi1", 53.6, 54.5, -9, 1.6, bus="fx", vao=.4, ra=.05); [P(53.8 + .2 * i, "vung" + str(1 + i % 3), -7 + i, .5 * (-1) ** i, 1.2, .3) for i in range(4)]; P(54.55, "vung4", 2, .3, 1.3); P(54.6, "gioroi1", -2, .5, 1.8, va=False, dai=.16, vao=.02, ra=.02, pan2=-.4); P(54.72, "cay2", 3, -.2, 1.5, .7, dai=.2); lon(54.72, [("namtay2", 1, .8)], -5, 60, .6, -.2); [thep(54.76 + .07 * i, -14, -.1, 1.7 + .1 * (i % 3)) for i in range(18)]; P(54.85, "keo1", -3, 0, .5, va=False, dai=.35)
lon(55.2, [("vung1", 3, .45), ("bung2", 1, .6)], 3, 42, 1.4); P(55.25, "gioroi1", 1, 0, .9, va=False, dai=1.5, vao=.05, ra=.7); P(56.05, "ao3", -3, .1, .7); nen("gioroi2", 56.0, 57.6, -10, 1.2, 3000, vao=.3, ra=.3); LANG.append((56.9, 57.0)); chuong(57.05, 523, -8, 2.0); P(57.1, "bongluot1", -3, 0, .5, va=False, dai=.6); lon(57.35, [("bung2", 0, .8), ("muc2", -1, .7)], -1, 46, 1.4); day(56.9, 57.6, (-19, -12, -7), -8, .5, .05); dap(53.6, 56.8, 150, -1, -7, True)
D1 = .9; _g = {n: globals()[n] for n in ("P", "nen", "nang", "lon", "thep", "chuong", "day", "dap", "ken", "trong", "tram")}; _L = LANG
def P(t, *a, **k): return _g["P"](t + D1, *a, **({**k}))
def nen(f, a, b, *r, **k): return _g["nen"](f, a + D1, b + D1, *r, **k)
def nang(a, b, *r): return _g["nang"](a + D1, b + D1, *r)
def lon(t, *a): return _g["lon"](t, *a) if False else _lon2(t, *a)
def _lon2(t, L, *r):
    global P; Q, P = P, _g["P"]; _g["lon"](t + D1, L, *r); P = Q
def thep(t, *a): return _g["thep"](t + D1, *a)
def chuong(t, *a): return _g["chuong"](t + D1, *a)
def day(a, b, *r): return _g["day"](a + D1, b + D1, *r)
def dap(a, b, *r): return _g["dap"](a + D1, b + D1, *r)
def ken(t, *a): return _g["ken"](t + D1, *a)
def trong(t, *a): return _g["trong"](t + D1, *a)
class _D(list):
    def append(self, q): _L.append((q[0] + D1, q[1] + D1))
LANG = _D()
# --- 8. cưỡi rồng mực, chớp khắp trời, chuyền bóng
nen("bongluot1", 56.7, 58.9, -4, .45, bus="fx", vao=.2, ra=.1); nen("gioroi1", 56.7, 58.9, -10, 1.2, bus="fx", vao=.2, ra=.2); [(P(57.05 + .135 * i - .27, "ao3", -6, .5 - .08 * i, 1.8, dai=.25), lon(57.05 + .135 * i, [("no3", -3, 1.1)], -4, 56, .9, .4 * (-1) ** i)) for i in range(12)]; nang(58.6, 58.9, -4, 131); LANG.append((58.88, 58.915)); lon(58.92, [("no2", 2, .8), ("bongluot2", 0, .6)], 4, 38, 2.0); lon(59.62, [("dam1", 3, .7), ("kinh1", 0, .8)], 2, 46, 1.4, .2)
[(P(t - .16, "gioroi1", -7, .5 * (-1) ** i, 1.7, va=False, dai=.2, vao=.1, ra=.02), lon(t, [("dam" + str(1 + i % 4), 2, .8), ("no3", -3, 1.0)], 0, 48, .9, .5 * (-1) ** i)) for i, t in enumerate((60.32, 60.62, 60.9, 61.16, 61.4, 61.62, 61.86))]
[(P(t - .08, "vung" + str(1 + i), -1, .3 * (-1) ** i, .8, .3), lon(t, [("dam" + str(1 + i), 3, .75), ("dam3", 0, .7)], 0, 50, .9, .3 * (-1) ** i), P(t + .05, "gioroi1", -8, .3 * (-1) ** i, 1.4, va=False, dai=.3, vao=.02, ra=.05)) for i, t in enumerate((62.4, 62.85, 63.25, 63.65))]; lon(63.95, [("dapdat1", 3, .65), ("tuong2", 0, .7)], 5, 38, 2.2); dap(56.9, 63.9, 172, 3, -5, True); LANG.append((63.9, 63.94))
P(64.9, "gioroi1", -8, 0, .5, .6, va=False, dai=2.3, vao=2.0, ra=.05); nen("bongluot1", 65.2, 67.3, -11, .4, bus="fx", vao=1.2, ra=.05); day(64.7, 67.3, (-19, -18, -13), -10, 2.0, .04); [trong(64.9 + .42 * i, -11 + i, 1) for i in range(6)]; LANG.append((67.24, 67.345))
lon(67.35, [("dam1", 4, .7), ("no1", 2, .75), ("thet1", -5, .6)], 6, 36, 2.6); ken(67.37, -9, -2); P(67.8, "gioroi1", -2, .1, 1.2, tu=.7, dai=.65, vao=.05, ra=.04, va=False, pan2=.6); lon(68.42, [("tuong1", 2, .7), ("sapnha1", 2, .8), ("no3", 0, .7)], 5, 36, 2.8, .5); P(69.2, "sapnha2", -7, .5, .8, .6, va=False, dai=2.0, ra=1.2)
# --- 9. hết cười
nen("gioroi2", 69.5, 76, -22, .55, 900, ra=.4); P(70.7, "da3", -14, .1, .8, dai=.4); P(71.4, "da1", -15, .1, .9, dai=.4); nang(73.0, 76.0, -3, 110); nen("runso1", 73.2, 76.0, -13, .6, bus="fx", vao=1.6, ra=.2); day(70.6, 76, (-19, -18, -12), -12, 3, .2); ken(73.3, -21, -8)
F = "691e2d7c9b.wav"
P, nen, nang, lon, thep, chuong, day, dap, ken, trong = [_g[n] for n in ("P", "nen", "nang", "lon", "thep", "chuong", "day", "dap", "ken", "trong")]; LANG = _L
VO = [(A2 + F, 2.5, 0, None), (G + "a1.mp3", 8.35, .18, 1.95), (G + "a1.mp3", 10.55, 2.12, 3.2), (G + "a1.mp3", 12.0, 5.03, 9.35), (G + "a1.mp3", 17.7, 10.42, 12.5), (G + "a1.mp3", 20.4, 12.52, 13.72), (G + "a1.mp3", 23.45, 14.48, None), (G + "a2.mp3", 26.65, .1, 3.1), (G + "a2.mp3", 39.75, 4.6, 7.36), (G + "a2.mp3", 52.68, 7.9, 8.66), (G + "a2.mp3", 53.62, 9.22, 10.5), (G + "a2.mp3", 72.7, 11.08, None)]
for f, t, a, b in VO: d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f])); print(os.path.basename(f), round(t, 2), "->", round(t + (min(b, d) if b else d) - a, 2))
r = tron("out/sfx_cas1.wav", VO, [(0, 20.3, ir(1.7, ((.16, .28), (.3, .16)), 4300), .55), (20.3, 80, ir(1.3, ((.11, .3), (.23, .2)), 4000), .5)], [(12.9, 13.24, .7), (24.0, 25.0, .3), (71.1, 72.5, .4)], (17.4, 19.9, 22.62, 45.22, 48.62, 51.02, 64.85, 68.25, 69.32))
print({n: (r(t - .06, .05), r(t)) for n, t in (("gối", 17.4), ("neo", 36.38), ("đỡ kiếm", 45.22), ("kẹp", 48.62), ("cày", 51.02), ("quấn", 54.72), ("nện", 64.85), ("đấm cuối", 68.25), ("nhà", 69.32))})
