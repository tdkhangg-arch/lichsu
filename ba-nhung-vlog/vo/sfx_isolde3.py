# Tiếng cho trận 3 bản ba (Shadow-Isolde3, 91,6 s) -> out/sfx_isolde3.wav: cảnh bước ra mới 7,3 s rồi trận từ giây 2,7 (mọi mốc cũ dời DG = 4,6 s). Khớp TranIsoMo.tsx và TranIsolde2.tsx
import os, json; os.environ["DAI"] = "91.6"
import tiengkit as K
from tiengkit import *
O = 0.0; DG = 4.6
_P, _tram, _nen, _note, _trong, _dap, _day, _ken, _lon, _chan = K.P, K.tram, K.nen, K.note, K.trong, K.dap, K.day, K.ken, K.lon, K.chan
def P(t, *a, **k): _P(t + O + DG, *a, **k)
def tram(t, *a, **k): _tram(t + O + DG, *a, **k)
def nen(n, a, b, *c, **k): _nen(n, a + O + DG, b + O + DG, *c, **k)
def note(t, *a, **k): _note(t + O + DG, *a, **k)
def trong(t, *a, **k): _trong(t + O + DG, *a, **k)
def dap(a, b, *c, **k): _dap(a + O + DG, b + O + DG, *c, **k)
def day(a, b, *c, **k): _day(a + O + DG, b + O + DG, *c, **k)
def ken(t, *a, **k): _ken(t + O + DG, *a, **k)
def lon(t, *a, **k): _lon(t + O + DG, *a, **k)
def lang(a, b): LANG.append((a + O + DG, b + O + DG))
A1, A2 = "../../whatif/01-shadow/build/audio/", "../../whatif/01-shadow/build/audio2/"; d2 = json.load(open("../../whatif/01-shadow/timing2.json")); F = lambda s: A2 + [k for k, v in d2.items() if v["en"].startswith(s)][0] + ".wav"
def chuong(t, f, g, d=1.4, pan=0, v=.6):
    n = int(d * SR); x = np.arange(n) / SR; y = sum(a * np.sin(2 * np.pi * f * r * x + r) * np.exp(-x * k / d) for r, a, k in ((1, 1, 4.5), (2.76, .5, 7), (5.4, .28, 10), (8.9, .12, 14))); y *= np.minimum(1, x / .0015); dat(t + O + DG, y * .16, g, pan, "fx", v)
def ran(t0, t1, n, g, f0=2600, f1=5200, v=.5):
    for i in range(n): chuong(t0 + (t1 - t0) * rng.random(), f0 + (f1 - f0) * rng.random(), g - 5 * rng.random(), .12 + .2 * rng.random(), -.9 + 1.8 * rng.random(), v)
# A. bước ra, băng lan, khán đài đông cứng dần
nen("damdong1", 0, 3.6, -13, vao=.1, ra=.1); nen("damdong2", 3.0, 5.6, -19, .9, 2000, vao=.1, ra=.4); nen("gioroi2", 0, 12, -19, .8, vao=.4, ra=1);  ran(.4, 3.4, 44, -19)
# A0. bước ra: từng bước đóng băng, pha lê trồi, đôi mắt, vương miện băng (đồng hồ thật)
DG = 0.0
_L, _T = 1280.0, 5.3
def _qd(t): u = min(1, max(0, t / _T)); return _L * (u * 1.111 if u < .8 else 1 - (1 - u) ** 2 * 2.777)
BC = []
for n in range(9):
    a, b = 0.0, 5.3
    for _ in range(24): m = (a + b) / 2; a, b = (m, b) if _qd(m) < (n + 1) * 130 else (a, m)
    a < 5.2 and BC.append(a)
nen("gioroi2", 0, 7.3, -11, .55, vao=.5, ra=.3); nen("hangtinh1", 0, 5.7, -15, .6, vao=.3, ra=.1); nen("damdong1", 0, 5.2, -24, .8, 1400, vao=.1, ra=.6)
for i, t in enumerate(BC):
    g = 0 if i < 3 else -3; P(t, "dapdat4", -5 + g, -.1, 1.25, .7, dai=.5); P(t, "sannut" + str(1 + i % 2), -4 + g, .1, 1.35, .6, dai=.5); P(t + .02, "kinh" + str(1 + i % 2), -10 + g, .2 * (-1) ** i, 1.5, .7, dai=.5); tram(t, -9 + g, 52, .5); [chuong(t + .05 + .045 * j, 660 * 2 ** ((0, 3, 7, 10, 12)[j] / 12) * (1 + .06 * i), -13 + g, 1.1, .6 * (-1) ** j) for j in range(5)]
ran(.3, 5.2, 60, -19); P(1.33, "vung1", -4, 0, .9); P(4.02, "vung2", -4, 0, 1.0); P(4.62, "thoi1", -9, 0, .8, .5, va=False, dai=.9, vao=.1, ra=.4); chuong(4.6, 2093, -7, 2.2, 0); chuong(4.66, 3136, -11, 2.0, .2)
day(0, 5.6, (-19, -12, -7), -13, 1.4, .1); day(4.0, 5.75, (-7, 0, 5), -13, 1.4, .03); ken(.1, -21, -11); P(5.35, "gioroi1", -6, 0, .6, va=False, dai=.42, vao=.35, ra=.03); lang(5.72, 5.775)
lon(5.78, [("kinh1", 2, .6), ("no1", 2, .7), ("sannut1", 0, .6), ("dapdat1", 1, .7)], 5, 38, 2.4); ken(5.8, -21, -3)
for i in range(19): t = 5.8 + .028 * abs(i - 9); P(t, "da" + str(1 + i % 3), -8, (i - 9) / 11, .8 + .3 * rng.random(), .6, dai=.6); chuong(t + .1, 440 * 2 ** ((abs(i - 9) * 5 % 24) / 12), -9, 1.8, (i - 9) / 10)
lon(6.78, [("kinh1", 1, .8), ("kinh2", 1, .95), ("no3", -3, 1.0)], 0, 46, 1.6); ran(6.78, 7.6, 60, -13, 1500, 6000)
DG = 4.6
for i, t in enumerate((3.55, 3.62, 3.69, 3.76, 3.83)): P(t, "sannut" + str(1 + i % 2), -8, -.4 + .2 * i, 1.5, dai=.35); chuong(t + .05, 1100 + 170 * i, -8, 1.2, -.4 + .2 * i)
for i in range(20): t = 4.5 + 1.5 * i / 20; P(t, "kinh" + str(1 + i % 2), -17, -.9 + 1.8 * rng.random(), 1.5, dai=.3); chuong(t, 800 + 60 * i, -13, 1.0, -.9 + 1.8 * rng.random())
lon(6.05, [("sannut1", -2, .8), ("thet1", -12, .5)], -3, 42, 1.6); P(6.9, "thoi1", -10, -.2, .7, va=False, dai=.8, vao=.3, ra=.1)
# đóng băng ZERO
P(7.6, "gioroi1", -7, -.4, 1.3, dai=.6, vao=.4, ra=.03, va=False)
for i in range(16): P(7.76 + .44 * i / 16, "da" + str(1 + i % 3), -10 + i * .3, -.6 + 1.0 * i / 16, 1.4, .4, dai=.35); chuong(7.76 + .44 * i / 16, 700 + 70 * i, -10, .8, -.6 + 1.0 * i / 16)
lon(8.2, [("kinh1", 0, .7), ("dapdat4", -3, .9)], -1, 46, 1.2, .2); chuong(8.22, 1318, -3, 2.4, .2)
ran(9.2, 9.93, 40, -9, 1800, 6000); [P(t, "sannut" + str(1 + i % 2), -7 + i, .2, 1.7, dai=.2) for i, t in enumerate((9.2, 9.4, 9.56, 9.7, 9.82))]; lang(9.88, 9.944)
lon(9.95, [("kinh1", 3, .85), ("kinh2", 1, 1.0), ("no3", -3, .9)], 2, 48, 1.4, .2); ran(9.95, 11.4, 50, -13, 1500, 6500); P(11.15, "ao2", -10, .2, 1.4, dai=.3); P(11.5, "ao1", -10, .2, 1.4, dai=.3)
# B. người băng
nen("runso1", 12.0, 14.4, -13, .6, bus="fx", vao=.3, ra=.3)
for i in range(30): P(12.1 + 2.1 * (i / 30), "da" + str(1 + i % 3), -9 + 2 * rng.random(), -.6 + .8 * rng.random(), .55 + .3 * rng.random(), .5, dai=.6); i % 3 == 0 and chuong(12.1 + 2.1 * i / 30, 500 + 30 * i, -13, 1.2, -.3)
lon(14.35, [("tuong1", 1, .6), ("dapdat1", 0, .6)], 2, 38, 1.6, -.2); P(15.15, "thet1", -6, -.1, .42, .7, va=False, dai=1.5, vao=.08, ra=.6); P(15.15, "gioroi1", -5, -.1, .5, .6, va=False, dai=1.4, vao=.05, ra=.6); P(15.2, "damdong2", -10, 0, .35, .5, va=False, dai=1.2, vao=.05, ra=.5)
def dam(t, w, g=0, p=0): P(t - .06, "vung1", 1 + g, p, w, .4); P(t - .1, "ao3", -3 + g, p, .6)
dam(17.38, .45, 2, .1); P(17.5, "gioroi1", -4, .1, 1.0, va=False, dai=.7, vao=.05, ra=.5); dam(18.9, .5); lon(18.95, [("dapdat4", 2, .6), ("tuong3", 0, .7), ("kinh1", -7, .8)], 4, 38, 1.8, .2); P(18.62, "ao2", -5, .3, 1.2)
dam(20.12, .5, 1, .3); dam(20.92, .6, 0, .1); P(20.05, "ao1", -6, .3, 1.2); P(20.75, "ao2", -6, .3, 1.2)
P(21.6, "vung3", -4, .2, .9); dam(22.0, .4, 1); lon(22.05, [("no1", 1, .7), ("tuong4", 1, .65), ("kinh2", -6, .8)], 5, 34, 2.2, .1); P(22.45, "tiepdat1", -2, .2, 1.1)
chan(22.62, 23.55, .105, CH, -3, .2, -.1); P(23.72, "batnhay1", -2, 0, 1.0); P(24.0, "vung2", -3, 0, .8); P(24.3, "vung1", 0, 0, 1.2); lang(24.42, 24.494)
lon(24.5, [("dam1", 3, .8), ("no1", 2, .8), ("kinh1", 0, .6)], 5, 40, 2.0); lang(24.6, 24.656); lon(24.66, [("kinh1", 3, .55), ("kinh2", 2, .75), ("sapnha1", -1, 1.1), ("no3", -1, .8)], 4, 36, 2.6); ran(24.7, 27.2, 90, -12, 1200, 6500)
for i in range(16): P(25.0 + 1.3 * rng.random(), "da" + str(1 + i % 3), -13, -.7 + 1.4 * rng.random(), 1.0, .4, dai=.4)
P(25.6, "tiepdat2", -5, .1)
day(0, 3.4, (-12, -5, 2), -12, .4, .3); day(3.4, 9.1, (-14, -13, -2), -13, .8, .2); [trong(t, -9, 1) for t in (3.55, 6.05, 7.0, 7.4, 7.7)]; ken(8.22, -14, -7); day(12.0, 14.4, (-19, -18, -12), -10, 1.0, .1); ken(14.38, -19, -4); [trong(t, -9 + i, 1) for i, t in enumerate((15.8, 16.2, 16.6, 16.9))]
dap(17.0, 22.0, 150, -2, -7, True); ken(22.07, -21, -4); dap(22.55, 24.35, 164, 0, -7, True); ken(24.52, -9, -3); day(25.0, 27.6, (-10, -3, 4), -13, .4, .8)
# C. mê cung gương (đồng hồ cũ)
O = 22.88; MOC, BAN, TRUNG, VOG = 4.35, 13.45, 18.95, 21.05
for i in range(16): t = MOC + .07 * (i % 9) + .2 + .25 * (i / 16); q = -.9 + 1.8 * rng.random(); P(t, "da" + str(1 + i % 3), -10, q, 1.3 + .3 * rng.random(), .5, dai=.5); chuong(t + .1, 700 + 90 * (i % 7), -9, 1.8, q)
lon(MOC + .3, [("sannut1", 1, 1.1), ("dapdat4", -3, .8)], -1, 46, 1.8); nen("hangtinh1", 4.4, 56.0, -22, 1.6, 6000, 500, vao=1.0, ra=.4)
for i in range(22): chuong(6.45 + i * .034, 900 * 2 ** ((i * 2 % 12) / 12 + i // 12 * .5), -13, .7, -.9 + 1.8 * i / 22)
for i in range(30): t = 8.4 + 1.0 * i / 30; P(t, "vung" + str(1 + i % 4), -20, -.9 + 1.8 * rng.random(), 1.8 + .5 * rng.random(), .4, dai=.25); chuong(t, 1500 + 1500 * rng.random(), -17, .5, -.8 + 1.6 * rng.random())
P(12.95, "ao1", -9, 0, 1.2); lang(BAN - .1, BAN - .01); P(BAN + .05, "vung2", 0, 0, 1.1, .4); nen("gioroi2", BAN, 16.4, -9, 1.5, bus="fx", vao=.1, ra=.3)
for i in range(64): t = BAN + .5 + 2.45 * i / 64; q = -.9 + 1.8 * rng.random(); P(t, "tiepdat" + str(1 + i % 4), -11 + 2 * rng.random(), q, 1.3 + .4 * rng.random(), .4, dai=.25); (i % 2 == 0) and chuong(t, 1200 + 1800 * rng.random(), -14, .4, q)
for t in (14.5, 15.06, 15.55): P(t, "ao" + str(1 + int(t * 7) % 3), -3, 0, 1.1); P(t + .05, "vung3", -5, .2, 1.4)
P(16.2, "tiepdat2", -4, 0, .9); P(17.2, "gioroi1", -7, -.5, 1.4, tu=.6, dai=1.7, vao=.6, ra=.02, va=False, pan2=0); lang(TRUNG - .06, TRUNG - .004); P(TRUNG, "dam1", 0, 0, 1.1, .5); [chuong(TRUNG, f, -1, 2.6, 0, .9) for f in (1318, 1975)]; tram(TRUNG, -4, 60, .8)
ran(20.6, VOG, 34, -11, 2200, 6500); lang(VOG - .035, VOG - .004); lon(VOG, [("kinh1", 2, 1.15), ("kinh2", 0, 1.3)], -9, 70, .5); ran(VOG, VOG + 1.1, 46, -10, 1800, 6500)
for t in (22.7, 23.05): P(t, "ao2", -9, .1, 1.5, dai=.3)
for i, t in enumerate((25.1, 25.75, 26.5, 27.15, 28.0)): q = (-.5, .5, -.3, .3, -.6)[i]; P(t - .02, "vung1", -8, q, 1.6, dai=.3); P(t, "namtay1", 0, q, .9, .3); P(t, "dam3", -7, q, 1.3, dai=.3); chuong(t, 880 * (1 + .12 * i), -9, .7, q); P(t - .2, "bongluot" + str(1 + i % 3), -11, q, 1.1, .5)
for i in range(6): P(26.05 + i * .16, "ao" + str(1 + i % 3), -15, 0, 2.0, dai=.14)
[chuong(28.52 + i * .05, f, -8, 1.6, 0) for i, f in enumerate((1568, 2349, 3136))]
for i, s in enumerate((0, 7, 12, 14, 19)): chuong(4.4 + i * .3, 523 * 2 ** (s / 12), -12, 2.4, .2 * (-1) ** i)
day(6.2, 13.4, (-10, -3, 4, 9), -15, 1.6, .05); [trong(t, -10 + i, 1) for i, t in enumerate((11.5, 12.0, 12.5, 12.9, 13.15))]; dap(BAN + .02, 16.3, 160, 2, -8, True); ken(TRUNG, -14, -9); day(16.8, 18.9, (-14, -13), -13, .5, .02)
for i, s in enumerate((0, 7, 3, 7, 0, 8, 7, 3, 0, 7, 3, 10, 7, 5, 3, 0)): note(22.5 + i * .375, s + 2, -12, .4 * (-1) ** i)
day(29.6, 35.8, (-10, -3, 5), -15, 1.4, .4)
# D. bóng đi tìm
O = 0.0
P(58.9, "muc1", -4, 0, .6); nen("bongluot1", 58.9, 61.2, -11, .3, bus="fx", vao=.6, ra=.4); P(60.5, "muc2", -4, 0, .7)
[(P(t, "thet1", -7, q, .34, .6, va=False, dai=1.1, vao=.08, ra=.5), P(t, "muc" + str(1 + i % 2), -4, q, .7)) for i, (t, q) in enumerate(((60.95, 0), (63.2, -.2), (66.1, .1)))]; [P(t, "muc1", -9, q, 1.1) for t, q in ((61.5, -.3), (62.2, .3), (64.7, .4), (65.3, -.4))]
nen("bongluot1", 60.9, 63.3, -7, .42, bus="fx", vao=.2, ra=.15); P(61.6, "bongluot2", -6, -.4, .8, .6); P(62.4, "bongluot3", -6, .4, .8, .6); P(63.4, "bongluot2", -13, .1, 1.6, .4, dai=.3); P(63.7, "bongluot2", -13, -.1, 1.7, .4, dai=.3); nen("bongluot1", 63.7, 66.9, -7, .48, bus="fx", vao=.4, ra=.2); P(64.6, "bongluot3", -5, .5, .8, .6); P(65.5, "bongluot2", -5, -.5, .85, .6)
for i in range(10): trong(61.0 + i * .57, -13 + .6 * i, 1); 
nen("bongluot2", 66.5, 68.4, -10, .5, bus="fx", vao=.2, ra=.3); P(68.4, "muc2", -3, .1, .8); P(68.5, "bongluot2", -3, .1, .7); [chuong(69.5, f, -7, 1.6) for f in (659, 988)]
day(58.8, 68.2, (-19, -18, -12), -12, 1.4, .3); ken(69.5, -13, -10); lang(70.4, 70.6); P(70.62, "thet3", -4, 0, .9, dai=.5); lon(70.64, [("taiko1", -2, .9)], -4, 50, .8)
P(71.68, "vung1", -1, 0, .8); lon(71.7, [("no2", -3, 1.0), ("kinh1", -4, .9)], 0, 48, 1.2); nen("gioroi2", 71.7, 74.6, -6, 1.3, bus="fx", vao=.05, ra=.1)
for i in range(26): t = 72.1 + 2.4 * i / 26; P(t, "sannut" + str(1 + i % 2), -13 + i * .2, .4 * (rng.random() - .5), 1.5, .4, dai=.25); chuong(t, 800 + 50 * i, -13, .7, .4 * (-1) ** i)
lon(74.6, [("kinh1", -1, .6), ("dapdat4", -3, .9)], 0, 44, 1.6); [chuong(74.62, f, -2, 3.0, 0, 1.0) for f in (1046, 1568)]; day(70.7, 74.5, (-14, -13, -7), -11, .6, .05); ken(74.62, -16, -7); day(74.9, 76.5, (-14, -7), -16, .4, .3)
O = 25.0; VO = 51.95
chan(51.65 + O, 55.3 + O, .43, BU, -4, -.1, .15)
for i in range(18): t = VO + .2 + 1.25 * i / 18; q = -.9 + 1.8 * rng.random(); P(t, "kinh" + str(1 + i % 2), -9 + i * .4, q, .9 + .4 * rng.random(), .6); i % 3 == 0 and P(t, "thet3", -12, q, 1.2, dai=.4); tram(t, -14 + .4 * i, 60, .4)
ran(VO + .2, 54.6, 110, -14, 1500, 6500, .6); lon(53.86, [("taiko1", -2, .85), ("kinh1", -5, .8)], -3, 46, 1.4); dap(52.1, 53.8, 126, 2, -9); ken(53.86, -9, -7); day(53.9, 56.6, (-10, -3, 2), -12, .1, .3)
# E. búng tay
O = 0.0; B = 81.75
nen("gioroi2", 80.3, 81.6, -26, .6, 900, ra=.3); lang(81.5, 81.742); P(B, "cay2", 3, .1, 2.4, .9, dai=.12); P(B, "tiepdat3", -2, .1, 2.6, .9, dai=.08); chuong(B + .01, 1760, -8, 1.8, .1, .9); lon(B + .06, [("no2", -7, .8)], -3, 50, 1.6); P(B + .1, "gioroi1", -5, 0, .7, .6, va=False, dai=1.6, vao=.1, ra=1.0)
for i in range(40): t = B + .4 + 1.6 * i / 40; q = -.9 + 1.8 * rng.random(); P(t, "kinh" + str(1 + i % 2), -14, q, 1.2 + .4 * rng.random(), .5, dai=.4); chuong(t, 1200 + 2400 * rng.random(), -14, .5, q)
nen("damdong1", 83.0, 87.0, -9, vao=.6, ra=.4); nen("damdong2", 83.4, 87.0, -9, vao=.5, ra=.4); chan(84.7, 86.9, .46, BU, -8, .1, .4)
day(82.4, 87.0, (-10, -3, 2, 6), -10, .8, .5); dap(83.4, 86.6, 132, 2, -9, True); ken(86.6, 2, -9)
noTo(24.5 + DG, -2, 0, .45, True, 34); noTo(81.75 + DG, -12, 0, 0, False, 24)
G = "giong/isolde2-"
VO_ = [(A1 + "105.wav", 1.9 - DG, 0, None), (G + "dong.mp3", 2.95, .13, 3.72), (G + "dong.mp3", 7.0, 4.5, 6.05), (G + "dong.mp3", 10.35, 7.5, None), (G + "khong.mp3", 12.2, .12, 4.8), (G + "khong.mp3", 17.85, 6.03, 6.95), (G + "khong.mp3", 19.15, 7.58, 8.8), (G + "khong.mp3", 22.55, 9.7, None),
  (F("The arena turns"), 4.2 + 22.88, 0, None), (A1 + "107.wav", 16.8 + 22.88, 0, None), (A1 + "108.wav", 24.4 + 22.88, 0, None), (A1 + "109.wav", 29.7 + 22.88, 0, None), (A1 + "110.wav", 59.1, 0, 1.17), (G + "tim.mp3", 60.75, .2, 2.2), (A1 + "110.wav", 68.95, 1.18, None), (G + "tim.mp3", 71.35, 3.5, 6.95), (G + "tim.mp3", 75.15, 7.78, None), (F("Take a good"), 76.7, 0, None), (A1 + "113.wav", 79.0, 0, None)]
VO_ = [(f, t + DG, a, b) for f, t, a, b in VO_]
for f, t, a, b in VO_: d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f])); print(os.path.basename(f), round(t, 2), "->", round(t + (min(b, d) if b else d) - a, 2))
r = tron("out/sfx_isolde3.wav", VO_, [(0, 95, ir(2.2, ((.09, .3), (.2, .25)), 7500), .65)], [(a + DG, b + DG, k) for a, b, k in [(8.35, 9.15, .4), (56.4, 58.8, .3), (75.0, 76.4, .4)]], tuple(t + DG for t in (9.95, 18.95, 22.05, 24.5, 24.66, 41.83, 43.93, 70.64, 81.75)) + (5.78, 6.78))
print({n: (r(t + DG - .06, .05), r(t + DG)) for n, t in (("băng", 8.2), ("nứt", 9.95), ("đấm5", 22.05), ("đá", 24.5), ("tan", 24.66), ("giáo", 41.83), ("búng", 81.75))})
