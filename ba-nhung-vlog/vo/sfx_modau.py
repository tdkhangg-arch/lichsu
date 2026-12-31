# Tiếng cho phần mở màn (Shadow-MoDau, 39,4 s) -> out/sfx_modau.wav. Mốc khớp MoDau.tsx
import os, subprocess; os.environ["DAI"] = "39.4"
from tiengkit import *
A1, A2 = "../../whatif/01-shadow/build/audio/", "../../whatif/01-shadow/build/audio2/"
G0, G1, G2, G3, G4, G5, G6, KIM, TAY, ROI, DAY, RAC, DEN = .25, 4.3, 14.4, 17.2, 23.8, 27.9, 33.3, 9.95, 11.95, 12.78, 21.55, 34.25, 36.55
def chuong(t, f, g, d=1.2, pan=0): x = np.arange(int(d * SR)) / SR; dat(t, (np.sin(2 * np.pi * f * x) + .45 * np.sin(2 * np.pi * f * 2.76 * x) * np.exp(-x * 6) + .2 * np.sin(2 * np.pi * f * 5.4 * x) * np.exp(-x * 14)) * np.exp(-x * 4.5 / d) * np.minimum(1, x / .002) * .12, g, pan, "fx", .6)
def tich(t, g, p=1.0): x = np.arange(int(.05 * SR)) / SR; dat(t, (loc(rng.standard_normal(len(x)), 1800, 7000) * np.exp(-x * 190) + .5 * np.sin(2 * np.pi * 1450 * p * x) * np.exp(-x * 120)) * .22, g, 0, "fx", .3)
def coi(t0, t1, g, f=880, hut=False):                          # còi hơi nước
    n = int((t1 - t0) * SR); x = np.arange(n) / SR; u = x / (t1 - t0); fr = f * (1 + .05 * np.minimum(1, x / .12) - (.55 * u ** 1.5 if hut else 0)); ph = 2 * np.pi * np.cumsum(fr) / SR; y = (np.sin(ph) + .6 * np.sin(1.26 * ph) + .3 * np.sin(2 * ph)) * .12 + loc(rng.standard_normal(n), 1500, 7000) * .07; y *= np.minimum(1, x / .04) * np.minimum(1, (t1 - t0 - x) / .12) * (1 - .8 * u if hut else 1); dat(t0, y, g, .1, "fx", .6)
def cuoi(t0, t1, g, n):                                        # tiếng cười lẻ rải trên nền đám đông
    for i in range(n): P(t0 + (t1 - t0) * (i + rng.random()) / n, "cuoi" + str(rng.integers(1, 4)), g + 4 * rng.random() - 3, 1.5 * (rng.random() - .5), .85 + .5 * rng.random(), .5, va=False, dai=1.5, ra=.3)
def rangrun(t0, t1, g):                                        # răng va lập cập của những cái bóng
    t = t0
    while t < t1: tich(t, g + 4 * rng.random() - 4, 1.2 + .8 * rng.random()); t += .055 + .03 * rng.random()
# 1-3. lao xuống giữa biển tiếng cười
P(1.0, "gioroi1", -7, 0, .9, va=False, dai=2.0, vao=.4, ra=.4); nen("damdong1", 0, 4.4, -9, .95, ra=.25); nen("damdong2", 0, 4.3, -13, 1.0, ra=.25); cuoi(0, 4.0, -9, 11); tram(2.12, -7, 44, 1.0); trong(2.15, -4, 1); trong(3.28, -5, 2)
# 4-7. cỗ máy
nen("damdong1", 4.2, 13.6, -24, .7, 1500); nen("hangtinh1", 4.2, 12.9, -22, .8, 700); [tich(4.4 + .25 * i, -10 + (i % 2) * -3, .7) for i in range(22)]; day(4.2, 9.9, (-19, -12, -7), -13, 2, .3); chuong(7.33, 784, -10, 1.6); [tich(7.35 + .19 * i, -5, .9 + .07 * i) for i in range(7)]
P(8.5, "ao2", -13, -.2, .9, dai=.4); [chuong(8.9 + .13 * i, 523 * 2 ** ((0, 4, 7, 11, 14, 16, 19, 23)[i] / 12), -16 + i * .7, 1.0, -.3) for i in range(8)]; P(9.0, "gioroi1", -9, 0, 1.3, va=False, dai=.95, vao=.8, ra=.05)
P(KIM + .1, "vung2", -3, 0, 1.2); lon(KIM + .3, [("kinh1", -2, 1.0), ("sannut1", -5, 1.3), ("no2", -8, 1.2)], -3, 58, 1.0); coi(KIM + .32, 11.25, -9); [chuong(KIM + .3 + .02 * i, 330 * (1 + .5 * i), -8, 1.2) for i in range(4)]; P(10.25, "hu2", -11, .3, 1.05, .7, va=False, dai=1.4, ra=.5)
# 8-9. tay vào khe, kim rơi về 0
P(11.4, "ao1", -13, 0, 1.0, dai=.4); lon(TAY + .1, [("namtay1", -10, .8)], -16, 70, .4); [tich(12.1 + .2 * i, -9, .8) for i in range(4)]; P(ROI + .1, "vung3", -9, 0, .7); lon(ROI + .3, [("cay2", -3, 1.5), ("namtay2", -5, 1.2)], -8, 66, .5); chuong(ROI + .3, 294, -9, .8); coi(ROI + .55, 14.2, -15, 620, True)
nen("damdong1", 13.5, 17.2, -17, .95, vao=.3, ra=1.0); cuoi(13.7, 15.4, -12, 5); LANG.append((15.45, 15.66)); tram(15.67, -5, 38, 1.6); chuong(16.36, 1760, -20, .3)
# 11. năm huyền thoại
day(17.0, 20.2, (-24, -17, -12), -8, .6, .1); ken(17.15, -17, -6); [lon(18.75 + .34 * i, [("vung" + str(1 + i % 4), -9, .8)], -9, 60 + 5 * i, .5, -.6 + .3 * i) for i in range(5)]; nen("damdong1", 17, 20.2, -19, .9)
# 12-13. cú đẩy
nen("gioroi2", 20.15, 23.75, -10, .8, ra=.15); lon(20.2, [("bongluot2", -6, .6)], -6, 40, 1.2); trong(DAY - .8, -9, 1); trong(DAY - .55, -7, 1); LANG.append((DAY - .14, DAY - .02)); lon(DAY, [("dam3", -2, .8), ("ao2", -5, .7)], 0, 46, 1.6); P(DAY + .15, "gioroi1", -3, 0, .6, va=False, dai=2.0, vao=.2, ra=.1); [note(DAY + .5 + .3 * i, (0, -2, -5, -9, -12)[i], -10) for i in range(5)]; LANG.append((23.6, 23.74))
# 14-15. người cười, bóng run
nen("damdong1", 23.75, 25.8, -7, .95, vao=.02, ra=.5); nen("damdong2", 23.75, 25.6, -11, 1.0, vao=.02, ra=.4); cuoi(23.7, 25.2, -7, 7); nen("damdong1", 25.4, 27.9, -21, .5, 500, vao=.3); rangrun(25.75, 27.85, -9); nen("runso1", 25.5, 27.85, -15, .8, bus="fx", vao=.3, ra=.1); tram(25.45, -5, 36, 2.0)
# 16-17. nắng sau lưng, bóng bò ngược
day(27.8, 33.2, (-19, -12, -7), -9, .4, .5); chuong(27.85, 523, -13, 2.0); chuong(27.9, 784, -15, 2.0); trong(30.0, -5, 1); P(30.9, "muc1", -6, -.3, .7, va=False, dai=1.6, ra=.4); P(31.3, "bongluot2", -5, 0, .6, va=False, dai=1.6, ra=.3); P(31.9, "muc2", -6, .3, .8, va=False, dai=1.2, ra=.3); rangrun(31.7, 33.1, -15); [trong(30.6 + .52 * i, -10 + i, 1) for i in range(5)]
# 18. bẻ khớp tay
P(33.5, "bongluot1", -5, 0, .5, va=False, dai=1.0); LANG.append((34.12, 34.235)); [(P(t + .035 * i, ("cay1", "da2", "sannut2", "cay2")[i % 4], -2 - 1.5 * i, .1 * (-1) ** i, 1.5 + .25 * i, .4, dai=.12), tich(t + .035 * i, -1 - i, .6)) for t in (RAC, RAC + .52) for i in range(5)]; tram(RAC, -5, 44, .8); tram(RAC + .52, -3, 40, 1.0)
# 19-20. tròng kính loé, tên phim
[chuong(35.9 + .03 * i, 1047 * (1 + .5 * i), -13, 1.0) for i in range(4)]; P(36.45, "gioroi1", -8, 0, 1.4, va=False, dai=.5, vao=.4, ra=.02); LANG.append((36.47, 36.54)); noTo(DEN + .1, -5, 0, 0, False); trong(DEN + .1, -2, 1); trong(DEN + .42, -1, 2); trong(DEN + .74, 0, 1); ken(DEN + .42, -17, -4); day(DEN, 39.4, (-24, -17, -12, -5), -8, .1, .8)
VO = [(A1 + "000.wav", G0, 0, None), (A2 + "9981563afa.wav", G1, 0, None), (A1 + "002.wav", G2, 0, None), (A1 + "003.wav", G3, 0, None), (A1 + "004.wav", G4, 0, None), (A2 + "563d882a16.wav", G5, 0, None), (A1 + "006.wav", G6, 0, None)]
for f, t, a, b in VO: d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f])); print(os.path.basename(f), t, "->", round(t + d, 2))
r = tron("out/sfx_modau.wav", VO, [(0, 20.15, ir(1.9, ((.16, .28), (.31, .2)), 4300), .55), (20.15, 23.7, ir(2.6, ((.3, .3),), 3000), .8), (23.7, 40, ir(1.9, ((.16, .28),), 4300), .55)], [(14.4, 16.6, .35)], (KIM + .3, ROI + .3, DAY, RAC, RAC + .52, DEN + .1))
print({n: (r(t - .06, .05), r(t)) for n, t in (("kim", KIM + .3), ("về 0", ROI + .3), ("đẩy", DAY), ("rắc", RAC), ("tên", DEN + .1))})
