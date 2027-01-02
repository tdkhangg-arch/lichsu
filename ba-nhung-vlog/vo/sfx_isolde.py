# Tiếng cho trận 3 "ZERO vs ISOLDE" (Shadow-Isolde, 55,34 s) -> out/sfx_isolde.wav. Ý chính: âm thanh bị đóng băng lúc 2,95 s; sau đó thế giới chỉ còn tiếng băng.
import os, json; os.environ["DAI"] = "55.34"
from tiengkit import *
A1, A2 = "../../whatif/01-shadow/build/audio/", "../../whatif/01-shadow/build/audio2/"; d2 = json.load(open("../../whatif/01-shadow/timing2.json")); F = lambda s: A2 + [k for k, v in d2.items() if v["en"].startswith(s)][0] + ".wav"
MOC, BAN, TRUNG, VOG, MO, GO, VO = 4.35, 13.45, 18.95, 21.05, 38.25, 43.3, 51.95
def chuong(t, f, g, d=1.4, pan=0, v=.6):                    # tiếng pha lê: vài bội âm lệch, tắt nhanh
    n = int(d * SR); x = np.arange(n) / SR; y = sum(a * np.sin(2 * np.pi * f * r * x + r) * np.exp(-x * k / d) for r, a, k in ((1, 1, 4.5), (2.76, .5, 7), (5.4, .28, 10), (8.9, .12, 14))); y *= np.minimum(1, x / .0015); dat(t, y * .16, g, pan, "fx", v)
def ran(t0, t1, n, g, f0=2600, f1=5200, v=.5):             # nứt li ti
    for i in range(n): chuong(t0 + (t1 - t0) * rng.random(), f0 + (f1 - f0) * rng.random(), g - 5 * rng.random(), .12 + .2 * rng.random(), -.9 + 1.8 * rng.random(), v)
nen("damdong1", 0, 2.95, -13, vao=.1, ra=.05); nen("gioroi2", 0, 2.95, -20, .8, ra=.05); chan(.05, 1.7, .345, BU, -7, .6, .3); ran(.4, 2.9, 40, -20); P(2.4, "thoi1", -9, -.1, .8, va=False, dai=.55, vao=.15, ra=.05)
# câm lặng, chỉ còn nứt li ti
ran(3.0, 4.2, 26, -19, 3200, 7000); tram(2.95, -10, 40, 1.4)
for i in range(16): t = MOC + .07 * (i % 9) + .2 + .25 * (i / 16); q = -.9 + 1.8 * rng.random(); P(t, "da" + str(1 + i % 3), -10, q, 1.3 + .3 * rng.random(), .5, dai=.5); chuong(t + .1, 700 + 90 * (i % 7), -9, 1.8, q)
lon(MOC + .3, [("sannut1", 1, 1.1), ("dapdat4", -3, .8)], -1, 46, 1.8); nen("hangtinh1", 4.4, 51.9, -22, 1.6, 6000, 500, vao=1.0, ra=.4)
for i in range(22): chuong(6.45 + i * .034, 900 * 2 ** ((i * 2 % 12) / 12 + i // 12 * .5), -13, .7, -.9 + 1.8 * i / 22)
for i in range(30): t = 8.4 + 1.0 * i / 30; P(t, "vung" + str(1 + i % 4), -20, -.9 + 1.8 * rng.random(), 1.8 + .5 * rng.random(), .4, dai=.25); chuong(t, 1500 + 1500 * rng.random(), -17, .5, -.8 + 1.6 * rng.random())
P(10.0, "cuoi2", -99, 0); P(12.95, "ao1", -9, 0, 1.2); LANG.append((BAN - .1, BAN - .01))
P(BAN + .05, "vung2", 0, 0, 1.1, .4); nen("gioroi2", BAN, 16.4, -9, 1.5, bus="fx", vao=.1, ra=.3)
for i in range(64): t = BAN + .5 + 2.45 * i / 64; q = -.9 + 1.8 * rng.random(); P(t, "tiepdat" + str(1 + i % 4), -11 + 2 * rng.random(), q, 1.3 + .4 * rng.random(), .4, dai=.25); (i % 2 == 0) and chuong(t, 1200 + 1800 * rng.random(), -14, .4, q)
for t in (14.5, 15.06, 15.55): P(t, "ao" + str(1 + int(t * 7) % 3), -3, 0, 1.1); P(t + .05, "vung3", -5, .2, 1.4)
P(16.2, "tiepdat2", -4, 0, .9)
P(17.2, "gioroi1", -7, -.5, 1.4, tu=.6, dai=1.7, vao=.6, ra=.02, va=False, pan2=0); LANG.append((TRUNG - .06, TRUNG - .004)); P(TRUNG, "dam1", 0, 0, 1.1, .5); [chuong(TRUNG, f, -1, 2.6, 0, .9) for f in (1318, 1975)]; tram(TRUNG, -4, 60, .8)
ran(20.6, VOG, 34, -11, 2200, 6500); LANG.append((VOG - .035, VOG - .004)); lon(VOG, [("kinh1", 2, 1.15), ("kinh2", 0, 1.3)], -9, 70, .5); ran(VOG, VOG + 1.1, 46, -10, 1800, 6500)
for t in (22.7, 23.05): P(t, "ao2", -9, .1, 1.5, dai=.3)
for i, t in enumerate((25.1, 25.75, 26.5, 27.15, 28.0)): q = (-.5, .5, -.3, .3, -.6)[i]; P(t - .02, "vung1", -8, q, 1.6, dai=.3); P(t, "namtay1", 0, q, .9, .3); P(t, "dam3", -7, q, 1.3, dai=.3); chuong(t, 880 * (1 + .12 * i), -9, .7, q); P(t - .2, "bongluot" + str(1 + i % 3), -11, q, 1.1, .5)
for i in range(6): P(26.05 + i * .16, "ao" + str(1 + i % 3), -15, 0, 2.0, dai=.14)
[chuong(28.52 + i * .05, f, -8, 1.6, 0) for i, f in enumerate((1568, 2349, 3136))]
for i in range(9): chuong(33.8 + i * .32, 1046 * 2 ** (-i / 12), -17, .9, .7 - .15 * i)
P(37.0, "muc1", -8, 0, .8); P(37.47, "bongluot3", -4, 0, .6, .8); P(MO + .02, "muc2", -3, .1, .9); P(MO + .1, "bongluot2", -3, .1, .7); [chuong(39.32, f, -7, 1.6) for f in (659, 988)]
LANG.append((GO - .12, GO - .004)); P(GO, "bung1", -3, .3, 1.5, dai=.3); [chuong(GO, f, 0, 3.0, .2, 1.0) for f in (1046, 1568, 2637)]
for i in range(24): P(44.35 + 1.6 * i / 24, "vung" + str(1 + i % 4), -14 + i * .25, -.9 + 1.8 * rng.random(), 1.0 + .5 * rng.random(), .5, dai=.4)
lon(46.15, [("sannut2", 0, 1.2), ("tiepdat1", -2, .9), ("da2", -2, 1.0)], -3, 50, 1.2); [chuong(46.16, f, -5, 2, .1) for f in (784, 1175)]
for i in range(26): t = 46.8 + 3.0 * i / 26; P(t, "sannut" + str(1 + i % 2), -17, .3 * (rng.random() - .5), 1.8, .4, dai=.22); chuong(t, 900 + 60 * i, -16, .5, .3 * (-1) ** i)
P(49.95, "tiepdat3", -6, 0, 1.4, dai=.3)
chan(51.65, 55.2, .43, BU, -4, -.1, .15)
for i in range(18): t = VO + .2 + 1.25 * i / 18; q = -.9 + 1.8 * rng.random(); P(t, "kinh" + str(1 + i % 2), -9 + i * .4, q, .9 + .4 * rng.random(), .6); i % 3 == 0 and P(t, "thet3", -12, q, 1.2, dai=.4); tram(t, -14 + .4 * i, 60, .4)
ran(VO + .2, 54.6, 110, -14, 1500, 6500, .6); nen("damdong2", 53.3, 55.34, -12, vao=.6, ra=.1); lon(53.86, [("taiko1", -2, .85), ("kinh1", -5, .8)], -3, 46, 1.4)
# nhạc: thưa, lạnh; dây nhón trong đoạn hài
day(0, 2.95, (-12, -5, 2), -12, .4, .03)
for i, s in enumerate((0, 7, 12, 14, 19)): chuong(4.4 + i * .3, 523 * 2 ** (s / 12), -12, 2.4, .2 * (-1) ** i)
day(6.2, 13.4, (-10, -3, 4, 9), -15, 1.6, .05); [trong(t, -10 + i, 1) for i, t in enumerate((11.5, 12.0, 12.5, 12.9, 13.15))]; dap(BAN + .02, 16.3, 160, 2, -8, True); ken(TRUNG, -14, -9)
day(16.8, 18.9, (-14, -13), -13, .5, .02)
for i, s in enumerate((0, 7, 3, 7, 0, 8, 7, 3, 0, 7, 3, 10, 7, 5, 3, 0)): note(22.5 + i * .375, s + 2, -12, .4 * (-1) ** i)
day(29.6, 36.8, (-10, -3, 5), -15, 1.4, .6); day(36.9, 43.1, (-14, -13, -2), -14, 1.0, .05); ken(39.3, -13, -10); day(43.5, 46.1, (-12, -6, 0, 6), -11, 2.2, .03); ken(46.15, -16, -6); day(46.3, 51.6, (-14, -7, -1), -14, 1.4, 1.0); dap(52.1, 53.8, 126, 2, -9); ken(53.86, -9, -7); day(53.9, 55.34, (-10, -3, 2), -12, .1, .1)
r = tron("out/sfx_isolde.wav", [(A1 + "105.wav", .4, 0, None), (F("The arena turns"), 4.2, 0, None), (A1 + "107.wav", 16.8, 0, None), (A1 + "108.wav", 24.4, 0, None), (A1 + "109.wav", 29.7, 0, None), (A1 + "110.wav", 37.0, 0, None), (F("You tap the ice"), 41.8, 0, None), (F("Take a good"), 51.7, 0, None), (A1 + "113.wav", 54.0, 0, None)], [(0, 2.95, ir(1.5, ((.16, .28),), 4200), .5), (2.95, 60, ir(2.6, ((.09, .3), (.2, .25)), 8500), .75)], [(2.95, 4.25, .3), (33.6, 36.9, .2), (50.2, 51.9, .5)], (TRUNG, VOG, GO))
print({n: (r(t - .06, .05), r(t)) for n, t in (("mọc", MOC + .3), ("mưa", 14.4), ("trúng", TRUNG), ("gãy", VOG), ("gõ", GO), ("quay", 46.15), ("vỡ", 53.0))})
