# Tiếng cho phần mở màn (Shadow-MoDau, 64,65 s) -> out/sfx_modau.wav. Mốc khớp MoDau.tsx
import os, subprocess; os.environ["DAI"] = "64.65"
import tiengkit as K; from tiengkit import *
KU, DV, DD, DB, DT = 5.2, 20.8, 5.2, 25.65, 25.25; OFF = [0.0]; dat0 = K.dat
def dat(t, *a, **k): dat0(t + OFF[0], *a, **k)
K.dat = dat
A1, A2 = "../../whatif/01-shadow/build/audio/", "../../whatif/01-shadow/build/audio2/"
G0, G1, G2, GB, GC, GD, KC, TB, KS, VUOT = .25, 4.3, 11.35, 13.85, 21.7, 29.0, 16.85, 24.35, 25.05, 26.12   # giờ thật
G3, G4, G5, G6, DAY, RAC, DEN = 17.2, 23.8, 27.9, 33.3, 21.55, 34.25, 36.55                        # giờ cũ
def chuong(t, f, g, d=1.2, pan=0): x = np.arange(int(d * SR)) / SR; dat(t, (np.sin(2 * np.pi * f * x) + .45 * np.sin(2 * np.pi * f * 2.76 * x) * np.exp(-x * 6) + .2 * np.sin(2 * np.pi * f * 5.4 * x) * np.exp(-x * 14)) * np.exp(-x * 4.5 / d) * np.minimum(1, x / .002) * .12, g, pan, "fx", .6)
def tich(t, g, p=1.0): x = np.arange(int(.05 * SR)) / SR; dat(t, (loc(rng.standard_normal(len(x)), 1800, 7000) * np.exp(-x * 190) + .5 * np.sin(2 * np.pi * 1450 * p * x) * np.exp(-x * 120)) * .22, g, 0, "fx", .3)
def coi(t0, t1, g, f=880, hut=False):                          # còi hơi nước
    n = int((t1 - t0) * SR); x = np.arange(n) / SR; u = x / (t1 - t0); fr = f * (1 + .05 * np.minimum(1, x / .12) - (.55 * u ** 1.5 if hut else 0)); ph = 2 * np.pi * np.cumsum(fr) / SR; y = (np.sin(ph) + .6 * np.sin(1.26 * ph) + .3 * np.sin(2 * ph)) * .12 + loc(rng.standard_normal(n), 1500, 7000) * .07; y *= np.minimum(1, x / .04) * np.minimum(1, (t1 - t0 - x) / .12) * (1 - .8 * u if hut else 1); dat(t0, y, g, .1, "fx", .6)
def cuoi(t0, t1, g, n):                                        # tiếng cười lẻ rải trên nền đám đông
    for i in range(n): P(t0 + (t1 - t0) * (i + rng.random()) / n, "cuoi" + str(rng.integers(1, 4)), g + 4 * rng.random() - 3, 1.5 * (rng.random() - .5), .85 + .5 * rng.random(), .5, va=False, dai=1.5, ra=.3)
def rangrun(t0, t1, g):                                        # răng va lập cập của những cái bóng
    t = t0
    while t < t1: tich(t, g + 4 * rng.random() - 4, 1.2 + .8 * rng.random()); t += .055 + .03 * rng.random()
def tim(t, g): tram(t, g, 50, .5); tram(t + .2, g - 4, 44, .5)     # nhịp tim
def chop(t, g=0):                                              # chớp mắt: thế giới bị bịt lại nửa nhịp, một tiếng thịch trầm, rồi gió lùa vào
    LANG.append((t - .1, t + .04)); tram(t - .02, -5 + g, 42, .6); P(t + .05, "gioroi1", -9 + g, 0, 1.5, va=False, dai=.45, vao=.05, ra=.35)
DO = 47.1; CHOP = [KU, KU + 13.85, KU + 22.0, KU + 28.95, KU + 33.7]
# 0. đang rơi: gió, tim đập
nen("gioroi2", .15, 5.15, -7, .75, vao=.6, ra=.05); nen("gioroi1", .3, 5.15, -13, .55, vao=1.0, ra=.05); nen("hangtinh1", .1, 5.1, -16, .6, 500); [tim(.3 + .95 * i, -6 + i * .5) for i in range(5)]; day(0.1, 5.1, (-24, -17, -12), -11, 1.0, .1); chop(3.62, -4); [chop(t) for t in CHOP]
OFF[0] = KU
# 1-3. lao xuống giữa biển tiếng cười
P(1.0, "gioroi1", -7, 0, .9, va=False, dai=2.0, vao=.4, ra=.4); nen("damdong1", 0, 4.4, -9, .95, ra=.25); nen("damdong2", 0, 4.3, -13, 1.0, ra=.25); cuoi(0, 4.0, -9, 11); tram(2.12, -7, 44, 1.0); trong(2.15, -4, 1); trong(3.28, -5, 2)
# 4-8. cỗ máy; ZERO đo ra số 0
nen("damdong1", 4.2, 10.0, -24, .7, 1500); nen("hangtinh1", 4.2, 21.3, -22, .8, 700); [tich(4.4 + .25 * i, -10 + (i % 2) * -3, .7) for i in range(16)]; day(4.2, 9.6, (-19, -12, -7), -14, 2, .3); chuong(7.25, 784, -10, 1.6); [tich(7.2 + .15 * i, -5, .9 + .07 * i) for i in range(7)]
P(8.75, "ao1", -13, 0, 1.0, dai=.4); lon(9.05, [("namtay1", -12, .8)], -18, 70, .4); [tich(9.62 + .06 * i, -3 - i, 1.1) for i in range(4)]; P(10.02, "cay2", -4, 0, 1.4, dai=.3); lon(10.02, [("namtay2", -6, 1.2)], -9, 66, .5); chuong(10.02, 294, -9, .8); coi(10.25, 11.15, -14, 620, True)
nen("damdong1", 10.3, 13.9, -17, .95, vao=.3, ra=.8); cuoi(10.6, 12.2, -12, 6); LANG.append((12.4 + KU, 12.55 + KU)); tram(12.62, -6, 38, 1.4); chuong(13.21, 1760, -20, .3)
# 9-10b. Cassian: kim leo tới S rồi nhích tới sát SS
day(13.85, 21.2, (-19, -12, -7, 0), -12, .5, .3); ken(13.95, -12, -7); P(14.95, "ao2", -13, -.2, .9, dai=.4); [chuong(15.45 + .15 * i, 523 * 2 ** ((0, 4, 7, 11, 14, 16, 19, 23)[i] / 12), -16 + i * .7, 1.0, -.3) for i in range(8)]; P(15.6, "gioroi1", -9, 0, 1.3, va=False, dai=1.2, vao=.9, ra=.05)
[tich(KC + 1.0 * (i / 16) ** .8, -4, .8 + .05 * i) for i in range(16)]; lon(KC + 1.0, [("vung2", -6, 1.1)], -7, 58, .9); [chuong(KC + 1.0 + .02 * i, 392 * (1 + .5 * i), -9, 1.4) for i in range(4)]; coi(KC + 1.1, 19.2, -17); nen("damdong2", 17.8, 21.3, -14, 1.1, vao=.2, ra=.5); P(18.0, "hu2", -12, .3, 1.05, .7, va=False, dai=1.6, ra=.6)
[tich(18.2 + .2 * i, -7 + .3 * i, 1.4 + .04 * i) for i in range(12)]; trong(19.75, -9, 1); trong(20.3, -7, 1); LANG.append((20.66 + KU, 20.78 + KU)); chuong(20.85, 196, -9, 1.2)
# 10c-10f. cả sân tung hô; cái bóng tự đo
nen("damdong1", 21.3, 25.1, -11, 1.05, vao=.2, ra=.6); nen("damdong2", 21.8, 24.6, -13, 1.1, vao=.2, ra=.8); P(22.1, "hu2", -9, .3, 1.0, .7, va=False, dai=1.8, ra=.6); P(22.2, "muc1", -7, .2, .7, va=False, dai=1.3, ra=.4); P(23.35, "bongluot1", -6, 0, .55, va=False, dai=.9); P(23.4, "muc2", -6, -.1, .7, va=False, dai=.9, ra=.3); [trong(23.3 + .5 * i, -10, 1) for i in range(3)]; note(23.75, -12, -9); note(24.0, -11, -9); lon(TB, [("namtay1", -9, .6)], -10, 46, .8)
nen("daytram1", 24.4, 26.1, -9, .6, 900, vao=.8, ra=.05, bus="fx"); [tich(KS + .62 * (i / 16) ** .8, -3, .7 + .06 * i) for i in range(16)]; [tich(25.7 + .035 * i, -7, 2) for i in range(10)]; LANG.append((25.98 + KU, 26.11 + KU)); noTo(VUOT, -3, 0, 0); lon(VUOT + .05, [("vung3", -5, .7), ("sannut1", -9, 1.2)], -2, 40, 1.4); [chuong(VUOT + .1 + .02 * i, 233 * (1 + .5 * i), -7, 2.0) for i in range(4)]; coi(VUOT + .1, 27.9, -11, 990)
chuong(27.75, 1175, -14, 1.0); P(28.0, "ao1", -14, 0, .8, dai=.3); P(28.45, "muc1", -8, -.2, .8, va=False, dai=.8, ra=.3); [tich(28.12 + .05 * i, -10, 1.3 - .05 * i) for i in range(7)]; nen("damdong1", 27.2, 29.0, -24, .7, 800)
# 10g-i. bốn chữ S
nen("damdong1", 28.9, 33.68, -14, 1.0, vao=.2, ra=.4); day(28.95, 33.7, (-20, -13, -8), -11, .3, .3)
for i, t in enumerate((30.23, 30.88, 31.52, 32.4)): lon(t, [("vung" + str(1 + i % 4), -8, .9), ("cay2", -10, 1.2)], -6, 58 + 5 * i, .6, -.5 + .33 * i); chuong(t, (523, 587, 698, 784)[i], -8, 1.6, -.5 + .33 * i); chuong(t + .02, (784, 880, 1047, 1175)[i], -13, 1.4, -.5 + .33 * i)
ken(32.95, -12, -5); P(32.9, "hu2", -11, 0, 1.0, .7, va=False, dai=1.1, ra=.5)
# đêm bên vách đá, cú đẩy
OFF[0] = DV
nen("gioroi2", 18.1, 22.1, -15, .8, ra=.1); lon(18.2, [("bongluot2", -6, .6)], -6, 40, 1.2); trong(DAY - .8, -9, 1); trong(DAY - .55, -7, 1); LANG.append((DAY - .14 + DV, DAY - .02 + DV)); lon(DAY, [("dam3", -2, .8), ("ao2", -5, .7)], 0, 46, 1.6)
OFF[0] = 0
# rơi tiếp: năm đốm sáng nhỏ dần, mắt khép lại
P(42.45, "gioroi1", -3, 0, .6, va=False, dai=2.2, vao=.2, ra=.5); nen("gioroi2", 42.5, 44.5, -7, .75, vao=.2, ra=.5); [note(42.9 + .3 * i, (0, -2, -5, -9, -12)[i], -9) for i in range(5)]; tim(43.0, -5); tim(43.85, -7)
# vệt bóng tối loang ra, cái bóng trồi lên đỡ
nen("hangtinh1", 44.5, 50.6, -12, .8, 900, vao=.3, ra=.4); P(44.72, "muc1", -4, 0, .55, va=False, dai=1.6, ra=.4); P(45.15, "muc2", -7, -.3, .65, va=False, dai=1.2, ra=.4); tram(44.72, -6, 36, 1.4); chuong(45.45, 1175, -14, 1.2); tim(45.45, -6)
P(45.95, "gioroi1", -4, 0, 1.0, va=False, dai=1.1, vao=.8, ra=.03); P(46.05, "bongluot1", -4, 0, .5, va=False, dai=1.0); P(46.1, "muc1", -5, .2, .9, va=False, dai=.9, ra=.1); trong(46.1, -6, 1); trong(46.55, -5, 1); LANG.append((47.0, 47.09)); lon(DO, [("ao2", -3, .7), ("namtay2", -8, .6), ("vung3", -8, .6)], -1, 38, 1.8); P(DO + .06, "muc2", -4, 0, .6, va=False, dai=1.6, ra=.5); [chuong(DO + .05 + .04 * i, 294 * (1 + .5 * i), -13, 2.0) for i in range(3)]
day(47.2, 50.6, (-17, -10, -5), -9, .6, .6); ken(47.3, -17, -10); [note(47.9 + .42 * i, (-5, -2, 2, 7, 10)[i], -11) for i in range(5)]; P(49.3, "muc1", -14, 0, .8, va=False, dai=.8, ra=.3)
OFF[0] = DD
# đáy vực: vọng, giọt nước, tim đập lại
nen("hangtinh1", 45.6, 56.6, -11, .8, 900, vao=1.2, ra=.1); day(46.2, 53.5, (-24, -17, -9), -14, 2.0, .3); [tim(t, g) for t, g in ((45.95, -9), (46.95, -8), (47.75, -7))]; [chuong(t, f, -19, 1.8, a) for t, f, a in ((46.35, 1568, -.6), (47.95, 1319, .5), (49.55, 1760, -.3), (51.2, 1175, .6))]; P(48.75, "ao1", -13, -.2, .9, dai=.35); P(49.3, "da1", -17, .3, 1.3, dai=.3)
P(51.7, "bongluot1", -9, .3, .5, va=False, dai=1.0); P(52.0, "muc2", -8, .2, .6, va=False, dai=1.0, ra=.4); LANG.append((52.43 + DD, 52.54 + DD)); lon(52.55, [("vung3", -8, .6)], -2, 38, 1.8); ken(52.55, -19, -5); day(52.5, 56.4, (-26, -19, -14), -8, .1, .3); [trong(53.3 + .48 * i, -9 + i, 1) for i in range(3)]
OFF[0] = DB
P(33.5, "bongluot1", -5, 0, .5, va=False, dai=1.0); LANG.append((34.12 + DB, 34.235 + DB)); [(P(t + .035 * i, ("cay1", "da2", "sannut2", "cay2")[i % 4], -2 - 1.5 * i, .1 * (-1) ** i, 1.5 + .25 * i, .4, dai=.12), tich(t + .035 * i, -1 - i, .6)) for t in (RAC, RAC + .52) for i in range(5)]; tram(RAC, -5, 44, .8); tram(RAC + .52, -3, 40, 1.0)
OFF[0] = DT
[chuong(35.9 + .03 * i, 1047 * (1 + .5 * i), -13, 1.0) for i in range(4)]; P(36.45, "gioroi1", -8, 0, 1.4, va=False, dai=.5, vao=.4, ra=.02); LANG.append((36.47 + DT, 36.54 + DT)); noTo(DEN + .1, -5, 0, 0, False); trong(DEN + .1, -2, 1); trong(DEN + .42, -1, 2); trong(DEN + .74, 0, 1); ken(DEN + .42, -17, -4); day(DEN, 39.4, (-24, -17, -12, -5), -8, .1, .8)
VO = [(A2 + "e176c672d2.wav", .5, 0, None)] + [(f, t + KU, 0, None) for f, t in ((A1 + "000.wav", G0), (A2 + "1c1d7b17f3.wav", G1), (A1 + "002.wav", G2), (A2 + "efa0b1b842.wav", GB + .1), (A2 + "cfa8e31f82.wav", GC + .2), (A2 + "1444b84255.wav", GD))] + [(A2 + "f4c7ae0085.wav", 39.05, 0, None), (A1 + "045.wav", 47.4, 0, None), (A2 + "e049b8bccf.wav", 46.6 + DD, 0, None), (A1 + "006.wav", G6 + DB, 0, None)]
for f, t, a, b in VO: d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f])); print(os.path.basename(f), round(t, 2), "->", round(t + d, 2))
r = tron("out/sfx_modau.wav", VO, [(0, KU, ir(2.6, ((.3, .3),), 3000), .7), (KU, 38.9, ir(1.9, ((.16, .28), (.31, .2)), 4300), .55), (38.9, 44.5, ir(2.6, ((.3, .3),), 3000), .8), (44.5, 65, ir(3.0, ((.24, .34), (.5, .22)), 3600), .75)], [(11.35 + KU, 13.4 + KU, .35)], (10.02 + KU, VUOT + KU, DAY + DV, DO, 52.55 + DD, RAC + DB, RAC + .52 + DB, DEN + .1 + DT))
print({n: (r(t - .06, .05), r(t)) for n, t in (("mở mắt", 1.3), ("về 0", 10.02 + KU), ("vượt SS", VUOT + KU), ("đẩy", DAY + DV), ("đỡ", DO), ("bóng đứng", 52.55 + DD), ("rắc", RAC + DB), ("tên", DEN + .1 + DT))})
