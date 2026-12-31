# Tiếng cho trận 2 bản mới (Shadow-Bram2, 84,68 s) -> out/sfx_bram2.wav. Mốc giờ khớp TranBram2.tsx
import os; os.environ["DAI"] = "84.68"
import tiengkit as K
from tiengkit import *
O = 0.0; GC, DG = 47.2, 4.2; dc = lambda t: t + DG if t >= GC else t   # đoạn giằng co chèn thêm ở GC
_P, _tram, _nen, _note, _trong, _dap, _day, _ken, _lon, _chan = K.P, K.tram, K.nen, K.note, K.trong, K.dap, K.day, K.ken, K.lon, K.chan
def P(t, *a, **k): _P(dc(t + O), *a, **k)
def tram(t, *a, **k): _tram(dc(t + O), *a, **k)
def nen(n, a, b, *c, **k): _nen(n, dc(a + O), dc(b + O), *c, **k)
def note(t, *a, **k): _note(dc(t + O), *a, **k)
def trong(t, *a, **k): _trong(dc(t + O), *a, **k)
def dap(a, b, *c, **k): _dap(dc(a + O), dc(b + O), *c, **k)
def day(a, b, *c, **k): _day(dc(a + O), dc(b + O), *c, **k)
def ken(t, *a, **k): _ken(dc(t + O), *a, **k)
def lon(t, *a, **k): _lon(dc(t + O), *a, **k)
def chan(a, b, *c, **k): _chan(dc(a), dc(b), *c, **k)
def lang(a, b): LANG.append((dc(a + O), dc(b + O)))
A1, A2 = "../../whatif/01-shadow/build/audio/", "../../whatif/01-shadow/build/audio2/"
# --- A. Bram bước ra, từng bước nứt sàn
nen("gioroi2", 0, 9.4, -21, .7); nen("damdong1", 0, 5.6, -22, .8, 2500, ra=1.0); nen("hangtinh1", 2.5, 11.4, -20, .6, vao=2)
for i in range(8):
    t = .35 + i * .7; p = -.8 + .1 * i; lon(t, [("dapdat" + str(1 + i % 4), -1, .62), ("sannut" + str(1 + i % 2), -6, .95), ("da" + str(1 + i % 3), -11, .8)], -1, 40, 1.1, p); P(t + .12, "soi" + str(1 + i % 3), -13, p, 1.1, dai=.5); trong(t, -7, 1)
P(5.65, "sannut2", -4, -.2, .7); nen("damdong2", 5.8, 9.0, -17, .55, 1100, vao=.2, ra=.8)
for i in range(9): P(6.15 + i * .3, "ao" + str(1 + i % 3), -19, -.7 + .17 * i, 1.1, dai=.3)
day(0, 5.6, (-19, -12), -12, .4, .4); day(5.6, 11.5, (-18, -17, -11), -12, .5, .4); ken(5.62, -19, -6)
# --- B. kéo trời + Kneel (đồng hồ cũ)
O = 505 / 60; QUY = 7.0
P(3.1, "ao3", -8, -.1, .8); P(4.6, "gioroi1", -5, 0, .55, .6, va=False, dai=2.0, vao=1.3, ra=.1); nen("gioroi2", 4.4, 30.9, -16, .5, 1500, vao=1.0, ra=2); lang(5.04, 5.11)
lon(5.12, [("no2", 1, .7), ("dapdat4", 0, .7), ("taiko1", 0, .7)], 4, 38, 2.6); P(5.2, "sannut2", -4, -.1, .8); P(5.3, "thet1", -12, .4, .5, .7, va=False, dai=1.6, vao=.3, ra=.8)
lang(QUY - .1, QUY - .006); lon(QUY, [("no1", 2, .62), ("tuong4", 0, .7), ("taiko4", 2, .65)], 5, 34, 3.0); P(QUY + .05, "bongluot3", -4, 0, .4, .8); P(QUY + .1, "damdong2", -3, 0, .8, .6, va=False, dai=2.2, vao=.05, ra=1.0)
for i in range(26): P(QUY + .3 + 1.1 * (i / 26) ** .8, "dapdat" + str(1 + i % 4), -13 - 3 * rng.random(), -.9 + 1.8 * rng.random(), .9 + .4 * rng.random(), .5, dai=.4)
P(8.9, "damdong2", -5, 0, .75, .5, va=False, dai=1.3, vao=.05, ra=.4)
for i in range(12): P(9.0 + .4 * i / 12, "tiepdat" + str(1 + i % 4), -9, -.7 + 1.4 * i / 12, .8 + .3 * rng.random(), .3, dai=.3)
for d, q in ((0, .4), (.06, -.4), (.12, 0)): P(10.14 + d, "roi" + str(1 + int(d * 20) % 3), -5, q, 1.1, dai=.6); P(10.15 + d, "dapdat3", -5, q, .9); P(10.16 + d, "thet3", -14, q, 1.5, dai=.35)
for d, q in ((0, 0), (.05, -.5), (.1, .5)): P(11.1 + d, "cay2", -7, q, 1.3, dai=.4); P(11.1 + d, "bung2", -10, q, .8, dai=.4)
nen("damdong1", 11.5, 16.9, -20, .6, 1400); nen("damdong2", 13.3, 14.7, -14, .7, 2200, vao=.1, ra=.3); P(15.4, "ao1", -14, 0)
day(3.2, 5.05, (-14, -13, -7), -10, 1.6, .05); ken(5.14, -16, -4); ken(QUY + .02, -19, -2); day(8.2, 14.6, (-19, -12, -11), -12, 1, .6); [trong(t, -9, 1) for t in (9.0, 10.14, 11.1, 12.0, 12.9, 13.8)]
for i, s in enumerate((0, 7, 3, 7, 0, 8)): note(15.0 + i * .3, s - 2, -13, .4 * (-1) ** i)
O = 0.0
# --- C. ấn xuống hố, chôn, cười nhạo, bật lên
P(25.75, "ao3", -8, -.2, .8); day(25.4, 26.9, (-14, -13), -11, 1.2, .05); P(26.7, "gioroi1", -7, 0, .7, dai=.4, vao=.3, ra=.02, va=False)
for j, t in enumerate((26.9, 27.55)): lon(t, [("dapdat4", 1 + j, .65), ("sannut" + str(1 + j), 0, .85), ("tuong1", -4, .8)], 3, 38, 1.4, .2); P(t + .15, "soi" + str(1 + j), -9, .2, .9); trong(t, -3, 4)
lang(28.05, 28.144); lon(28.15, [("sapnha1", 2, .72), ("tuong4", 1, .62), ("no1", 0, .6)], 5, 32, 3.0, .2); ken(28.17, -21, -4)
for i in range(30): P(28.75 + .62 * i / 30 + .1 * rng.random(), "da" + str(1 + i % 3), -7 - 4 * rng.random(), .6 * rng.random(), .55 + .4 * rng.random(), .5, dai=.6)
lon(29.3, [("dapdat1", -1, .6), ("tuong2", -3, .6)], 1, 40, 1.4, .2); P(29.6, "soi3", -11, .3, .8)
for i in range(4): P(28.9 + i * .37, "dapdat3", -9, -.3 + .1 * i, .9, dai=.35)
nen("damdong2", 31.16, 32.3, -16, .7, 1800, vao=.08, ra=.2); day(29.6, 34.1, (-14, -7, -6), -15, .8, .3)
nen("runso1", 34.12, 34.5, -8, .8, bus="fx", vao=.3, ra=.02); P(34.45, "gioroi1", -3, .2, .9, dai=.36, vao=.3, ra=.02, va=False); lang(34.435, 34.494)
lon(34.5, [("no1", 3, .75), ("sapnha1", 0, .95), ("tuong3", 1, .8)], 5, 38, 2.6, .2); P(34.62, "vung1", 0, .2, .6, .4); ken(34.52, -12, -3)
for i in range(16): P(35.0 + 1.0 * rng.random(), "da" + str(1 + i % 3), -11 - 5 * rng.random(), -.9 + 1.8 * rng.random(), .7 + .5 * rng.random(), .4, dai=.5)
lon(35.35, [("dapdat2", 0, .7), ("tiepdat1", -2, .8)], 0, 46, 1.0, .1)
for i, s in enumerate((0, 7, 3, 7, 0, 8, 7, 3)): note(36.2 + i * .33, s - 2, -13, .4 * (-1) ** i)
P(38.2, "thet1", -15, 0, .5, .6, va=False, dai=1.6, vao=.5, ra=.5); chan(39.95, 40.85, .16, BU, -5, .1, -.1)
lon(41.15, [("dapdat4", 0, .85), ("sannut1", -3, 1)], 1, 44, 1.2, -.1); P(41.25, "vung1", 0, -.1, .55, .6); P(41.3, "gioroi1", -4, -.2, 1.1, va=False, dai=1.0, vao=.05, ra=.7)
# --- D. búa đá và cú đấm
nen("runso1", 42.3, 43.95, -13, .7, bus="fx", vao=.8, ra=.05)
for i in range(26): P(42.6 + 1.35 * (i / 26), "da" + str(1 + i % 3), -13 + i * .25, -.8 + 1.6 * rng.random(), .7 + .4 * rng.random(), .4, dai=.45)
lon(43.95, [("tuong1", 2, .7), ("da2", 1, .5), ("thet2", -8, .55)], 3, 40, 1.8, -.2); ken(43.97, -18, -5)
P(45.6, "vung1", -4, -.1, .38, .5); dap(44.2, 47.2, 132, -2, -9, True); nen("gioroi1", 47.2, 49.5, -16, .5, 900, vao=1.5, ra=.05); day(47.2, 49.5, (-14, -13, -7), -13, 2, .05); P(47.9, "ao2", -9, .1, .7); P(49.35, "vung1", 2, .1, .42, .4)
lang(49.5, 49.594); lon(49.6, [("no1", 3, .7), ("tuong3", 2, .7), ("dapdat4", 2, .6), ("thet1", -8, .45)], 6, 34, 2.4); P(49.65, "bung3", -3, .1, .7)
for i in range(11): P(50.08 + .6 * (i / 11), "sannut" + str(1 + i % 2), -9 + i * .7, -.2 + .05 * i, 1.0 + .06 * i, .5, dai=.35)
lang(50.68, 50.744); lon(50.75, [("no3", 3, .72), ("sapnha1", 1, .85), ("tuong4", 0, .8)], 5, 38, 2.6); ken(50.77, -9, -4)
for i in range(18): P(51.3 + 1.4 * rng.random(), "da" + str(1 + i % 3), -13 - 5 * rng.random(), -.9 + 1.8 * rng.random(), .7 + .5 * rng.random(), .5, dai=.5)
P(53.5, "het2", -8, -.1, .62, .5, dai=.9); P(53.75, "gioroi1", -7, -.1, 1.3, va=False, dai=.75, vao=.3, ra=.03); lang(54.49, 54.544)
lon(54.55, [("dapdat1", 3, .6), ("tuong2", 1, .7), ("no3", -2, .65)], 5, 36, 2.4, -.2); P(54.75, "sannut1", -4, -.3, .8); P(55.25, "thet3", -9, -.4, .7, dai=.6); ken(54.57, -14, -5)
# --- giằng co: chưởng từ dưới đất chặn búa (đồng hồ thật, không dời)
g = GC
K.P(g + .1, "gioroi1", -7, .1, .6, .5, va=False, dai=1.1, vao=.9, ra=.05); K.nen("bongluot1", g + .1, g + 1.2, -8, .5, bus="fx", vao=.6, ra=.05); K.nen("runso1", g + .3, g + 1.25, -9, .8, bus="fx", vao=.7, ra=.03); K.day(g, g + 1.2, (-19, -12, -7), -10, .9, .03); LANG.append((g + 1.17, g + 1.245))
K.lon(g + 1.25, [("no2", 2, 1.1), ("vung1", 3, .5)], 3, 46, 1.4, .1); K.P(g + 1.27, "gioroi1", 0, .1, 1.2, .5, va=False, dai=2.9, vao=.03, ra=.5); K.nen("gioroi2", g + 1.25, g + 3.9, -5, 1.2, bus="fx", vao=.03, ra=.4)
for i in range(120): t = i / 120 * 2.5; dat(g + 1.3 + t, np.sin(2 * np.pi * (92 + 26 * t) * np.arange(int(.06 * SR)) / SR) * np.hanning(int(.06 * SR)) * .22, -4, .1, "fx", .2)
K.lon(g + 1.5, [("no1", 2, .62), ("tuong4", 2, .7), ("thet1", -5, .55)], 5, 36, 2.6); K.ken(g + 1.52, -19, -3); K.nen("runso1", g + 1.5, g + 3.6, -6, .6, bus="fx", vao=.05, ra=.05); K.dap(g + 1.6, g + 3.45, 168, -2, -6, True)
[K.P(g + 1.8 + .28 * i, "sannut" + str(1 + i % 2), -8 + i, .1, .8, .5, dai=.4) for i in range(6)]; K.P(g + 2.35, "thet2", -8, -.2, .5, .6, va=False, dai=1.0, vao=.1, ra=.4)
LANG.append((g + 3.46, g + 3.515)); K.lon(g + 3.52, [("no3", 3, .7), ("tuong3", 1, .7), ("kinh1", -8, .6)], 5, 42, 2.0); K.P(g + 3.55, "vung1", 1, 0, .5, .6); K.ken(g + 3.54, -7, -4)
# --- E. bóng trườn và nuốt
nen("bongluot1", 56.0, 58.2, -12, .38, bus="fx", vao=.5, ra=.3); nen("bongluot1", 57.9, 59.8, -9, .3, bus="fx", vao=.3, ra=.25); P(56.3, "bongluot2", -11, .3, .6, .6); P(57.4, "bongluot2", -10, 0, .75, .6); P(58.2, "bongluot3", -8, -.2, .8, .6)
lon(58.9, [("muc1", 0, .6), ("dapdat3", -6, .7)], -1, 44, 1.4, -.2); P(59.75, "bongluot3", -5, -.2, .45, .7); tram(59.8, -4, 38, 1.4); day(55.8, 60.7, (-19, -18, -12), -11, 1.2, .3); nen("hangtinh1", 55.0, 72, -18, .7, vao=1, ra=2)
O = 1602 / 60; N10, N100, CHAM = 34.9, 36.4, 44.5
lon(N10, [("taiko1", 2, .75), ("sannut2", -1, .9), ("da3", -3, .7)], 2, 44, 1.6); lang(N100 - .1, N100 - .006); lon(N100, [("taiko4", 4, .6), ("tuong4", 1, .7), ("no2", 0, .65), ("sannut1", 0, .8)], 5, 34, 3.0); P(N100 + .1, "soi3", -7, 0, .8); nen("runso1", N100, 41.5, -19, .55, bus="fx", vao=.2, ra=1)
P(35.0, "het4", -11, -.1, .6, dai=.8); P(37.0, "gamgu1", -15, -.1, .75, va=False, dai=1.6, vao=.3, ra=.7); P(39.62, "dapdat3", -3, -.1, .75); P(39.65, "sannut2", -7, 0, 1.1, dai=.9); P(40.9, "cay2", -14, 0, .5, va=False, dai=.8, vao=.1, ra=.3); P(41.15, "bung1", -8, 0, .7, dai=.5)
P(CHAM, "bung2", -5, 0, .75, .5); tram(CHAM, -9, 48, .8); chan(46.0 + O, 47.9 + O, .345, BU, -3, .5, .1)
lon(48.02, [("taiko1", -3, .85), ("dapdat4", -8, .8)], -4, 46, 1.6); nen("damdong2", 48.05, 50.5, -14, vao=.15, ra=.12); nen("damdong1", 48.05, 50.5, -16, vao=.1, ra=.12)
for i in range(10): P(50.98 + i * .13, "keo" + str(1 + i % 4), -9, -.6 + .13 * i, 2 ** ((i * 2 % 7 + 12) / 12), .8, va=False, dai=.5, ra=.3)
nen("gioroi2", 50.45, 53.78, -26, .5, 900, ra=.4); [trong(t, -8 + 1.2 * i, 1) for i, t in enumerate((34.25, 35.3, 35.65, 35.95, 36.15))]; ken(N100, -21, -2); day(37.0, 45.6, (-14, -7, -2, 1), -13, 2, 1.8); [trong(t, -14, 1) for t in (38.6, 40.0, 41.6)]
ken(48.02, -9, -5); dap(48.2, 50.3, 138, 0, -10, True); day(50.45, 53.78, (-13, -7, -1), -12, .5, .5)
o1, G = 505 / 60, "giong/bram2-"
noTo(dc(50.75), -1); noTo(dc(50.75) + .62, -7, 0, .2, False); noTo(dc(54.55), -3, -.2)
VO = [(G + "vao.mp3", .4, 0, None), (A1 + "096.wav", 9.55, 0, 1.95), (A1 + "096.wav", 11.6, 2.1, None), (A1 + "097.wav", 6.3 + o1, 0, None), (A1 + "098.wav", 8.35 + o1, 0, None), (G + "chon.mp3", 30.1, 0, None), (A2 + "ddf44303df.wav", 36.3, 0, None), (G + "khong.mp3", 39.95, 0, None), (A1 + "100.wav", 42.4, 0, 2.45), (G + "bua.mp3", 45.1, 0, 2.05), (G + "bua.mp3", 47.25, 2.25, 4.1), (G + "bua.mp3", 52.0, 5.45, None), (A1 + "101.wav", 57.7, 0, None), (A1 + "102.wav", 38.8 + O, 0, None), (A2 + "03d4584630.wav", 46.1 + O, 0, None), (A1 + "104.wav", 48.2 + O, 0, None)]
VO = [(f, dc(t), a, b) for f, t, a, b in VO]
for f, t, a, b in VO: d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f])); print(os.path.basename(f), round(t, 2), "->", round(t + (min(b, d) if b else d) - a, 2))
r = tron("out/sfx_bram2.wav", VO, [(0, 90, ir(1.8, ((.16, .28), (.31, .2)), 4000), .6)], [(dc(a), dc(b), k) for a, b, k in [(13.2 + o1, 14.6 + o1, .2), (43.0 + O, 45.8 + O, .45), (45.8 + O, 47.9 + O, .35), (32.4, 34.1, .3)]], tuple(dc(t) for t in (5.12 + o1, QUY + o1, 28.15, 34.5, 49.6, 50.75, 54.55, N10 + O, N100 + O)) + (GC + 1.5, GC + 3.52))
print({n: (r(dc(t) - .06, .05), r(dc(t))) for n, t in (("quỳ", QUY + o1), ("hố", 28.15), ("bật", 34.5), ("đấm", 49.6), ("nát", 50.75), ("rơi", 54.55), ("x100", N100 + O))})
