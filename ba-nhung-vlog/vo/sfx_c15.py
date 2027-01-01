# Tiếng chương 15 (Shadow-C15, 97 s) -> out/sfx_c15.wav. Mốc khớp Chuong15.tsx
s8 = open("sfx_c8.py").read(); exec(s8[:s8.index("nen(\"gioroi2\"")].replace("75.6", "97.0"))
def chay(a, b, n, g, v=.3):
    t = a
    while t < b: P(t, f"bungchay{1 + 0}" if 0 else "tiepdat1", g, v * ((t - a) / (b - a) - .5), 1.5, dai=.12); t += n
# sàn đấu, tắt nắng
nen("gioroi2", 0, 11.6, -18, .7, 900, vao=.5, ra=.2); nen("damdong1", 0, 11.6, -24, .9, 1500, vao=.5, ra=.3); [tho_(.5 + 1.1 * i, -11, 1.0, .35) for i in range(2)]; P(2.15, "co1", -9, 0, 1.9, dai=.1); tich(2.16, -4); P(2.25, "luanen1", -16, 0, 1.6, dai=.35, ra=.25); day(0, 6.0, (-24, -17, -9), -15, 1.5, .8); tram(5.2, -10, 42, 1.0)
P(6.5, "muc1", -9, .2, .9, dai=.5); [P(8.0 + .35 * i, "ao" + str(1 + i % 3), -13, .2 * (-1) ** i, 1.1, dai=.2) for i in range(4)]; note(8.3, -12, -10); note(8.75, -13, -10)
[lon(10.0 + .62 * i, [("tiepdat1", -7, .8)], -9, 60, .4) for i in range(2)]; P(10.5, "da1", -8, -.2, 1.1, dai=.35); chay(10.7, 16.6, .19, -11); [trong(10.5 + .25 * i, -11 + .22 * i) for i in range(20)]; P(11.5, "gioroi1", -8, 0, 1.2, va=False, dai=.5, vao=.05, ra=.2); nen("gioroi2", 11.6, 24.0, -12, 1.0, 1900, vao=.2, ra=.4); nen("damdong1", 13.0, 15.0, -24, 1.1, 1900, vao=.2, ra=.2)
[tho_(16.5 + .55 * i, -9, 1.25, .3) for i in range(4)]; LANG.append((18.9, 19.15)); tram(19.0, -6, 40, 1.1); lon(19.95, [("dam1", -9, .6)], -4, 38, .9); P(20.0, "gioroi1", -7, 0, .7, va=False, dai=.7, vao=.3, ra=.1); ding(20.1, 740, -13, 1.6)
# trượt chân
[P(21.2 + .09 * i, f"sannut{1 + i % 2}", -10 + 2 * i, 0, 1.5, dai=.2) for i in range(4)]; lon(21.56, [("da2", -3, 1.0), ("da3", -6, 1.2)], -4, 55, .6); P(21.8, "gioroi1", -5, 0, .9, va=False, dai=.9, vao=.05, ra=.1); lon(22.72, [("tiepdat1", -2, .9), ("da1", -6, 1.3)], -2, 52, .5); [P(23.0 + .22 * i, "da1", -15 - i, .2, 1.7, dai=.2) for i in range(4)]
nen("gioroi1", 23.2, 34.9, -19, .6, 900, vao=.4, ra=.4); day(23.2, 33.9, (-26, -19, -14, -10), -13, 1.6, .5); [trong(24.0 + 1.1 * i, -12) for i in range(9)]; [(P(t, "da1", -10, 0, 1.6, dai=.16), tram(t, -12, 46, .5)) for t in (26.55, 27.05, 27.55)]; P(28.2, "ao2", -11, 0, .9, dai=.5); [tho_(30.8 + .7 * i, -11, 1.3, .25) for i in range(3)]
LANG.append((33.6, 33.9)); lon(33.98, [("tiepdat2", -4, .9)], -2, 46, .6); P(34.0, "gioroi1", -3, .1, 1.2, va=False, dai=.75, vao=.04, ra=.1); lon(34.92, [("tiepdat1", -2, .8), ("da1", -8, .9)], 0, 44, .7)
# đám đông, nhân chứng
nen("damdong2", 34.9, 43.0, -19, 1.0, 2400, vao=.3, ra=1.0); that(35.0, "ongo1", -12, 0, .9, 0, .03, .3); nen("gioroi2", 39.5, 60.6, -19, .6, 800, vao=1, ra=.5); P(42.25, "muc1", -11, .1, .9, dai=.4); ding(41.55, 988, -15, 2.0); day(43.2, 53.3, (-24, -17, -12, -5), -12, 2.0, .8); [P(43.7 + .3 * i, "muc" + str(1 + i % 2), -15, .4 * (-1) ** i, .7, dai=.5) for i in range(6)]
[(P(47.45 + .62 * i, "muc2", -12, -.5 + .25 * i, 1.2, dai=.35), ding(47.6 + .62 * i, 784 * 2 ** ((0, 2, 4, 7, 9)[i] / 12), -14, 1.8)) for i in range(5)]; n = int(2.6 * SR); x = np.arange(n) / SR; dat(50.7, loc(rng.standard_normal(n), 3500, 9000) * np.hanning(n) * .05, -5, 0, "fx", .4); [ding(51.0 + .35 * i, 1568 * 2 ** (-(0, 2, 4, 7, 9, 12)[i] / 12), -16 - i, 2.0) for i in range(6)]
for i, t in enumerate((53.9, 54.4, 54.9, 55.4, 55.95)): lon(t + .28, [("dam1", -8 + i, .7)], -4 + i, 40, .9); P(t, "muc1", -7, -.4 + .2 * i, .8, dai=.45); trong(t + .3, -4 + .8 * i)
that(56.2, "ongo2", -10, 0, .9, 0, .03, .4); chan(56.9, 58.7, .32, BU, -9, 0); nen("damdong1", 56.6, 60.6, -20, .85, 1500, vao=.2, ra=.5); [trong(58.8 + .45 * i, -9) for i in range(4)]
# rạp bóng
nen("gioroi2", 60.6, 76.2, -20, .5, 700, vao=.5, ra=.6); ken(61.5, -5, -9); day(60.8, 69.0, (-24, -17, -12), -10, 1.0, .1); [P(62.0 + .22 * i, "muc1", -11, .2, .7, dai=.4) for i in range(5)]
[P(64.65 + .15 * i, "tiepdat1", -9, -.4 + .1 * i, 1.2, dai=.12) for i in range(7)]; gam(64.75, .9, -7, 62); P(64.65, "bungchay2", -9, -.2, .9, dai=1.0, ra=.3); [P(65.95 + .05 * i, "kinh1", -9, 0, 1.3 + .1 * i, dai=.3) for i in range(6)]; ding(66.0, 2093, -11, 1.2); [P(66.68 + .17 * i, "co1", -11, .3 * (-1) ** i, 1.5, .5, dai=.14) for i in range(5)]; [ding(66.7 + .2 * i, 622 * (1 + .12 * (i % 2)), -13, .7) for i in range(5)]
P(64.7, "choren1", -6, -.3, .9, dai=1.0, ra=.2); LANG.append((68.55, 69.0)); tich(69.05, -2); P(69.1, "gioroi1", -7, 0, .7, va=False, dai=2.0, vao=.3, ra=1.0); tram(69.06, -4, 38, 1.4); day(69.9, 76.2, (-28, -21, -16, -12), -13, 1.2, .8); ding(71.0, 523, -14, 3.0); ding(72.4, 466, -14, 3.0); P(74.35, "ao2", -9, 0, .8, dai=.4); [P(74.9 + .25 * i, "ao" + str(1 + i % 3), -16, .5 * (-1) ** i, .9, dai=.3) for i in range(5)]
# mất hết
for i in range(5): t = 76.75 + .42 * i; lon(t, [("da2", -5, 1.1), ("tiepdat2", -7, 1.0)], -5, 60, .4); P(t + .5, "da3", -12, -.4 + .2 * i, 1.2, dai=.3)
nen("damdong1", 79.0, 83.2, -23, .9, 1500, vao=.3, ra=.3); P(80.5, "co1", -4, 0, .6, .6, dai=.4); [tich(80.55 + .07 * i, -9) for i in range(6)]; [tich(81.2 + .1 * i, -11 + i) for i in range(7)]; lon(81.95, [("tiepdat2", -6, .8)], -6, 60, .5); chuong(81.96, 262, -11, 1.6); n = int(.75 * SR); dat(83.5, loc(rng.standard_normal(n), 2500, 7000) * np.hanning(n) * .09, -4, .2, "fx", .1); P(83.15, "ao3", -11, 0, 1.9, dai=.2)
[note(83.3 + .5 * i, (-12, -5, 0, 4, 7, 4)[i % 6], -13) for i in range(7)]
# tên của cậu
that(87.4, "vohoan1", -12, 0, 3.0, 0, .5, .6); nen("damdong2", 87.2, 90.9, -15, 1.05, 3600, vao=.4, ra=.4); lon(88.95, [("dam1", -6, .9)], -4, 50, .9); [chuong(88.95 + .09 * i, 523 * 2 ** ((0, 4, 7, 12)[i] / 12), -9, 2.4) for i in range(4)]; day(88.9, 91.0, (-12, -5, 0, 4), -9, .2, .6)
# cây lau nhà
[P(91.0 + .48 * i, "go1" if os.path.exists("tieng/go1.wav") else "tiepdat1", -13, 0, .9, dai=.25) for i in range(5)]; [note(91.1 + .5 * i, (-12, -5, 0, -5, -9, -5, 0, 4)[i % 8], -13) for i in range(8)]; P(95.1, "gioroi1", -11, 0, 1.7, va=False, dai=.4, vao=.1, ra=.05); lon(95.55, [("tiepdat2", -2, 1.0), ("da1", -12, 1.5)], -5, 70, .4); ding(95.95, 1175, -10, 1.6); note(96.0, -12, -6); note(96.15, -5, -7)
B = "../../whatif/01-shadow/giong/"
VO = [(B + "chuong15-1.mp3", .6, 0, None), (B + "chuong15-2.mp3", 10.3, 0, None), (A1 + "154.wav", 23.3, 2.4, None), (A1 + "155.wav", 30.8, 0, None), (A2 + "d68468d5d2.wav", 32.7, 0, None), (A1 + "157.wav", 35.2, 0, None), (A1 + "158.wav", 40.0, 0, 3.05), (A1 + "158.wav", 43.5, 5.6, 9.1), (B + "chuong15-3.mp3", 47.1, 0, None), (A1 + "158.wav", 53.7, 9.2, None), (A1 + "159.wav", 56.7, 0, None), (A2 + "9ccf504a89.wav", 60.8, 0, None), (A1 + "161.wav", 70.3, 0, None), (A2 + "1da4d5e144.wav", 76.5, 0, None), (A1 + "163.wav", 83.1, 0, None), (A2 + "432d29e3f6.wav", 87.5, 0, None), (A1 + "165.wav", 91.0, 0, None)]
H = ir(1.8, ((.16, .25), (.3, .15)), 5000); r = tron("out/sfx_c15.wav", VO, [(0, 97.0, H, .35)], [(63.5, 69.6, .4), (53.7, 56.1, .5)], (22.72, 34.92, 69.06))
print([float(r(t, 1)) for t in range(0, 96, 4)])
