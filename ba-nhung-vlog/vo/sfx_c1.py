# Tiếng cho chương 1 (Shadow-C1, 67,6 s) -> out/sfx_c1.wav. Mốc khớp Chuong1.tsx
import os, subprocess; src = open("sfx_truong.py").read(); exec(src[:src.index("la(0, 16, 0);")].replace('"16"', '"67.6"'))
A1, A2 = "../../whatif/01-shadow/build/audio/", "../../whatif/01-shadow/build/audio2/"
def tich(t, g, p=1.0): x = np.arange(int(.05 * SR)) / SR; dat(t, (loc(rng.standard_normal(len(x)), 1800, 7000) * np.exp(-x * 190) + .5 * np.sin(2 * np.pi * 1450 * p * x) * np.exp(-x * 120)) * .22, g, 0, "fx", .3)
def ding(t, f, g, d=1.4, pan=0): x = np.arange(int(d * SR)) / SR; dat(t, (np.sin(2 * np.pi * f * x) + .45 * np.sin(2 * np.pi * f * 2.76 * x) * np.exp(-x * 6)) * np.exp(-x * 4.5 / d) * np.minimum(1, x / .002) * .12, g, pan, "fx", .6)
def de(t0, t1, g):                                             # tiếng dế
    t = t0
    while t < t1:
        for k in range(3): x = np.arange(int(.028 * SR)) / SR; dat(t + k * .042, np.sin(2 * np.pi * 4600 * x) * np.sin(np.pi * x / .028) * .05, g, .5, "fx", .5)
        t += .42
def xi(t, d, g, lo=1500, hi=7500): n = int(d * SR); x = np.arange(n) / SR; dat(t, loc(rng.standard_normal(n), lo, hi) * np.minimum(1, x / .03) * np.exp(-x * 3 / d) * .12, g, 0, "fx", .4)   # hơi nước xì
def sot(t0, t1, g):                                            # bút lông sột soạt
    t = t0
    while t < t1: n = int((.05 + .05 * rng.random()) * SR); dat(t, loc(rng.standard_normal(n), 2600, 8000) * np.hanning(n) * .10, g, .1, "fx", .2); t += .09 + .05 * rng.random()
# 1-5. ngoài trời
P(0.0, "gioroi1", -7, 0, .7, va=False, dai=2.2, vao=.1, ra=1.0); ken(.3, -12, -7); trong(.55, -4, 1); la(0, 23.6, -2); nen("gioroi2", 0, 15.8, -21, .8, vao=.2, ra=.3); nen("damdong1", 2.2, 11.9, -24, 1.1, 2600)
for t, f, p in ((2.6, 3400, .5), (4.7, 4000, -.5), (8.6, 3700, .4), (13.2, 3300, -.5), (14.7, 4100, .6)): chim(t, f, -8, p)
chan(2.3, 6.6, .46, BU, -13, 0); P(4.2, "co1", -18, .1, 1.2, dai=.25); ding(5.72, 2100, -18, .5); P(6.7, "ao2", -13, 0, 1.5, dai=.35)
nen("hangtinh1", 9.4, 11.95, -13, .55, 600, vao=.8, ra=.1); P(10.35, "muc1", -9, -.1, .8, va=False, dai=1.4, ra=.5); ding(10.95, 1175, -15, 1.0, -.2); ding(11.2, 1568, -18, .9, -.2)
P(11.9, "gioroi1", -10, 0, .8, va=False, dai=2.2, vao=.3, ra=.9); chuong(12.1, 262, -13, 3.2, .2)
# 6-7. lửa và nước nóng
nen("luanen1", 15.7, 17.55, -9, .9, vao=.05, ra=.08); nen("gioroi2", 15.7, 17.5, -18, .5, 700, vao=.05, ra=.05); xi(15.95, .7, -9); xi(16.8, .7, -11); tram(15.78, -8, 40, 1.4); nuoc(17.5, 19.4, -3, -4, -.3); xi(17.5, .9, -12, 800, 4000); P(18.35, "cuoi2", -18, .4, 1.1, .6, va=False, dai=.9, ra=.3)
for t in (18.05, 18.7): x = np.arange(int(.13 * SR)) / SR; dat(t, np.sin(2 * np.pi * np.cumsum(900 + 700 * np.sin(np.pi * x / .13)) / SR) * np.sin(np.pi * x / .13) * .09, -11, .2, "fx", .3)   # vịt cao su kêu chít
# 8. Vực Rỗng
nen("hangtinh1", 19.3, 23.75, -6, .5, 420, vao=.3, ra=.3); nen("gioroi2", 19.3, 23.7, -14, .45, 900, vao=.3, ra=.3); P(20.25, "da1", -15, 0, 1.6, dai=.3); [tich(20.3 + .17 * i, -12 - 3 * i, .6) for i in range(4)]; day(19.3, 23.6, (-24, -17, -11), -10, .6, .5); x = np.arange(int(.16 * SR)) / SR; dat(22.72, np.sin(2 * np.pi * np.cumsum(300 - 130 * x / .16) / SR) * np.sin(np.pi * x / .16) * .16, -6, 0, "fx", .1)   # nuốt nước bọt
# 9-13. đại sảnh
nen("damdong1", 23.7, 35.3, -19, 1.05, 3200, vao=.3, ra=.5); nen("damdong2", 23.7, 33.0, -25, 1.0, vao=.3); chan(23.8, 27.2, .5, BU, -14, 0); [ding(24.35 + .24 * i, (784, 880, 988, 1175, 1319, 1568)[i % 6], -19, 1.4, .6 * (-1) ** i) for i in range(10)]; [ding(27.6 + .1 * i, 1568 * 2 ** ((0, 4, 7, 12)[i % 4] / 12), -18, .9, -.4) for i in range(8)]; P(28.4, "ao1", -16, .2, 1.3, dai=.3)
[tich(29.3 + .25 * i, -13 + (i % 2) * -3, .7) for i in range(29)]; xi(29.5, 1.0, -12); trong(29.3, -6, 1); ken(29.3, -12, -10)
for i, (t, f) in enumerate(((31.35, 523), (32.0, 659), (32.62, 784))): [tich(t - .1 + .02 * j, -6, .8 + .1 * j) for j in range(5)]; ding(t, f, -4, 1.3); ding(t + .02, f * 1.5, -9, 1.2); P(t + .05, "hu" + str(1 + i), -14, .3 * (-1) ** i, 1.1, .6, va=False, dai=.8, ra=.4)
nen("damdong1", 32.9, 35.2, -10, 1.0, vao=.1, ra=.6); [dat(33.0 + .07 * i + .03 * rng.random(), loc(rng.standard_normal(int(.03 * SR)), 900, 5000) * np.hanning(int(.03 * SR)) * .2, -11, 1.2 * (rng.random() - .5), "fx", .4) for i in range(30)]
# 14-16. đến lượt ZERO
P(35.75, "ao2", -14, 0, 1.1, dai=.4); lon(36.05, [("namtay1", -13, .9)], -18, 60, .5); LANG.append((36.6, 36.72)); de(36.95, 38.2, -6); [tich(38.5 + .3 * i, -14, .9) for i in range(3)]
for t, g in ((39.6, 0), (40.5, 2)): lon(t, [("thungruou1", -5 + g, .9), ("cay2", -7, .7), ("namtay2", -8, .8)], -6, 70, .6); ding(t + .01, 196, -6, .9); [tich(t + .05 + .04 * i, -7 - i, 1.2) for i in range(6)]
x = np.arange(int(.42 * SR)) / SR; dat(40.86, np.tanh(3 * np.sin(2 * np.pi * np.cumsum(92 - 34 * x / .42 + 9 * np.sin(2 * np.pi * 23 * x)) / SR)) * np.sin(np.pi * x / .42) ** .6 * .16, -4, .2, "fx", .4); xi(41.1, .5, -12); P(41.2, "cuoi1", -17, .6, 1.0, .5, va=False, dai=.9, ra=.3)
# 17. kim thứ hai
nen("hangtinh1", 41.5, 47.0, -11, .6, 700, vao=.8, ra=.4); day(41.6, 47.0, (-24, -17, -11), -12, 1.0, .5); [tich(44.15 + .075 * i * (1 + .05 * i), -2 - 1.2 * i, 2.1) for i in range(10)]; ding(44.18, 1480, -16, 1.6); ding(44.5, 1397, -19, 1.6); note(44.2, -11, -7); note(45.0, -12, -9); nen("damdong1", 45.6, 47.3, -23, 1.0)
# 18. giáo sư
nen("damdong1", 47.1, 53.4, -29, 1.0, 1800); sot(47.15, 48.3, -6); tich(48.45, -10, .6); sot(50.35, 51.1, -3); tram(51.12, -10, 44, .8)
# 19-20. tên là Zero
nen("damdong1", 53.1, 55.2, -19, 1.05, 3000, vao=.1, ra=.2); P(53.55, "ao1", -18, 0, 1.3, dai=.3); nen("damdong2", 55.15, 57.35, -12, 1.25, 4200, vao=.3, ra=.05); [P(55.35 + .085 * i, "cuoi" + str(1 + i % 3), -19 + .35 * i, 1.4 * (rng.random() - .5), .9 + .4 * rng.random(), .5, va=False, dai=.8, ra=.3) for i in range(18)]; lon(56.62, [("dam3", -7, .7)], -3, 42, 1.2); LANG.append((57.3, 57.36)); [(P(57.4 + .1 * i, "cay1", -11, .1, 1.5 + .1 * i, .3, dai=.12), tich(57.4 + .1 * i, -7, .5)) for i in range(6)]
# 21. đóng dấu, nhún vai
P(58.35, "ao2", -16, 0, 1.5, dai=.3); lon(59.72, [("thungruou2", -6, 1.0), ("namtay2", -5, .7)], -4, 60, .7)
# 22-23. gác mái, cây lau nhà
nen("gioroi2", 62.0, 67.6, -19, .6, 1200, vao=.3, ra=.6); de(62.3, 67.0, -17); [P(62.15 + .5 * i, "choren1", -20, .2 * (-1) ** i, 1.3, .4, va=False, dai=.35, ra=.2) for i in range(3)]; chan(62.05, 63.6, .5, BU, -13, 0); [tich(62.6 + .06 * i, -20, 2.4) for i in range(12)]
P(64.3, "gioroi1", -14, 0, 1.5, va=False, dai=.3, vao=.2, ra=.03); lon(64.55, [("cay1", -7, .8), ("namtay1", -9, 1.0)], -10, 80, .4); [tich(64.6 + .09 * i, -12 - 2 * i, .5) for i in range(4)]; [P(65.45 + .3 * i, "bongluot" + str(1 + i % 3), -17, .5, 1.5, .5, va=False, dai=.3) for i in range(4)]; ding(65.98, 2093, -10, 1.3); ding(66.05, 3136, -14, 1.1); ding(66.78, 1175, -14, 1.0, .5); tram(66.75, -9, 44, .7)
# nhạc: nhẹ nhàng, tò mò; buồn dần từ giây 51
day(0, 15.6, (-12, -5, 0), -16, 1.0, .5); day(23.7, 36.5, (-12, -5, 0, 4), -16, .5, .2); day(51.4, 57.3, (-15, -8, -3), -12, .8, .1); day(58.2, 67.4, (-15, -8, -3, 0), -13, .6, .8)
M1 = [0, 4, 7, 12, 11, 7, 4, 7, 5, 9, 12, 17, 16, 12, 9, 5, 2, 5, 9, 14, 12, 9, 5, 9, 7, 11, 14, 19, 17, 14, 11, 7]; M2 = [0, 3, 7, 12, 10, 7, 3, 7, -4, 0, 3, 8, 7, 3, 0, 3]
for i in range(42): t = 1.0 + .35 * i; t < 15.5 and note(t, M1[i % 32], -15, .35 * (-1) ** i)
for i in range(36): t = 23.9 + .33 * i; t < 35.2 and note(t, M1[i % 32] + 5, -16, .35 * (-1) ** i)
for i in range(12): note(51.5 + .47 * i, M2[i % 16] - 3, -14, .3 * (-1) ** i)
for i in range(19): note(58.4 + .47 * i, M2[i % 16] - 3, -15, .3 * (-1) ** i)
VO = [(A2 + "fe238c9636.wav", .4, 0, None), (A2 + "654e9406f9.wav", 12.3, 0, None), (A2 + "e17a9084d5.wav", 24.0, 0, None), (A2 + "6c7bcb6154.wav", 35.4, 0, None), (A2 + "e48cbde45b.wav", 41.6, 0, None), (A1 + "012.wav", 47.5, 0, None), (A2 + "bf649e3035.wav", 53.4, 0, None), (A1 + "014.wav", 58.0, 0, None)]
for f, t, a, b in VO: d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f])); print(os.path.basename(f), t, "->", round(t + d, 2))
r = tron("out/sfx_c1.wav", VO, [(0, 15.7, ir(1.1, ((.12, .15),), 5000), .35), (15.7, 23.7, ir(2.2, ((.2, .3),), 3600), .7), (23.7, 62.0, ir(2.1, ((.12, .3), (.26, .2)), 4600), .6), (62.0, 68, ir(.7, (), 4000), .4)], [(36.65, 38.2, .3)], (39.6, 40.5, 56.62, 59.72, 64.55))
print([r(t, 1) for t in range(0, 67, 5)])
