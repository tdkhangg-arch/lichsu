# Tiếng chương 7 (Shadow-C7, 66,8 s) -> out/sfx_c7.wav. Mốc khớp Chuong7.tsx
src1 = open("sfx_c1.py").read(); exec(src1[:src1.index("# 1-5. ngoài trời")].replace("67.6", "66.8"))
src3 = open("sfx_c3.py").read(); i = src3.index("def that("); exec(src3[i:src3.index("# A. đêm yên", i)])
la(0, 48.4, -2); la(56, 66.6, -2); nuoc(.2, 48.4, -20, -17, .1); nuoc(52.5, 66.5, -19, -19, .1)
[chim(t, f, -16, p) for t, f, p in ((.9, 2700, -.5), (3.1, 3100, .4), (15.2, 2900, .3), (49.45, 3000, .4), (65.3, 2800, -.3))]
# 1 trở về
chan(.3, 4.3, .58, BU, -13, .1); [ding(1.0 + .2 * i, 1175 * 2 ** ((0, 4, 7, 12)[i] / 12), -19, 2.0, .2 * (-1) ** i) for i in range(4)]; [ding(3.35 + .12 * i, 2093 * 2 ** ((0, 3, 7)[i] / 12), -19, 1.5) for i in range(3)]
# 2 chuông, chạy ùa ra
[chuong(4.35 + .62 * i, 392, -5, 2.6, -.2) for i in range(4)]; [chan(4.5 + .07 * i, 6.7, .17 + .013 * i, BU, -9, -.6 + .3 * i) for i in range(5)]; nen("damdong2", 4.5, 11.0, -13, 1.0, 3200, vao=.6, ra=.4); nen("cuoinhom1", 5.0, 6.7, -18, 1.0, 4000, vao=.3, ra=.2)
# 3 xì xào
for k, (a, b) in enumerate(((6.7, 7.55), (7.55, 8.4), (8.4, 9.25))):
    for j in range(6): t = a + .05 + .13 * j; n = int((.07 + .05 * rng.random()) * SR); dat(t, loc(rng.standard_normal(n), 1700 + 500 * k, 6500) * np.hanning(n) * .1, -5 - 3 * (j % 2), (-.5, .1, .5)[k], "fx", .15)
that(8.6, "cuoikhay1", -12, 0, .6, .4)
# 4-5 kéo vải
trong(9.5, -9); trong(10.2, -7); P(11.1, "ao1", 0, 0, .55, dai=.7, ra=.25); P(11.2, "ao2", -4, 0, .6, dai=.6); P(11.74, "ao3", -4, 0, .5, dai=.3); that(11.85, "ongo1", -7, 0, 1.2, 0, .02, .4); ken(11.3, 0, -8); [ding(11.5 + .13 * i, 1568 * 2 ** ((0, 4, 7, 12)[i] / 12), -15, 1.8, .3 * (-1) ** i) for i in range(4)]; ding(13.95, 2637, -13, .9); note(15.75, -5, -9); note(15.95, -9, -9)
# 6 khóc giả
that(16.9, "naclen1", -7, .5, 1.5, .2, .1, .3); [that(19.0 + .8 * i, "naclen1", -11, .5 + .2 * i, .7, -.5 + .5 * i, .05, .2) for i in range(3)]; nen("damdong1", 16.2, 24.8, -25, .9, 1500, vao=.5, ra=.3); [ding(t, 2637, -13, 1.1, .2) for t in (22.0, 24.25)]; note(23.35, 1, -11); note(23.5, 4, -12); that(24.3, "naclen1", -10, .9, .5, .2, .05, .2)
# 7 bốn đứa
[P(25.8 + .12 * i, "ao" + str(1 + i % 3), -15, -.3 + .2 * i, .8, dai=.25) for i in range(4)]; that(27.25, "cuoikhay2", -11, 0, .7, 0, .02, .15, hi=2400); note(28.05, 0, -10); note(28.8, 3, -10); n = int(.75 * SR); x = np.arange(n) / SR; dat(29.52, loc(rng.standard_normal(n), 300, 1500) * np.hanning(n) * .14, -6, 0, "fx", .2)
tram(31.05, -8, 48, .7); P(31.1, "namtay2", -8, 0, .8, dai=.3); gam(31.7, .9, -11, 44); ken(31.8, -12, -9)
# 9 lên ngôi
day(32.7, 37.0, (0, 4, 7, 12), -9, .5, .5); [trong(33.3 + .36 * i, -4) for i in range(9)]; that(34.7, "vohoan1", -7, 0, 2.3, 0, .3, .5); nen("damdong2", 34.4, 41.6, -11, 1.05, 4000, vao=.3, ra=.5); [chuong(34.4 + .5 * i, 523 * 2 ** ((0, 4, 7, 12, 7)[i] / 12), -11, 2.0, .3) for i in range(5)]
[ding(37.0 + .16 * i, 2400 + 500 * rng.random(), -11, 1.0, 1.4 * (rng.random() - .5)) for i in range(11)]; ding(37.95, 1976, -7, 1.6)
# 10 đi qua đám đông
chan(38.9, 45.0, .56, BU, -9, 0); nen("gioroi2", 41.6, 45.2, -15, .6, 900, vao=.5, ra=.4); [P(42.0 + .45 * i, "muc" + str(1 + i % 2), -14, .6 * (-1) ** i, 1.3, dai=.3) for i in range(6)]; gam(42.2, 2.2, -17, 46); day(41.6, 47.5, (-24, -17, -12), -11, 1.0, .1)
# 11-13 đấm tượng
P(47.65, "co1", -10, 0, .7, .5, dai=.3); P(47.97, "gioroi1", -6, 0, 1.4, va=False, dai=.4, vao=.05, ra=.05); LANG.append((48.42, 48.49)); lon(48.5, [("dam1", 0, .7), ("da1", -2, .7), ("bung2", -4, .7)], 3, 38, 1.3); uych_ = lon(49.0, [("tiepdat1", -7, 1.0)], -9, 60, .4)
[P(49.98 + .09 * i, f"sannut{1 + i % 2}", -10 + 1.0 * i, .2 * (-1) ** i, 1.5 - .07 * i, dai=.4, ra=.15) for i in range(7)]; LANG.append((50.52, 50.59))
lon(50.6, [("bung1", 0, .7), ("da2", -1, .8), ("xuyendat1", -3, .7), ("tuong1", -2, .7)], 4, 34, 2.0); P(50.7, "maisap2", -5, 0, 1.0, dai=1.7, ra=.6); [P(51.1 + .15 * i, f"da{1 + i % 3}", -12 - .5 * i, .5 * (-1) ** i, 1.2, dai=.2) for i in range(9)]
# 14-15 đầu đá lăn; chết lặng
[P(52.65 + .11 * i + .012 * i * i, f"da{1 + i % 3}", -11 - .3 * i, -.5 + .08 * i, .9, dai=.14) for i in range(9)]; P(53.95, "kinh1", -9, .3, 1.5, dai=.35); P(53.95, "da1", -8, .3, 1.2, dai=.2); that(54.65, "ongo2", -4, 0, .8, 0, .02, .25)
# 16 năm kẻ nổi điên
P(55.64, "bungchay1", -2, 0, 1.0, dai=.75, ra=.2); nen("luanen1", 55.6, 56.4, -8, 1.1, vao=.1, ra=.1); lon(56.62, [("xuyendat2", -2, .8), ("dam1", -4, .6)], 2, 34, .9); P(56.7, "sannut1", -5, 0, 1.0, dai=.5)
[P(57.5 + .07 * i, f"kinh{1 + i % 2}", -7 - i, .3 * (-1) ** i, 1.5, dai=.4) for i in range(5)]; P(58.42, "thet1", -7, 0, 1.3, dai=.3); P(58.44, "soi1", -3, 0, 1.3, .3, dai=.3); [P(58.5 + .06 * i, "soi2", -11, .4 * (-1) ** i, 1.6, .3, dai=.2) for i in range(4)]
n = int(.9 * SR); x = np.arange(n) / SR; dat(59.5, loc(rng.standard_normal(n), 3500, 9500) * np.exp(-x * 3.4) * .1, -6, 0, "fx", .3); tram(59.7, -5, 42, 1.0); P(59.75, "namtay1", -8, 0, .7, dai=.35); gam(59.6, .95, -12, 40)
# 17-19
P(60.8, "ao1", -11, 0, .6, dai=.7); P(62.2, "ao3", -9, 0, .6, dai=.35); nen("gioroi2", 60.6, 66.4, -17, .8, 1400, vao=.4, ra=.5); ken(63.15, -12, -5); trong(63.15, -2); tram(64.7, -9, 46, .8)
chan(65.0, 66.5, .5, BU, -10, .1); [chuong(65.0 + .85 * i, 262, -5, 3.0, .6) for i in range(2)]; nen("damdong1", 64.9, 66.6, -13, .8, 1100, vao=.5, ra=.4)
M1 = [0, 4, 7, 12, 11, 7, 4, 7]
for i in range(9): note(.4 + .5 * i, M1[i % 8], -15, .3 * (-1) ** i)
for i in range(14): note(6.7 + .3 * i, (0, 3, 2, 5)[i % 4] - 12 + 12 * (i % 2), -14, .3 * (-1) ** i)
for i in range(17): note(16.3 + .5 * i, (0, 3, 7, 12, 10, 7, 3, 7)[i % 8] - 3, -13, .3 * (-1) ** i)
for i in range(9): note(25.0 + .55 * i, (-12, -5, 0, -6, -12, -5, 1, 0, -12)[i], -11, .3 * (-1) ** i)
dap(52.0, 60.4, 118, 2, -9, True); dap(60.9, 66.3, 100, 0, -11)
B = "../../whatif/01-shadow/giong/chuong7-%d.mp3"
VO = [(B % 1, .4, 0, None), (A2 + "f3a3640426.wav", 9.5, 3.12, None), (A2 + "dff6e31dd6.wav", 13.15, 0, None), (A2 + "b0719918c5.wav", 16.4, 0, None), (B % 2, 24.9, 0, None), (A2 + "07d7806996.wav", 32.9, 0, None), (A2 + "784fcc11f1.wav", 39.1, 1.82, None), (B % 3, 45.3, 0, None), (B % 4, 60.9, 0, None)]
for f in (A2 + "f3a3640426.wav", A2 + "784fcc11f1.wav"): assert os.path.exists(f)
H = ir(1.1, ((.14, .2),), 5200); r = tron("out/sfx_c7.wav", VO, [(0, 66.8, H, .3)], [], (48.5, 50.6, 56.62))
print([float(r(t, 1)) for t in range(0, 66, 3)])
