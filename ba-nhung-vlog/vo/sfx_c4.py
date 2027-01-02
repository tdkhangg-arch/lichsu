# Tiếng cho chương 4 (Shadow-C4, 51,6 s) -> out/sfx_c4.wav. Mốc khớp Chuong4.tsx
src1 = open("sfx_c1.py").read(); exec(src1[:src1.index("# 1-5. ngoài trời")].replace("67.6", "51.6"))
src3 = open("sfx_c3.py").read(); i = src3.index("def that("); exec(src3[i:src3.index("# A. đêm yên", i)])
KH = (21.65, 22.95, 24.05, 25.75)
def khoa(t, g): ding(t, 1870, g, .5); ding(t + .012, 2630, g - 4, .35); P(t, "kinh1", g - 2, 0, 1.0, .2, dai=.12); tram(t, g + 4, 70, .35)           # tiếng "cạch" như khoá cửa
def timd(t, g): tram(t, g, 52, .28); tram(t + .17, g - 4, 46, .3)                                                                     # nhịp tim
def khongkhi(t0, t1, g): nen("gioroi1", t0, t1, g, 1.1, vao=.3, ra=.1)
# 1-7. mái ngói
nen("gioroi2", 0, 21.4, -20, .6, 1200, vao=.5, ra=.3); de(.3, 16.8, -17); [P(t, "bongluot2", -24, -.4, 1.4, .5, va=False, dai=.5) for t in (.6, 1.5)]
chan(2.2, 3.7, .42, BU, -13, .5, .1); P(2.8, "ao1", -12, -.1, 1.2, dai=.3); P(4.1, "ao2", -14, .2, .9, dai=.35); [ding(5.6 + .22 * i, 784 * 2 ** ((0, 4, 7, 11)[i] / 12), -20, 1.8, .3) for i in range(4)]
P(8.2, "ao3", -17, .1, .8, dai=.3); that(9.75, "mucchay1", -60, 0, .5); [ding(9.9 + .11 * i, 1047 * 2 ** ((0, 4, 7, 11, 14, 16)[i] / 12), -16, 1.9, .2) for i in range(6)]; P(10.75, "ao1", -14, -.3, 1.3, dai=.25); tram(11.95, -14, 90, .25); ding(11.97, 1568, -15, 1.8)
[P(12.75 + .45 * i, "ao" + str(1 + i % 3), -10, -.3, 1.15, dai=.22) for i in range(5)]; that(12.5, "mucchay2", -14, .5, 2.4, -.4, .2, .5); P(14.0, "ao2", -12, 0, .9, dai=.35)
[P(15.2 + .16 * i, "ao3", -19, 0, 1.6, dai=.1) for i in range(5)]; [P(16.15 + .2 * i, "ao2", -16, 0, 1.3, dai=.16) for i in range(3)]
# 8-9. đi ra vực
de(16.9, 21.2, -20); [chan(16.95 + .07 * k, 20.3, .47 + .02 * k, CO if "CO" in globals() else BU, -13 - 1.5 * k, (-.5, .5, 0)[k]) for k in range(3)]; that(18.4, "mucchay1", -10, 1, 1.7, 0, .2, .4); [P(18.5 + .37 * i, "choren" + str(1 + i % 4), -19, .1, .8, .3, va=False, dai=.3) for i in range(4)]
nen("gioroi1", 19.9, 32.3, -17, .7, 1600, vao=.5, ra=.05); P(20.45, "ao1", -11, 0, .8, dai=.4); day(20.3, 32.6, (-24, -17, -11), -9, 1.5, .1)
# 10-13. bốn cái khoá
khoa(KH[0], -3); bunglua = [P(KH[0], "bungchay" + str(1 + i), -8, -.3 + .6 * i, 1, dai=1.0) for i in range(2)]; [P(KH[0] + .15 + .5 * i, "gamgu" + str(1 + i % 2), -6, (-.6, .6)[i % 2], 1, .4, dai=1.2) for i in range(3)]; that(21.9, "cuoikhay2", -11, .2, 1.0, .5)
khoa(KH[1], -2); P(KH[1], "kinh2", -6, 0, .8, dai=.7); [ding(KH[1] + .05 * i, 2100 + 300 * (i % 5), -15 - i, .5, .3 * (-1) ** i) for i in range(12)]; lach = [tich(KH[1] + .03 * i, -12 - .4 * i, 2) for i in range(16)]
khoa(KH[2], -2); P(KH[2] - .05, "soi1", -4, .5, 1, dai=.5); P(KH[2], "soi2", -4, -.5, 1, dai=.5); that(24.1, "naclen1", -9, 0, 1.2, 0, .02, .3)
khoa(KH[3], -1); lon(KH[3] + .05, [("da1", -5, .6), ("dam2", -6, .6)], -1, 36, 1.8); nen("hangtinh1", 25.8, 27.8, -9, .4, 300, vao=.2, ra=.3); nen("hangtinh1", 27.6, 32.5, -17, .4, 300, vao=.2, ra=.1); that(26.3, "naclen1", -11, .9, 1.3, 0, .1, .3)
[trong(t, -7) for t in KH]; that(26.9, "cuoinhom2", -12, .5, 1.9, .2, .3, .5, .5)
# 14-16
chan(27.75, 29.5, .52, BU, -15, 0); that(29.6, "naclen1", -3, 0, 1.55, 0, .05, .3); [timd(31.15 + .62 * i, -5 + i) for i in range(3)]; that(28.2, "cuoinhom1", -24, .5, 1.3, -.4, .2, .4, .5)
# 17. một ngón tay, rồi lặng hẳn
LANG.append((32.45, 32.94)); ding(32.95, 1318, -3, 3.0); ding(32.96, 1976, -9, 2.4); tram(32.95, -6, 60, .9); LANG.append((33.3, 33.88)); [tich(33.9 + .02 * i, -9 - .5 * i, 2) for i in range(10)]; P(33.9, "kinh1", -8, 0, 1.2, dai=.5); P(33.92, "soi1", -10, 0, 1.3, dai=.3); P(34.3, "ao3", -11, 0, .7, dai=.5); P(34.6, "gioroi1", -7, 0, .8, va=False, dai=.5, vao=.25, ra=.15); that(35.05, "ongo2", -60, 0, .5)
# 18. cái bóng nổi giận
gam(35.5, 1.5, 0, 40); ding(35.55, 233, -10, 2.2); P(35.98, "xuyendat1", -6, 0, .7, dai=1.0); lon(36.0, [("bung1", -7, .6), ("dam1", -6, .6)], 0, 34, 1.6); that(36.0, "mucchay2", -3, 0, 1.1, 0, .05, .3); gam(36.25, .9, 2, 62); ken(36.0, -14, -4); trong(36.0, 0)
# 19-20. rơi
khongkhi(37.0, 42.3, -8); nen("gioroi2", 37.0, 47.0, -14, .7, 1500, vao=.1, ra=.2); nen("gioroi1", 42.2, 47.0, -19, .7, 1200, vao=.3, ra=.3); that(37.6, "naclen1", -12, .9, 2.0, 0, .2, .4); [timd(42.6 + 1.0 * i, -11 - i) for i in range(4)]; that(43.2, "naclen1", -8, .5, 2.2, 0, .3, .6)
# 21-22. không phải đêm nay
LANG.append((46.75, 46.95)); gam(46.95, .6, 0, 44); nen("gioroi1", 46.95, 47.55, -8, 1.15, vao=.05, ra=.2); nen("gioroi1", 47.4, 48.95, -23, 1.15, vao=.15, ra=.1); nen("gioroi1", 48.85, 50.45, -6, 1.2, vao=.08, ra=.04); that(48.8, "mucchay1", -4, 0, 1.6, 0, .05, .2); tram(48.9, 1, 40, 1.4); trong(48.9, 1); trong(49.15, -3); [ding(48.9 + .1 * i, 587 * 2 ** ((0, 7, 12, 16)[i] / 12), -11, 1.9, .2 * (-1) ** i) for i in range(4)]; [trong(49.35 + .2 * i, -9 + 1.5 * i) for i in range(6)]
LANG.append((50.38, 50.44)); lon(50.45, [("namtay1", -3, .9), ("dam1", -7, .7)], -1, 48, 1.6); ding(50.45, 1175, -3, 2.4); ding(50.47, 1760, -7, 2.2)
# nhạc: dịu một cách đáng ngờ, rồi chùng xuống; đoạn rơi là bài ru
day(0, 12.3, (-12, -5, 0, 4), -15, 1.0, .5); day(12.3, 20.2, (-15, -8, -3, 0), -13, .6, .6); day(29.5, 32.4, (-20, -13, -8), -12, .4, .05); day(42.2, 46.9, (-12, -5, 0, 4, 11), -13, .8, .15); day(47.9, 50.4, (-17, -10, -5, 0), -9, .1, .05)
M1 = [0, 4, 7, 12, 11, 7, 4, 7, 5, 9, 12, 17, 16, 12, 9, 5]
for i in range(30): ding(.6 + .39 * i, 523 * 2 ** (M1[i % 16] / 12), -20, 1.4, .35 * (-1) ** i)
for i in range(17): note(12.5 + .45 * i, M1[i % 16] - 3, -15, .3 * (-1) ** i)
for i in range(11): ding(42.5 + .42 * i, 523 * 2 ** (M1[i % 16] / 12), -15, 1.9, .3 * (-1) ** i)
A3 = "../../whatif/01-shadow/build/audio/"
VO = [(A2 + "6fee0eb683.wav", .5, 0, None), (A1 + "037.wav", 7.6, 0, None), (A1 + "038.wav", 12.4, 0, None), (A2 + "0c037bdc56.wav", 20.0, 0, None), (A1 + "040.wav", 27.9, 0, None), (A1 + "041.wav", 32.6, 0, None), (A2 + "74a1962669.wav", 37.0, 0, None), (A1 + "044.wav", 47.5, 0, None)]
for f, t, a, b in VO: d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f])); print(os.path.basename(f), t, "->", round(t + d, 2))
r = tron("out/sfx_c4.wav", VO, [(0, 16.9, ir(.9, ((.16, .12),), 4200), .35), (16.9, 37.0, ir(1.2, ((.22, .2),), 3800), .4), (37.0, 52, ir(2.4, ((.2, .3), (.36, .22)), 3400), .65)], [], (*KH, 32.95, 36.0, 48.9, 50.45))
print([r(t, 1) for t in range(0, 51, 3)])
