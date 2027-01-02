# Tiếng cho trận 4 "ZERO vs WREN" (Shadow-Wren, 66,42 s) -> out/sfx_wren.wav. Nhịp vỗ tay cũ (120 nhịp/phút) quay lại rồi im bặt ở 24,0 s.
import os, json; os.environ["DAI"] = "66.42"
from tiengkit import *
A1, A2 = "../../whatif/01-shadow/build/audio/", "../../whatif/01-shadow/build/audio2/"; d2 = json.load(open("../../whatif/01-shadow/timing2.json")); F = lambda s: A2 + [k for k, v in d2.items() if v["en"].startswith(s)][0] + ".wav"
KH, CH_, D0, NG, NAM, GI, RO, CUI, BON = .85, 2.95, 15.3, 24.0, 36.6, 38.05, 42.6, 59.9, 63.95
def day_(t, st, g, pan=0, d=.7): P(t, "keo" + str(rng.integers(1, 5)), g, pan, 2 ** (st / 12), .5, va=False, dai=d, ra=.25)
def votay(t, g, pan, p=1.0):                                 # một cái vỗ tay: nổ nhiễu rất ngắn
    n = int(.09 * SR); x = np.arange(n) / SR; y = loc(rng.standard_normal(n), 700 * p, 3800) * (np.exp(-x * 75) + .5 * np.exp(-np.abs(x - .011) * 400)); dat(t, y / np.abs(y).max() * .34, g, pan, "fx", .45)
nen("damdong1", 0, KH, -18, ra=.05); chan(.05, .8, .345, BU, -7, -.4, 0); LANG.append((KH - .05, KH - .004)); P(KH, "ao1", -2, 0, 1.4); day_(KH, 7, -2, -.2); day_(KH + .03, 14, -5, .2); tram(KH, -8, 70, .5); nen("gioroi2", KH, 15.2, -25, .7, 1200)
P(CH_, "ao3", -3, 0, 1.2); [day_(CH_ + .02 * i, s, -4, (-.3, .3)[i % 2]) for i, s in enumerate((3, 10, 15))]
for i in range(10): day_(3.95 + i * .06, (0, 3, 7, 10, 12, 15, 19, 22, 24, 27)[i], -10, -.8 + .17 * i, 1.0)
P(5.6, "gioroi1", -9, 0, .9, tu=.8, dai=2.0, vao=.7, ra=.4, va=False); [day_(8.0 + i * .17, (12, 15, 7, 19, 10, 22)[i], -14, .3 * (-1) ** i, .4) for i in range(6)]
P(12.72, "ao2", -8, 0, 1.3); day_(12.74, 12, -7); P(13.45, "ao1", -4, 0, 1.1)
# nhảy + vỗ tay
for i in range(int((NG - D0) / .5)):
    t = D0 + .5 * i; chan(t + .4, t + .45, 1, BU, -5, -.1 + .2 * (i % 2)); P(t, "ao" + str(1 + i % 3), -12, .2 * (-1) ** i, 1.4, dai=.25)
    if t > 17.55: votay(t, -3 + min(4, (t - 17.6) * 1.2), -.1)
    if t > 18.9: [votay(t + .012 * rng.random(), -12 + min(7, (t - 18.9) * 1.6) - 3 * rng.random(), -.9 + 1.8 * rng.random(), .8 + .4 * rng.random()) for _ in range(int(3 + min(16, (t - 18.9) * 4)))]
P(24.6, "tiepdat4", -20, 0); nen("gioroi2", NG, 35, -27, .6, 900)
for i in range(int((34.9 - 24.5) / .5) + 1): chan(24.7 + .5 * i, 24.75 + .5 * i, 1, BU, -9, 0)
P(27.45, "bongluot1", -10, 0, .9, .6); P(28.75, "ao3", -14, 0)
P(35.0, "muc1", -3, -.2, .9); P(35.1, "bongluot3", -5, -.2, .8); lon(NAM, [("namtay2", 3, .8), ("ao1", -2, 1.0)], -5, 60, .5); [day_(NAM + .01 * i, s, -5, -.2, .8) for i, s in enumerate((-5, 2, 7))]
nen("runso1", 36.7, GI - .1, -13, 1.2, bus="fx", vao=.6, ra=.03); P(37.5, "gioroi1", -8, -.2, 1.5, tu=1.0, dai=.5, vao=.4, ra=.02, va=False); LANG.append((GI - .09, GI - .005))
lon(GI, [("vung1", 3, .8), ("dam4", 0, .8), ("dapdat2", -2, .8)], 1, 50, 1.2, -.1); [day_(GI + .01 * i, s, 0, 0, 1.2) for i, s in enumerate((-12, -5, 0))]; P(GI + .15, "gioroi1", -3, 0, 1.3, tu=1.1, dai=2.2, vao=.05, ra=.8, va=False, pan2=.4)
for i in range(3): P(39.3 + i * 1.0, "vung" + str(2 + i), -5, .3 * (-1) ** i, .9, .5)
for i in range(16): P(39.4 + 3.0 * i / 16, "ao" + str(1 + i % 3), -13, .4 * (-1) ** i, 1.6 + .03 * i, .4, dai=.2)
LANG.append((RO - .05, RO - .004)); lon(RO, [("dapdat1", 1, .85), ("da2", -2, .9), ("sannut1", -5, 1.1)], 0, 50, 1.2, .2); P(RO + .1, "soi1", -12, .2); P(RO + .05, "damdong2", -7, 0, 1.05, .5, va=False, dai=1.6, vao=.05, ra=.7)
day_(46.85, 24, -4, 0, .9); P(46.86, "roi1", -14, 0, 2.2, dai=.2); P(47.7, "ao2", -13, 0)
[P(t, "ao" + str(1 + i % 3), -12, (-.5, .5, 0)[i % 3], .9, dai=.4) for i, t in enumerate((51.7, 52.2, 52.6, 52.8, 53.0))]
for i in range(14): P(55.2 + .1 * i, "ao" + str(1 + i % 3), -13, -.3 + .6 * rng.random(), 2.0 + .4 * rng.random(), dai=.15)
P(57.4, "ao3", -4, .2, 1.3); [day_(57.45 + i * .11, s, -8, .2, .5) for i, s in enumerate((0, 4, 7, 12, 16, 19))]; P(58.4, "bung3", -8, .2, 1.6, dai=.3)
P(CUI, "namtay1", -4, .1, 1.1); day_(CUI, -5, -5, .2); P(61.5, "keo2", -12, .2, .4, va=False, dai=1.1, vao=.4, ra=.4); P(62.6, "tiepdat3", -9, .2, 1.2)
lon(BON, [("taiko1", -1, .85), ("dapdat4", -7, .8)], -3, 46, 1.4); nen("damdong1", BON + .1, 66.42, -13, vao=.3, ra=.1)
# nhạc: dây giật kiểu múa rối; nhịp tay cũ
day(1.0, 3.0, (-14, -13), -16, .5, .1); day(5.6, 10.2, (-14, -7, -1), -14, 1.2, .8); day(10.4, 15.2, (-13, -7, -6), -15, .8, .1)
ME = (0, 7, 3, 7, -2, 5, 2, 5, 0, 7, 3, 10, 8, 7, 5, 2)
for i in range(int((NG - D0) / .25)): note(D0 + i * .25, ME[i % 16] - (12 if i % 4 == 0 else 0), -12 + (2 if i % 2 == 0 else 0), .4 * (-1) ** i); (i % 4 == 0) and trong(D0 + i * .25, -13, 1)
for i in range(8): note(30.9 + i * .5, ME[i], -15, .3 * (-1) ** i)
day(33.0, 37.95, (-14, -7, -2), -14, 1.6, .03); ken(GI, -12, -5); dap(GI + .3, RO - .1, 160, 0, -8, True); ken(RO, -12, -7); day(44.2, 46.8, (-10, -3, 4), -16, 1.2, .05); day(47.0, 50.5, (-5, -1, 4), -17, .8, 1.2)
for i in range(9): note(54.6 + i * .2, (0, 4, 7, 4, 0, 5, 9, 5, 12)[i], -13, .4 * (-1) ** i)
day(59.8, 63.8, (-12, -5, -1), -14, .8, .4); ken(BON, -9, -6); dap(BON + .15, 66.3, 132, 0, -11, True)
r = tron("out/sfx_wren.wav", [(A1 + "114.wav", .3, 0, None), (A1 + "115.wav", 10.5, 0, None), (A1 + "116.wav", 15.4, 0, None), (A1 + "117.wav", 23.2, 0, None), (F("She has your body"), 30.7, 0, None), (A1 + "119.wav", 35.1, 0, None), (A1 + "120.wav", 44.0, 0, None), (F("In the stands, a man"), 48.7, 0, None), (A1 + "122.wav", 54.6, 0, None), (A1 + "123.wav", 56.8, 0, None)], [(0, 70, ir(1.6, ((.16, .28), (.3, .16)), 4300), .55)], [(24.02, 24.7, .9), (47.0, 48.4, .2)], (KH, CH_, GI))
print({n: (r(t - .06, .05), r(t)) for n, t in (("khựng", KH), ("vỗ", 22.3), ("im", 24.2), ("giật", GI), ("rơi", RO))})
