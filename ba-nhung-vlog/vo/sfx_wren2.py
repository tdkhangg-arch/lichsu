# Tiếng cho trận 4 bản mới (Shadow-Wren2, 73,77 s) -> out/sfx_wren2.wav. Mốc giờ khớp TranWren2.tsx
import os; os.environ["DAI"] = "73.77"
import tiengkit as K
from tiengkit import *
O = 0.0
_P, _tram, _nen, _note, _trong, _dap, _day, _ken, _lon, _chan = K.P, K.tram, K.nen, K.note, K.trong, K.dap, K.day, K.ken, K.lon, K.chan
def P(t, *a, **k): _P(t + O, *a, **k)
def tram(t, *a, **k): _tram(t + O, *a, **k)
def nen(n, a, b, *c, **k): _nen(n, a + O, b + O, *c, **k)
def note(t, *a, **k): _note(t + O, *a, **k)
def trong(t, *a, **k): _trong(t + O, *a, **k)
def dap(a, b, *c, **k): _dap(a + O, b + O, *c, **k)
def day(a, b, *c, **k): _day(a + O, b + O, *c, **k)
def ken(t, *a, **k): _ken(t + O, *a, **k)
def lon(t, *a, **k): _lon(t + O, *a, **k)
def lang(a, b): LANG.append((a + O, b + O))
def day_(t, st, g, pan=0, d=.7): P(t, "keo" + str(rng.integers(1, 5)), g, pan, 2 ** (st / 12), .5, va=False, dai=d, ra=.25)
def dao(t, g=0, pan=0, p=1.0):                               # tiếng thép rung của chân dao
    n = int(.9 * SR); x = np.arange(n) / SR; y = sum(a * np.sin(2 * np.pi * f * p * x + i) * np.exp(-x * k) for i, (f, a, k) in enumerate(((2140, 1, 9), (3370, .7, 12), (5230, .5, 16), (7410, .3, 22)))); y *= np.minimum(1, x / .001); dat(t + O, y * .13, g, pan, "fx", .5)
A1, A2, G = "../../whatif/01-shadow/build/audio/", "../../whatif/01-shadow/build/audio2/", "giong/wren2-"
TAY, CHAN, G1, V1, V2, LEN, DAPD, DET, D0, D1, GI, RO = 10.0, 12.0, 18.15, 19.12, 21.2, 22.75, 25.44, 28.3, 32.7, 38.2, 51.8, 56.35
# A. vua rối
nen("damdong1", 0, 9.6, -21, .8, 1800, vao=.4); nen("gioroi2", 0, 18, -25, .7, 1200)
for i in range(5): P(2.8 + i * .07, "ao" + str(1 + i % 3), -12, .1, 1.7, dai=.25); day_(3.36 + i * .03, (0, 5, 8, 12, 17)[i], -6, .1)
P(3.45, "cay2", -6, .1, 1.1, dai=.4); P(4.4, "bung1", -12, .1, .8, dai=.4); P(4.95, "ao1", -7, .1, 1.3); day_(4.98, 12, -8, .1)
for i, t in enumerate((6.02, 6.6, 7.1, 7.6, 8.4)): P(t, "ao" + str(1 + i % 3), -7, .1, 1.3); P(t + .05, "cay1", -14, .1, 1.5, dai=.25); [day_(t + .02 * j, s, -9, .2 * (-1) ** j, .5) for j, s in enumerate(((0, 7), (3, 10), (0, 8), (5, 12), (-5, 2))[i])]; P(t + .16, "buoc1", -14, .1, dai=.2)
ME = (0, 7, 3, 7, -2, 5, 2, 5, 0, 7, 3, 10, 8, 7, 5, 2)
for i in range(11): note(5.75 + i * .25, ME[i % 16], -11 + (2 if i % 2 == 0 else 0), .4 * (-1) ** i); i % 2 == 0 and trong(5.75 + i * .25, -13, 1)
day(.2, 3.3, (-14, -13), -15, .6, .1)
# B. trói
P(9.6, "vung2", -4, -.1, 1.3); lang(TAY - .05, TAY - .004); P(TAY, "ao1", -2, 0, 1.4); day_(TAY, 7, -2, -.2); day_(TAY + .03, 14, -5, .2); tram(TAY, -8, 70, .5); P(CHAN, "ao3", -3, 0, 1.2); [day_(CHAN + .02 * i, s, -4, .3 * (-1) ** i) for i, s in enumerate((3, 10, 15))]; P(12.7, "keo2", -10, 0, .45, va=False, dai=1.2, vao=.3, ra=.4)
day(9.4, 12.8, (-19, -12), -14, .4, .3); day(12.9, 18.0, (-13, -7, -6), -14, .8, .1); P(17.6, "keo3", -5, -.1, .4, va=False, dai=.6, vao=.4, ra=.05)
# C. quăng quật
def quang(t0, t1, p0, p1): P(t0 + .05, "vung1", 0, p0, .8, .5); P(t0 + .15, "gioroi1", -4, p0, 1.3, tu=.7, dai=t1 - t0, vao=.15, ra=.03, va=False, pan2=p1); [day_(t0 + .02 * i, s, -6, p0) for i, s in enumerate((-12, -5))]
quang(G1, V1, 0, .7); lang(V1 - .05, V1 - .004); lon(V1, [("tuong1", 3, .75), ("sapnha1", -2, 1.1), ("dam4", 0, .7)], 4, 40, 1.8, .6); P(V1 + .2, "soi1", -6, .6)
quang(19.95, V2, .7, -.7); lang(V2 - .05, V2 - .004); lon(V2, [("tuong2", 3, .7), ("sapnha2", -2, 1.0), ("dam3", 0, .7)], 5, 38, 1.9, -.6); P(V2 + .2, "soi2", -6, -.6)
nen("runso1", 21.9, 22.75, -5, .7, bus="fx", vao=.1, ra=.1); [P(21.95 + i * .09, "da" + str(1 + i % 3), -6, -.6 + .06 * i, .8, dai=.4) for i in range(9)]
lon(LEN, [("vung3", 2, .6), ("no3", -5, 1.0)], -2, 56, .8, -.1); P(LEN + .1, "gioroi1", -3, 0, 1.0, va=False, dai=1.5, vao=.05, ra=.9); lang(24.25, 24.7)
P(24.76, "vung1", 1, 0, .6, .5); P(24.8, "gioroi1", -1, 0, .8, tu=.9, dai=.62, vao=.3, ra=.02, va=False); lang(DAPD - .06, DAPD - .005)
lon(DAPD, [("no1", 3, .62), ("tuong4", 2, .6), ("dapdat4", 2, .6), ("sannut1", 0, .8)], 6, 32, 3.0, -.1); P(DAPD + .15, "sapnha1", -4, -.1, .8, .6, va=False, dai=2.0, ra=1.0); nen("damdong2", DAPD + .1, 28.0, -14, .8, 2400, vao=.1, ra=.8)
dap(17.95, 24.2, 156, -2, -7, True); [ken(t, s, -5) for t, s in ((V1 + .02, -14), (V2 + .02, -19), (DAPD + .02, -21))]
# D. dệt nhện
for i in range(46): t = DET + .1 + 2.9 * i / 46; day_(t, (0, 1, 3, 6, 7, 10, 12, 15)[i % 8] - 5 + 5 * i // 46, -12 + 4 * i / 46, .7 * (-1) ** i, .3); i % 2 and P(t, "ao" + str(1 + i % 3), -14, -.5 + rng.random(), 1.8, dai=.15)
for i in range(8): t = 29.75 + .13 * i; dao(t, -4, -.6 + .17 * i, .7 + .06 * i); P(t, "namtay1", -8, -.6 + .17 * i, .7, dai=.3)
nen("runso1", 30.6, 31.8, -9, .55, bus="fx", vao=.7, ra=.2); lon(31.6, [("dapdat1", 0, .6), ("tuong3", -4, .7)], 2, 40, 1.4, -.1); P(32.05, "thet2", -3, -.1, .55, .7, va=False, dai=.65, vao=.05, ra=.2); P(32.05, "gamgu2", -6, -.1, .6, va=False, dai=.7, vao=.05, ra=.2); lon(32.7, [("dapdat4", 1, .7)], 1, 44, 1.0); dao(32.7, 0)
day(28.3, 32.0, (-19, -18, -13, -12), -9, 1.8, .1); ken(32.72, -18, -3)
# E. đâm tới tấp: khớp NHAT trong TranWren2.tsx
NH = [32.95, 33.32, 33.66, 33.98, 34.28] + [34.5 + (n - 5) * (D1 - 34.5) / 39 for n in range(5, 44)]
for n, t in enumerate(NH):
    p = (.35, -.35, .15, .4, -.2)[n] if n < 5 else -.6 + 1.2 * rng.random(); g = 0 if n < 5 else -4 - 3 * rng.random() - (5 if 36.4 < t < 38.1 else 0)
    P(t - .02, "vung" + str(1 + n % 4), -8 + g, p, 1.5, dai=.2); P(t, "dapdat" + str(1 + n % 4), 0 + g, p, .85, dai=.5); P(t, "da" + str(1 + n % 3), -5 + g, p, 1.0, dai=.35); dao(t, -2 + g, p, .9 + .25 * rng.random()); tram(t, -8 + g, 60, .4)
dap(32.9, 38.1, 168, -4, -7, True); nen("damdong2", 36.4, 38.3, -13, .75, 1500, vao=.1, ra=.3); nen("gioroi2", 35.0, 43.5, -15, .5, 900, vao=1, ra=2)
for i, t in enumerate((36.7, 37.0, 37.5, 37.9)): P(t, "het" + str(1 + i % 4), -14, -.5 + .3 * i, 1.4, dai=.3)
P(D1 + .35, "dam1", -9, 0, .55, .9); tram(D1 + .35, -6, 44, 1.4); P(D1 + .75, "sapnha2", -8, 0, .6, .8, va=False, dai=1.8, vao=.05, ra=1.2); P(D1 + .8, "tuong1", -8, 0, .55, .9)
for i in range(5): P(39.6 + i * .5, "soi" + str(1 + i % 3), -20, -.4 + .2 * i, 1.0, dai=.4)
# F. ngáp
P(43.6, "thoi2", -8, 0, .55, .3, va=False, dai=1.7, vao=.7, ra=.6); [note(42.0 + i * .42, (0, 7, 3, 7, 0, 8, 7, 3, 0, 7)[i], -14, .4 * (-1) ** i) for i in range(10)]; P(46.0, "thet3", -8, 0, .9, dai=.4); lon(46.02, [("taiko1", -4, .9)], -6, 50, .7)
# G. bóng gỡ tơ, bắn ngược
P(47.0, "muc1", -3, -.2, .9); P(47.1, "bongluot3", -5, -.2, .8)
for i in range(8): t = 48.7 + .2 * i; day_(t, (12, 10, 8, 7, 5, 3, 2, 0)[i], -4, -.2 + .05 * i, .4); P(t, "ao" + str(1 + i % 3), -8, -.2, 1.5, dai=.2)
P(50.6, "keo3", -6, -.2, .4, va=False, dai=.3, vao=.2, ra=.03); lon(50.93, [("vung1", 3, .8), ("ao3", 0, .8)], -4, 60, .5, -.2); [day_(50.94 + .02 * i, s, -3, -.2 + .05 * i, .9) for i, s in enumerate((-5, 0, 7, 12, 19))]; P(51.0, "gioroi1", -5, -.2, 1.5, va=False, dai=.45, vao=.05, ra=.1, pan2=.1)
for i in range(12): P(51.3 + .32 * i / 12, "ao" + str(1 + i % 3), -7, .1 * (-1) ** i, 1.5 + .04 * i, .4, dai=.15)
day(46.9, 50.8, (-14, -7, -2), -14, 1.4, .1); lang(GI - .07, GI - .005); lon(GI, [("vung1", 3, .8), ("dam4", 0, .8), ("dapdat2", -2, .8)], 1, 50, 1.2, -.1); [day_(GI + .01 * i, s, 0, 0, 1.2) for i, s in enumerate((-12, -5, 0))]; P(GI + .15, "gioroi1", -3, 0, 1.3, tu=1.1, dai=2.2, vao=.05, ra=.8, va=False, pan2=.4)
ken(GI, -12, -5); dap(GI + .3, RO - .1, 160, 0, -8, True); [P(53.05 + i, "vung" + str(2 + i), -5, .3 * (-1) ** i, .9, .5) for i in range(3)]; [P(53.15 + 3.0 * i / 16, "ao" + str(1 + i % 3), -13, .4 * (-1) ** i, 1.6 + .03 * i, .4, dai=.2) for i in range(16)]
lang(RO - .05, RO - .004); lon(RO, [("dapdat1", 1, .85), ("da2", -2, .9), ("sannut1", -5, 1.1)], 0, 50, 1.2, .2); P(RO + .1, "soi1", -12, .2); P(RO + .05, "damdong2", -7, 0, 1.05, .5, va=False, dai=1.6, vao=.05, ra=.7); ken(RO, -12, -7)
# H. vua tỉnh, giấy tờ, nơ, cúi chào
O = 13.75; day(44.2, 46.8, (-10, -3, 4), -16, 1.2, .05); day_(46.85, 24, -4, 0, .9); P(46.86, "roi1", -14, 0, 2.2, dai=.2); P(47.7, "ao2", -13, 0)
O = 7.35; CUI, BON = 59.9, 63.95
for i in range(14): P(55.2 + .1 * i, "ao" + str(1 + i % 3), -13, -.3 + .6 * rng.random(), 2.0 + .4 * rng.random(), dai=.15)
P(57.4, "ao3", -4, .2, 1.3); [day_(57.45 + i * .11, s, -8, .2, .5) for i, s in enumerate((0, 4, 7, 12, 16, 19))]; P(58.4, "bung3", -8, .2, 1.6, dai=.3); P(CUI, "namtay1", -4, .1, 1.1); day_(CUI, -5, -5, .2); P(61.5, "keo2", -12, .2, .4, va=False, dai=1.1, vao=.4, ra=.4); P(62.6, "tiepdat3", -9, .2, 1.2)
lon(BON, [("taiko1", -1, .85), ("dapdat4", -7, .8)], -3, 46, 1.4); nen("damdong1", BON + .1, 66.42, -13, vao=.3, ra=.1); [note(54.6 + i * .2, (0, 4, 7, 4, 0, 5, 9, 5, 12)[i], -13, .4 * (-1) ** i) for i in range(9)]; day(59.8, 63.8, (-12, -5, -1), -14, .8, .4); ken(BON, -9, -6); dap(BON + .15, 66.3, 132, 0, -11, True)
O = 0.0
noTo(DAPD, -4); noTo(GI, -4, -.1, .1); noTo(RO, -2, .3)
VO = [(G + "vua.mp3", .3, .1, 4.3), (G + "vua.mp3", 5.75, 5.5, None), (A1 + "114.wav", 9.3, 0, 3.55), (A1 + "115.wav", 12.9, .1, None), (G + "nem.mp3", 17.6, 0, None), (G + "nhen.mp3", 28.35, .15, 3.45), (G + "nhen.mp3", 37.0, 4.4, 5.95), (G + "nhen.mp3", 41.5, 7.05, 9.75), (G + "nhen.mp3", 44.7, 10.38, None), (A1 + "119.wav", 48.6, 0, None), (A1 + "120.wav", 57.75, 0, None), (A1 + "122.wav", 61.95, 0, None), (A1 + "123.wav", 64.15, 0, None)]
for f, t, a, b in VO: d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f])); print(os.path.basename(f), round(t, 2), "->", round(t + (min(b, d) if b else d) - a, 2))
r = tron("out/sfx_wren2.wav", VO, [(0, 80, ir(1.7, ((.16, .28), (.3, .16)), 4300), .55)], [(24.2, 24.72, .6), (39.4, 41.4, .4), (60.75, 61.7, .2)], (V1, V2, DAPD, GI))
print({n: (r(t - .06, .05), r(t)) for n, t in (("đông", V1), ("tây", V2), ("đất", DAPD), ("đâm", 34.28), ("giật", GI), ("rơi", RO))})
