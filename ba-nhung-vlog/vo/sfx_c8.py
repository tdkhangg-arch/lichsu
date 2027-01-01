# Tiếng chương 8 (Shadow-C8, 75,6 s) -> out/sfx_c8.wav. Mốc khớp Chuong8.tsx
src1 = open("sfx_c1.py").read(); exec(src1[:src1.index("# 1-5. ngoài trời")].replace("67.6", "75.6"))
src3 = open("sfx_c3.py").read(); i = src3.index("def that("); exec(src3[i:src3.index("# A. đêm yên", i)]); exec([q for q in src3.split("\n") if q.startswith("def tho_(")][0])
def cuoi(a, b, g):                                            # cả sân cười: nhiều lớp người thật, không đổi cao độ
    t, k = a, 0
    while t < b: that(t, ("cuoidam1", "cuoidam2", "cuoinhom1", "cuoinhom2")[k % 4], g - 2 * (k % 2), 0, min(2.4, b - t + .5), (-.5, .5, 0, .3)[k % 4], .15, .5); t += .8; k += 1
nen("gioroi2", 0, 2.7, -15, .9, 1600, vao=.2, ra=.3); nen("damdong2", 1.0, 12.5, -13, 1.0, 3600, vao=1.2, ra=.5); ken(.3, 0, -7); day(0, 5.0, (-12, -5, 0, 4), -10, .8, .6); [trong(.4 + .5 * i, -9) for i in range(4)]
# vé
P(2.65, "ao3", -12, 0, 1.5, dai=.2); lon(3.66, [("tiepdat1", -3, 1.3), ("da1", -12, 1.4)], -8, 70, .4); that(4.2, "naclen1", -20, .2, .4, .3)
# mảnh đá
P(5.9, "da1", -9, -.2, .9, dai=.25); tram(8.15, -10, 44, .9); nen("damdong1", 8.1, 12.5, -22, .9, 1600, vao=.2, ra=.3); [P(10.9 + .12 * i, f"sannut{1 + i % 2}", -11 + 1.3 * i, 0, 1.6, dai=.25) for i in range(4)]; lon(11.45, [("da2", -3, 1.1), ("da3", -5, 1.3)], -7, 60, .5); n = int(.9 * SR); x = np.arange(n) / SR; dat(11.6, loc(rng.standard_normal(n), 2500, 8000) * np.exp(-x * 4) * .05, -4, 0, "fx", .2)
for i in range(8): note(5.4 + .85 * i, (-12, -5, -6, -12, 1, -5, -12, -6)[i], -12, .2 * (-1) ** i)
# xướng lễ
nen("damdong1", 12.5, 20.4, -20, .9, 1900, vao=.3, ra=.25); P(12.9, "ao1", -13, 0, 1.3, dai=.3); ken(12.55, 7, -9); tich(16.45, -11); tich(16.7, -11); nen("gioroi2", 16.9, 21.7, -17, .7, 1000, vao=.5, ra=.3); [trong(t, -11) for t in (17.5, 18.7)]; LANG.append((19.95, 20.3))
P(20.3, "ao2", -4, .1, .9, dai=.35); ding(20.58, 1175, -11, 2.2); [P(20.75 + .07 * i, "ao" + str(1 + i % 3), -15, .5 * (-1) ** i, 1.3, dai=.15) for i in range(7)]; that(20.95, "ongo2", -9, 0, .8, 0, .02, .3)
[P(21.75 + .19 * i, f"ao{1 + i % 3}", -11, 0, 1.9, dai=.14) for i in range(9)]; that(21.9, "naclen1", -12, .9, .4)
chan(23.65, 26.5, .46, BU, -8, 0); nen("gioroi2", 23.6, 28.0, -18, .7, 900, vao=.3, ra=.1); [trong(23.7 + .92 * i, -8 + i) for i in range(4)]; LANG.append((27.35, 28.08))
# cười
cuoi(28.1, 35.6, -2); lon(28.1, [("tiepdat1", -14, .8)], -12, 60, .4); tich(30.0, -6); P(30.25, "kinh2", -12, 0, .8, dai=.25); lon(30.25, [("dam2", -11, .8)], -10, 60, .4); cuoi(35.6, 38.3, -12); ding(32.3, 784, -14, 2.4); day(34.6, 39.6, (-24, -17, -11), -11, 1.4, .2); [P(35.5 + .5 * i, "runso" + str(1 + i % 2), -12, .4 * (-1) ** i, 1.0, dai=.6) for i in range(5)]
# kim thứ hai
cuoi(38.3, 41.3, -15); [tich(38.75 + .09 * i, -10 + .6 * i, .7) for i in range(9)]; P(39.1, "ao3", -10, 0, 1.7, dai=.4); [P(39.2 + .1 * i, "co1", -14, 0, 1.6, .5, dai=.12) for i in range(3)]
for i, t in enumerate((39.95, 40.38, 40.8, 41.2, 41.65)): lon(t, [("dam1", -8 + i, 1.0)], -8 + i, 50, .5); chuong(t, 392 * 2 ** ((0, 2, 4, 7, 12)[i] / 12), -7 + i, 1.8); trong(t, -3 + i)
LANG.append((42.38, 42.7)); that(42.75, "ongo1", -9, 0, .5, 0, .02, .3); lon(43.35, [("dam1", -2, .7), ("bung2", -4, .8)], 1, 38, 1.2); chuong(43.35, 988, -3, 2.4); nen("gioroi1", 43.4, 47.0, -9, 1.3, vao=.3, ra=.1); n = int(3.4 * SR); x = np.arange(n) / SR; dat(43.6, np.sin(2 * np.pi * np.cumsum(520 + 260 * x + 30 * np.sin(2 * np.pi * 6 * x)) / SR) * np.minimum(1, x / .4) * .05, -4, 0, "fx", .5); [trong(43.6 + .22 * i, -6 + .4 * i) for i in range(15)]
P(45.15, "ao1", -13, .1, 1.2, dai=.3); P(45.68, "tiepdat2", -11, .1, 1.5, dai=.2); [P(45.8 + .19 * i, f"kinh{1 + i % 2}", -10, .3 * (-1) ** i, 1.1, dai=.3) for i in range(7)]; P(46.5, "co1", -2, 0, .5, .6, dai=.5); lon(47.05, [("bung1", -2, .9), ("dam1", -3, .8)], 2, 40, 1.0); P(47.1, "gioroi1", -3, .5, 1.6, va=False, dai=.45, vao=.02, ra=.05)
lon(47.62, [("tiepdat1", -1, .9), ("da1", -2, 1.1)], 1, 52, .8); chuong(47.63, 1319, -6, 2.0); [P(47.75 + .1 * i, "sannut1", -12, 0, 1.7, dai=.2) for i in range(4)]
n = int(1.1 * SR); x = np.arange(n) / SR; dat(48.5, loc(rng.standard_normal(n), 300, 3800) * np.hanning(n) ** .5 * np.exp(-x * 1.2) * .22, 0, 0, "fx", .4); LANG.append((49.3, 49.42)); lon(49.5, [("bung3", -1, .6), ("xuyendat1", -1, .6), ("tuong1", -2, .6)], 4, 30, 2.6); P(49.6, "maisap1", -3, -.3, .8, dai=1.9, ra=.7); [P(49.8 + .17 * i, f"tuong{1 + i % 4}", -10 - i, .4 * (-1) ** i, 1.1, dai=.4) for i in range(6)]; [chuong(49.9 + .3 * i, 523 * (1 + .3 * rng.random()), -13 - i, 1.4, .3) for i in range(4)]
# sự thật
nen("gioroi2", 50.9, 72.2, -18, .7, 900, vao=.8, ra=.4); P(52.1, "ao2", -12, -.2, .8, dai=.4); muc_ = P(52.2, "muc1", -11, -.2, .9, dai=.5); [ding(53.1 + .15 * i, 1319 * 2 ** ((0, 4, 7)[i] / 12), -15, 1.6) for i in range(3)]; note(53.9, 7, -12)
ding(56.0, 2637, -9, 1.4); [trong(55.1 + 1.05 * i, -12) for i in range(8)]; tram(60.3, -6, 42, 1.2); [P(61.65 + .32 * i, "muc" + str(1 + i % 2), -11, .3, 1.5, dai=.2) for i in range(5)]; lon(63.2, [("tiepdat2", -4, 1.0)], -6, 58, .5); P(63.3, "muc2", -8, .2, 1.7, dai=.3)
[tho_(64.3 + 1.0 * i, -12, 1.1, .35) for i in range(2)]; note(68.1, -5, -12); note(68.35, -9, -12); gam(69.7, 1.2, -13, 44); P(71.0, "bungchay2", -7, -.3, 1.0, dai=.6, ra=.2); nen("luanen1", 71.0, 75.4, -14, .9, vao=.2, ra=.3)
# Rook
P(72.35, "gioroi1", -4, 0, 1.1, va=False, dai=.7, vao=.1, ra=.05); lon(73.1, [("bung1", 0, .7), ("xuyendat1", -1, .7), ("tiepdat1", -3, .7)], 4, 32, 1.8); P(73.15, "bungchay1", -2, .1, .9, dai=1.6, ra=.5); that(73.4, "vohoan1", -13, 0, 1.6, 0, .3, .5); n = int(.7 * SR); dat(74.45, loc(rng.standard_normal(n), 300, 1500) * np.hanning(n) * .14, -6, 0, "fx", .2); note(75.2, -5, -9)
day(55.0, 64.3, (-24, -17, -12), -14, 1.5, .8); [trong(72.3 + .2 * i, -9 + 2 * i) for i in range(4)]
B = "../../whatif/01-shadow/giong/chuong8-1.mp3"
VO = [(A2 + "f3a3640426.wav", .9, 0, 3.08), (B, 5.25, 0, None), (A2 + "c384f7ddb4.wav", 12.5, 0, None), (A2 + "4b69f7e438.wav", 17.1, 0, None), (A1 + "077.wav", 21.6, 0, None), (A2 + "0748c0f23b.wav", 23.8, 0, None), (A2 + "260c1a2d14.wav", 31.8, 2.06, None), (A2 + "8b6694e84b.wav", 39.0, 0, None), (A2 + "68f3f68850.wav", 42.6, 0, None), (A1 + "082.wav", 51.0, 0, None), (A2 + "4614131bc2.wav", 55.1, 0, None), (A2 + "3c55a806a9.wav", 64.5, 0, None), (A2 + "af5d9f7f11.wav", 67.2, 0, None), (A1 + "086.wav", 69.8, 0, None)]
H = ir(1.8, ((.16, .25), (.3, .15)), 5000); r = tron("out/sfx_c8.wav", VO, [(0, 75.6, H, .4)], [(39.0, 42.2, .35), (42.7, 46.9, .4)], (43.35, 47.05, 49.5, 73.1))
print([float(r(t, 1)) for t in range(0, 75, 3)])
