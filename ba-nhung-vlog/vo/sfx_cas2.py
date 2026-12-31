# Tiếng cho trận cuối phần 2 (Shadow-Cas2, 86.85 s) -> out/sfx_cas2.wav. Mốc khớp TranCas2.tsx.
import os, re; os.environ["DAI"] = "90.75"
dau = open("sfx_cas1.py").read().split("# --- 1.")[0].replace('os.environ["DAI"] = "76.9"', "").replace('open("src/TranCas1.tsx")', 'open("src/TranCas2.tsx")'); exec(dau)
def nuoc(t, g, pan=0, p=1.0):                                  # nước bắn: tiếng ồn lọc dải, tắt dần, kèm giọt rơi
    n = int(1.7 * SR); x = np.arange(n) / SR; y = rng.standard_normal(n); a = loc(y, 260 * p, 2600 * p) * np.exp(-x * 4.2) + .7 * loc(y, 2200, 8000) * np.exp(-x * 7) * np.minimum(1, x / .03); y = a * np.minimum(1, x / .006); dat(t, y / (np.abs(y).max() + 1e-9) * .5, g, pan, "fx", .4); P(t, "bung2", g - 7, pan, .7, dai=.35)
def tia(t0, t1, g, f=110, pan=0): nang(t0, t1, g, f, pan); nang(t0, t1, g - 4, f * 3, pan); nen("runso1", t0, t1, g - 6, 1.5, bus="fx", vao=.03, ra=.2)
def khoc(t, g):                                               # tiếng kêu của cái bóng: hai giọng trượt xuống, mờ như gió
    n = int(1.1 * SR); x = np.arange(n) / SR; y = 0
    for f, a in ((520, 1), (783, .5), (1046, .25)): fr = f * (1.12 - .34 * (x / 1.1) ** 1.4) * (1 + .012 * np.sin(2 * np.pi * 6.2 * x)); y = y + a * np.sin(2 * np.pi * np.cumsum(fr) / SR)
    y = (y + .5 * loc(rng.standard_normal(n), 500, 1500)) * np.minimum(1, x / .12) * np.exp(-np.maximum(0, x - .35) * 3.4); dat(t, y * .13, g, 0, "fx", .9)
def trai(t0, t1, st, g, vao=1.0, ra=1.0):                     # hợp âm mềm
    n = int((t1 - t0) * SR); x = np.arange(n) / SR
    for i, s in enumerate(st): f = 220 * 2 ** (s / 12); y = sum(np.sin(2 * np.pi * f * h * x * (1 + d) + 2 * np.sin(2 * np.pi * 4.6 * x + i) * .02 * h) / h ** 1.5 for h in (1, 2, 3, 4) for d in (-.0016, .0016)); y *= np.minimum(1, x / vao) * np.minimum(1, (t1 - t0 - x) / ra); dat(t0, loc(y, 90, 3200) * .02, g, (-1) ** i * .35, "nhac", .6)
# --- 4. tia sáng, cánh tay
nen("gioroi2", 0, 10, -22, .55, 900, ra=.4); nang(0, 2.5, -8, 110); day(0, 2.5, (-19, -12, -7), -12, .4, .06); nen("runso1", 1.3, 2.52, -10, 1.3, bus="fx", vao=1.0, ra=.03); [chuong(1.4 + .11 * i, 523 * 2 ** (2 * i / 12), -9, 1.2, .2) for i in range(10)]; LANG.append((2.47, 2.54))
lon(2.55, [("no2", 0, 1.1)], 1, 50, 1.4, .3); tia(2.55, 4.35, 0, 98, .1); [P(2.63 + .075 * i, ("tuong1", "sapnha1", "tuong2", "kinh1", "tuong3", "sapnha2", "kinh2", "tuong1", "tuong2")[i], -4, .5 - .12 * i, .9 + .05 * (i % 3), dai=.9) for i in range(9)]
P(3.15, "muc1", -2, .1, 1.0); LANG.append((3.34, 3.395)); lon(3.4, [("no1", 2, .8), ("dam1", 1, .7), ("muc2", 0, .8)], 5, 38, 2.4); P(3.5, "keo2", -7, .1, .45, va=False, dai=.8); nen("bongluot1", 3.45, 4.6, -7, .6, bus="fx", vao=.02, ra=.6)
[P(4.5 + .33 * i, "da" + str(1 + i % 3), -15, .2, 1.1, dai=.3) for i in range(5)]; khoc(6.33, 0); khoc(6.62, -7); day(4.4, 7.7, (-19, -16, -12), -13, 1, .4); ken(6.4, -19, -12)
nen("runso1", 7.6, 8.95, -6, .8, bus="fx", vao=1.0, ra=.03); P(7.7, "gioroi1", -8, 0, .6, va=False, dai=1.3, vao=1.0, ra=.04); [trong(7.7 + .2 * i, -10 + i, 1) for i in range(6)]; day(7.6, 8.95, (-14, -7, -2), -8, 1.0, .03); LANG.append((8.96, 9.0))
P(8.93, "batnhay1", 0, -.3, .7); lon(9.05, [("dam1", 3, .65), ("no1", 1, .8), ("dapdat1", 0, .8)], 5, 38, 2.0); P(9.15, "gioroi1", 1, 0, 1.3, va=False, dai=1.2, vao=.03, ra=.3); P(9.2, "vung1", 0, 0, .5)
# --- 5. trên trời
nen("gioroi2", 10, 28.8, -15, .8, 2600, vao=.2, ra=.3); lon(10.28, [("no3", 0, .6), ("bongluot2", -2, .7)], 3, 42, 1.8); P(10.3, "gioroi1", -3, -.4, 1.2, va=False, dai=1.9, vao=.05, ra=.6, pan2=.4); P(11.1, "gioroi1", -6, .5, .8, va=False, dai=1.2, vao=.4, ra=.5, pan2=-.5); nang(10.3, 12.2, -14, 196); trai(10.4, 13.0, (-12, -5, 0, 4), -9)
[(P(12.42 + .085 * i, "vung4", -5, .5, 1.5, .3), chuong(12.42 + .085 * i, 660 * 2 ** (i * 2 / 12), -11, .8, .4), P(12.6 + .085 * i, "ao" + str(1 + i % 3), -6, -.6 * (-1) ** i, 1.6, dai=.3)) for i in range(9)]; P(13.14, "bongluot1", -2, 0, 1.2); P(13.3, "cay2", 0, .3, 1.0, .7, dai=.2); P(13.3, "muc1", -4, .3, .9); P(13.45, "vung1", 1, 0, .5); lon(13.86, [("bung2", 0, .7)], -3, 52, .9, .3); P(14.0, "ao3", -2, .4, .9); nang(14.0, 14.3, -5, 440); lon(14.3, [("dam1", 2, .8), ("thet1", -1, .9), ("kinh1", -3, 1.0)], 1, 48, 1.3); dap(10.2, 14.5, 164, 2, -7, True); ken(10.3, -14, -4)
P(14.75, "gioroi1", -6, 0, .5, .6, va=False, dai=1.15, vao=1.0, ra=.03); nen("bongluot1", 14.8, 15.9, -9, .4, bus="fx", vao=.8, ra=.03); day(14.7, 15.93, (-16, -9, -4), -8, 1.0, .03); LANG.append((15.92, 15.995))
lon(16.0, [("dam1", 4, .65), ("no1", 2, .75)], 6, 36, 2.4); ken(16.02, -9, -2); P(16.32, "vung1", 1, .2, .6); nen("gioroi1", 16.35, 17.4, -1, 1.2, bus="fx", vao=.03, ra=.1); lon(16.76, [("bongluot3", 0, .6), ("no3", -3, .6)], 2, 40, 1.6, .2); lon(17.35, [("no2", 1, .7), ("bongluot2", 0, .7)], 3, 42, 2.0, .4)
nen("gioroi1", 18.2, 19.85, -4, .9, bus="fx", vao=.2, ra=.1); nen("bongluot1", 18.25, 19.8, -11, .6, bus="fx", vao=.3, ra=.2); dap(16.4, 19.8, 160, 1, -8, True)
# mưa gươm
P(20.3, "ao1", -5, .1, .8); nang(20.3, 21.75, 0, 196); [(thep(20.8 + .034 * i, -11 + .1 * i, -.5 + .04 * i, .8 + .03 * (i % 7)), chuong(20.8 + .034 * i, 440 * 2 ** ((i * 7 % 24) / 12), -15, .6, .5 - .04 * i)) for i in range(26)]; nen("runso1", 20.4, 21.7, -9, 1.2, bus="fx", vao=1.1, ra=.03); day(20, 21.7, (-12, -5, 0, 4), -9, 1.2, .04); LANG.append((21.68, 21.745))
lon(21.75, [("no2", 1, 1.0), ("gioroi1", 0, 1.3)], 2, 46, 1.6); [(P(21.95 + .137 * i, ("ao1", "ao2", "ao3", "vung4")[i % 4], -5, .7 * (-1) ** i, 1.5 + .1 * (i % 3), dai=.3), thep(21.97 + .137 * i, -13, .7 * (-1) ** i, 1.1 + .07 * (i % 5))) for i in range(19)]; dap(21.8, 26.6, 172, 3, -6, True)
for i, t in enumerate((24.4, 24.84, 25.26, 25.68, 26.08)): chuong(t, 523 * 2 ** ((0, 4, 7, 12, 16)[i] / 12), -2, 1.2, -.3 + .15 * i); P(t, "dam4", -4, -.2 + .1 * i, 1.3, dai=.2); P(t + .05, "batnhay" + str(1 + i % 3), -4, -.2 + .1 * i, 1.1)
LANG.append((26.63, 26.675)); lon(26.7, [("namtay2", 3, .6), ("dam3", 0, .7)], 0, 50, 1.2); ken(26.74, -19, -8); [P(26.95 + .16 * i, "vai" if False else "namtay1", -17, 0, 1.3, dai=.12) for i in range(4)]; day(26.8, 28.15, (-19, -18, -13), -11, .5, .05); P(27.75, "gioroi1", -7, 0, .6, va=False, dai=.45, vao=.35, ra=.03); lon(28.2, [("vung1", 4, .45), ("bung2", 1, .6)], 3, 42, 1.4); P(28.22, "gioroi1", 1, 0, 1.2, va=False, dai=.6, vao=.03, ra=.1, pan2=-.4)
# hải đăng, biển, đáy biển
def bot(t, g, n=8, p=1.0): [chuong(t + .09 * i * (1 + .3 * rng.random()), 420 * p * 2 ** (rng.random() * 1.4), g - 2 * rng.random(), .16, .5 * (rng.random() - .5) * 2, .8) for i in range(n)]
nen("gioroi2", 28.7, 30.7, -18, .6, 1500, vao=.2, ra=.03); nen("hangtinh1", 28.7, 30.7, -20, .8, vao=.3, ra=.03); P(28.95, "gioroi1", 0, .7, 1.4, tu=.6, dai=.78, vao=.05, ra=.03, va=False, pan2=0); LANG.append((29.7, 29.745))
lon(29.75, [("tuong1", 4, .65), ("sapnha1", 2, .75), ("no1", 1, .7)], 7, 34, 2.6); P(29.8, "kinh1", -1, .1, .9); nuoc(30.62, 5, -.3, .55); lon(30.62, [("no3", 0, .55)], 4, 34, 2.2, -.3); [nuoc(30.45 + .1 * i, -7, -.2 + .1 * i, 1.2) for i in range(4)]
nen("hangtinh1", 30.95, 34.85, -9, .45, 420, bus="fx", vao=.08, ra=.05); nen("gioroi2", 30.95, 34.85, -9, .35, 380, vao=.08, ra=.05); [bot(31.05 + .22 * i, -15, 7, .8) for i in range(5)]; lon(32.05, [("dungnham1", -2, .6), ("dapdat1", -4, .45)], 3, 34, 2.4); [P(32.2 + .3 * i, "da" + str(1 + i % 3), -14, .4 * (-1) ** i, .5, dai=.5, hi=700) for i in range(5)]; bot(32.5, -19, 8, .7); [tram(t, -12, 46, .4) for t in (32.7, 32.95, 33.4, 33.62)]; day(32.9, 34.15, (-24, -17, -12, -5), -8, .9, .05); chuong(33.72, 523, -9, 2.0); bot(33.4, -20, 6); [trong(33.6 + .15 * i, -10 + 2 * i, 1) for i in range(4)]
P(33.95, "muc2", -6, 0, .6); LANG.append((34.15, 34.19)); lon(34.2, [("bung2", 3, .5), ("dungnham1", 0, .8)], 5, 36, 2.0); P(34.22, "gioroi1", -1, 0, .6, va=False, dai=.75, vao=.05, ra=.03, hi=1200); [bot(34.25 + .12 * i, -13, 6, 1.2) for i in range(5)]; nuoc(34.9, 6, -.3, .6); lon(34.9, [("no2", 2, .75), ("batnhay1", 0, .7)], 4, 40, 1.8, -.2); nen("hangtinh1", 34.9, 42.4, -20, .8, vao=.05); nen("gioroi2", 34.9, 42.4, -20, .6, 1500, vao=.05); P(34.95, "gioroi1", -3, 0, 1.3, va=False, dai=.6, vao=.03, ra=.3)
# bốn mươi đòn: cắt sang chiếc mũ thì tiếng đánh lùi ra xa
TM = [(37.0, 37.6), (39.1, 39.75), (40.55, 41.05)]; mu = lambda t: any(a <= t < b for a, b in TM)
for i, t in enumerate((35.78, 36.0, 36.2, 36.38, 36.56, 36.74, 36.92)): P(t - .13, "gioroi1", -8, .6 * (-1) ** i, 1.8, va=False, dai=.16, vao=.08, ra=.02); lon(t, [("dam" + str(1 + i % 4), 2, .8), ("no3", -3, 1.0)], 0, 48, .9, .5 * (-1) ** i); nuoc(t + .04, -5, .5 * (-1) ** i, .9)
for i in range(40): t = 35.8 + .13 * i; P(t, "dam" + str(1 + i % 4), -19 if mu(t) else (-1 if 37.6 <= t < 39.1 else -11), .5 * (-1) ** i, 1.2 + .1 * (i % 4), .3, hi=900 if mu(t) else None, dai=.16); 37.6 <= t < 39.1 and (chuong(t, 880 * 2 ** ((i * 5 % 12) / 12), -14, .4, .4), P(t + .05, "vung" + str(1 + i % 4), -9, -.4, 1.5, .3, dai=.2))
[(P(39.8, "gioroi1", 0, p, 1.0, va=False, dai=.78, vao=.2, ra=.03, pan2=0)) for p in (-.8, .8)]; [nuoc(39.85 + .12 * i, -6, .6 * (-1) ** i, 1.1) for i in range(6)]
dap(35.7, 37.0, 176, 3, -5, True); dap(37.6, 39.1, 176, 4, -5, True); dap(39.75, 40.55, 176, 5, -4, True); [P(a + .02, "ao3", -10, 0, .7, va=False, dai=.5, vao=.1, ra=.2) for a, _ in TM]; P(41.03, "buoc1", -5, 0, .8, dai=.2)
LANG.append((41.06, 41.165)); lon(41.17, [("dam1", 4, .55), ("no1", 3, .65), ("thet1", -2, .5)], 7, 32, 3.4); ken(41.2, -9, -1); [nuoc(41.27 + .05 * i, -2, .5 * (-1) ** i, .7) for i in range(6)]; nang(41.2, 42.2, -4, 147); P(41.72, "gioroi1", -2, 0, 1.1, va=False, dai=.6, vao=.05, ra=.2)
# --- 6. chính ngọ
nen("gioroi2", 42.3, 66.4, -22, .6, 1200, vao=.3); nang(43.6, 48.4, -4, 98); nang(45, 48.6, -5, 294); day(42.4, 47.25, (-17, -10, -5, 2), -9, 3, .3); nen("runso1", 45, 47.3, -14, .6, bus="fx", vao=2.0, ra=.1); chuong(47.3, 1046, 0, 3.0); chuong(47.32, 523, -2, 3.4); tram(47.3, -6, 44, 2.4); ken(47.3, -12, -6)
day(48.4, 57.9, (-19, -16, -12), -16, 2, 1); [chuong(48.6 + 1.7 * i, (784, 659, 587, 523, 494, 440)[i], -17, 2.4, (-1) ** i * .3) for i in range(6)]; [chuong(t, f, -11, .9) for t, f in ((51.9, 880), (52.6, 587), (54.0, 392))]
nang(57.9, 59.25, -2, 131); nen("runso1", 58.1, 59.2, -8, 1.1, bus="fx", vao=.9, ra=.03); day(57.9, 59.2, (-14, -7, -1), -8, 1.0, .03); LANG.append((59.17, 59.24)); lon(59.25, [("no2", 1, .9)], 2, 46, 1.5, .3); tia(59.25, 60.95, 1, 82, .2); P(59.85, "bongluot2", -2, -.1, 1.0); LANG.append((60.1, 60.145)); lon(60.15, [("no1", 2, .65), ("muc2", 1, .7)], 5, 36, 2.6)
day(61.4, 67.8, (-19, -12, -8, -3), -13, 1.8, 1.2); nen("gioroi2", 61.6, 66.2, -13, 2.0, 6000, vao=1.4, ra=1.0); [chuong(61.8 + .55 * i, (988, 880, 784, 659, 587, 659, 494, 440, 392, 330)[i], -12, 2.6, .3 * (-1) ** i) for i in range(10)]; trai(62.8, 67.9, (-12, -8, -5, 0), -8); [tram(t, -15, 48, .4) for t in (63.2, 63.45, 64.2, 64.45, 65.0, 65.25)]; LANG.append((65.2, 65.35)); P(65.4, "bongluot3", -6, .1, .6); P(65.45, "ao2", -9, 0, .7); chuong(66.75, 1046, -9, 3.0); chuong(67.3, 1318, -14, 2.4); LANG.append((67.95, 68.18))
# đòn đánh lén (68.2 - 72.1)
nen("gioroi2", 68.2, 70.3, -20, .7, 1200, vao=.4, ra=.1); day(68.4, 70.3, (-19, -18, -12), -9, 1.5, .04); nang(68.6, 70.32, -10, 98); nang(69.3, 70.34, -6, 196); nen("runso1", 69.3, 70.33, -9, 1.0, bus="fx", vao=.9, ra=.03); [chuong(69.3 + .1 * i, 523 * 2 ** (2 * i / 12), -13, 1.0, -.3) for i in range(9)]
P(70.33, "vung1", 1, -.3, .5); nang(70.35, 70.8, -2, 110); P(70.36, "gioroi1", 0, -.2, 1.3, va=False, dai=.45, vao=.1, ra=.02); LANG.append((70.72, 70.795)); lon(70.8, [("no2", 2, .8), ("dam1", 3, .65), ("bung2", 1, .7)], 7, 34, 2.4); nang(70.85, 71.86, -3, 90); nen("gioroi1", 70.95, 72.1, -2, 1.1, bus="fx", vao=.1, ra=.2); lon(71.86, [("no1", 1, .8)], 3, 38, 1.8)
D1 = 6.75; _g = {n: globals()[n] for n in ("P", "nen", "nang", "lon", "thep", "chuong", "day", "dap", "ken", "trong", "tram")}; _L = LANG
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
def tram(t, *a): return _g["tram"](t + D1, *a)
P(65.35, "gioroi1", -3, 0, .9, va=False, dai=2.0, vao=.5, ra=.03); LANG.append((67.33, 67.395)); lon(67.4, [("dapdat1", 4, .55), ("tuong1", 2, .6), ("no1", 2, .6)], 8, 32, 3.4); P(67.55, "sannut1", -1, 0, .7); P(68.2, "soi1", -9, .2); P(68.8, "soi2", -13, -.2); nen("gioroi2", 67.6, 84, -25, .5, 800, vao=1.5)
# một mình đứng dậy
P(72.2, "da2", -12, -.1, .8, dai=.4); P(72.9, "da1", -13, 0, .9, dai=.4); [tram(t, -14, 58, .3) for t in (71.9, 72.15, 72.75, 73.0)]; P(73.75, "vung1", -1, .2, .8); lon(73.9, [("dam1", 2, .75), ("dam3", 0, .7)], 1, 50, 1.1); chuong(73.9, 880, -10, .7); P(74.4, "dapdat3", -2, -.3, .9)
P(76.0, "da3", -12, -.2, .8, dai=.4); P(76.8, "da2", -13, -.2, .9, dai=.4); [tram(t, -14, 58, .3) for t in (75.5, 75.75, 76.4, 76.65)]; P(77.72, "vung2", -1, .2, .75); lon(77.9, [("dam2", 2, .7), ("dam3", 1, .65)], 2, 48, 1.3); P(78.5, "dapdat4", -1, -.4, .85)
P(80.4, "da1", -12, -.3, .8, dai=.4); P(81.3, "da3", -13, -.3, .9, dai=.4); [tram(t, -13, 58, .3) for t in (79.7, 79.95, 80.6, 80.85, 81.5, 81.75, 82.3, 82.55, 83.05, 83.3)]; day(80.2, 84, (-19, -12, -7), -13, 2.4, .2); P(83.0, "ao2", -12, 0, 1.0, dai=.2); ken(82.3, -19, -10)
P, nen, nang, lon, thep, chuong, day, dap, ken, trong, tram = [_g[n] for n in ("P", "nen", "nang", "lon", "thep", "chuong", "day", "dap", "ken", "trong", "tram")]; LANG = _L
b = G + "b1.mp3"
VO = [(A1 + "136.wav", .5, 0, None), (A1 + "137.wav", 10.25, 0, 1.85), (A1 + "137.wav", 15.55 + .75, 2.03, 3.4), (A1 + "137.wav", 28.75, 3.52, 5.45), (A1 + "137.wav", 36.1, 5.68, None), (b, 43.05, .12, 5.0), (b, 48.35, 5.3, 8.5), (A2 + "7af0280b35.wav", 51.85, 0, None), (A1 + "139.wav", 61.75, .25, None), (b, 78.65, 8.95, 12.35), (b, 82.7, 12.36, 15.62), (b, 87.05, 15.66, 17.0)]
for f, t, a, z in VO: d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f])); print(os.path.basename(f), round(t, 2), "->", round(t + (min(z, d) if z else d) - a, 2))
r = tron("out/sfx_cas2.wav", VO, [(0, 10, ir(1.3, ((.11, .3), (.23, .2)), 4000), .5), (10, 73.25, ir(2.2, ((.24, .16), (.5, .1)), 5000), .45), (73.25, 96, ir(1.7, ((.16, .28), (.3, .16)), 4300), .55)], [(6.2, 7.4, .3), (16.6, 17.3, .5), (61.0, 66.4, .55), (75.55, 78.55, .5)], (3.4, 9.05, 16.0, 21.75, 28.2, 29.75, 34.9, 41.17, 59.25, 60.15, 70.8, 74.15, 80.65, 84.65))
print({n: (r(t - .06, .05), r(t)) for n, t in (("tay", 3.4), ("phóng", 9.05), ("xuyên mây", 16.0), ("hải đăng", 29.75), ("40", 41.17), ("bóng", 60.15), ("nước", 30.62), ("đáy", 32.05), ("bật", 34.2), ("lén", 70.8), ("rơi", 74.15), ("ngã 1", 80.65), ("ngã 2", 84.65))})
