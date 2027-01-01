# Tiếng cho chương 3 (Shadow-C3, 48 s) -> out/sfx_c3.wav. Mốc khớp Chuong3.tsx
src1 = open("sfx_c1.py").read(); exec(src1[:src1.index("# 1-5. ngoài trời")].replace("67.6", "69.7"))
KA, KB = 10.4, 21.7
def tho_(t, g, p=1.0, d=.5): n = int(d * SR); dat(t, loc(rng.standard_normal(n), 400 * p, 2200 * p) * np.hanning(n) * .08, g, 0, "fx", .3)
def phan(t, d, g): n = int(d * SR); x = np.arange(n) / SR; dat(t, loc(rng.standard_normal(n), 1900, 6000) * (.6 + .4 * np.sin(2 * np.pi * 31 * x)) * np.minimum(1, x / .01) * np.minimum(1, (d - x) / .05) * .14, g, .2, "fx", .35)
def dan_(t, i, g, nang=True):                                  # đòn của cái bóng: gió, vải, tiếng bặt ngắn
    P(t - .03, "vung" + str(1 + i % 4), g, .2 * (-1) ** i, 1.1 + .08 * (i % 3), .3, dai=.3); P(t, "ao" + str(1 + i % 3), g - 3, 0, 1.3, .2, dai=.18)
    if nang: tram(t, g - 1, 62, .3)
# 1-3. đêm sáu tuổi
nen("gioroi2", 0, 11, -23, .5, 900, vao=.4, ra=.5); de(.4, 11, -21); P(.9, "muc1", -13, 0, .5, va=False, dai=2.0, vao=.5, ra=.7); day(.4, 4.6, (-24, -23, -17), -11, 1.2, .8); [tich(.3 + .5 * i, -23, .7) for i in range(20)]
P(4.55, "ao2", -16, 0, 1.5, dai=.25); [ding(4.6 + .16 * i, 1047 * 2 ** ((0, 4, 7, 12, 16)[i % 5] / 12), -17, 1.4, .1 * i - .2) for i in range(5)]; [P(4.9 + .7 * i, "ao1", -22, .2 * (-1) ** i, 1.6, dai=.2) for i in range(7)]
ding(9.2, 1568, -14, 2.2); ding(9.22, 784, -16, 2.0)
# 4-6. mười năm sau, ngủ, hai mắt mở
nen("gioroi2", 9.2, 31.6, -21, .6, 1200, vao=.4, ra=.5); de(9.6, 18.0, -19); P(10.3, "ao2", -15, 0, 1.0, dai=.35); P(11.2, "cay2", -19, -.2, .7, dai=.2); [tho_(t, -12, .6, 1.1) for t in (11.9, 13.3, 17.6, 21.2, 29.0, 30.9)]
LANG.append((13.9, 14.4)); ding(14.5, 1175, -8, 1.8); ding(14.6, 1760, -11, 1.7); tram(14.5, -9, 42, 1.2); ding(15.1, 1175, -14, .9); day(14.4, 16.4, (-24, -17, -11), -10, .2, .5)
# 7. trèo xuống
P(16.05, "muc1", -8, 0, .8, va=False, dai=1.0, vao=.15, ra=.3); P(16.6, "bongluot1", -8, 0, .9, .4, va=False, dai=.5); lon(16.95, [("tiepdat1", -13, 1.3), ("ao3", -11, .9)], -12, 60, .4); tich(17.05, -14, .6)
# 8. lớp học
nen("damdong1", 18.05, 20.95, -25, 1.0, 2400, vao=.1, ra=.1); [chim(t, f, -14, p) for t, f, p in ((18.5, 3600, -.6), (20.1, 4000, -.4))]; [phan(18.3 + .33 * i, .16, -12) for i in range(4)]; [dan_(18.9 + .5 * i, i, -16, False) for i in range(4)]; P(20.0, "gioroi1", -18, 0, 1.5, va=False, dai=.4, vao=.1, ra=.2)
# 9. nó nghe hết
P(20.95, "ao1", -11, 0, 1.0, dai=.25); [dan_(21.35 + .52 * i, i, -11 + .5 * i) for i in range(4)]; [trong(21.35 + .52 * i, -10 + .5 * i) for i in range(4)]; [trong(21.61 + .52 * i, -12) for i in range(4)]
# 10. đêm 1: ngã
trong(23.3, -6); dan_(23.75, 1, -9); P(24.0, "ao3", -11, 0, 1.3, dai=.2); lon(24.18, [("dam3", -11, 1.3), ("cay1", -12, .8)], -12, 70, .4); [ding(24.3 + .1 * i, 1976 - 120 * i, -18, .4, .2 * (-1) ** i) for i in range(4)]; tho_(24.45, -8)
# 11. đêm 1.000
trong(24.85, -5); [dan_(24.95 + .4 * i, i, -10) for i in range(3)]; [trong(24.95 + .2 * i, -12 - 3 * (i % 2)) for i in range(6)]
# 12. đêm 3.650: trống dồn
trong(26.15, -5); [dan_(26.35 + .27 * i, i, -10) for i in range(9)]; [trong(26.35 + .135 * i, -10 - 4 * (i % 2)) for i in range(18)]; [tich(26.2 + .05 * i, -17, 1.5) for i in range(34)]; ken(26.3, -12, -11); lon(28.51, [("dam1", -6, .8)], -4, 44, 1.2); P(28.35, "gioroi1", -12, 0, .8, va=False, dai=.7, vao=.3, ra=.3)
# 13. kéo chăn
de(28.9, 31.5, -18); P(29.35, "ao2", -9, 0, .7, .3, dai=.7); P(29.8, "ao1", -11, 0, .7, .3, dai=.6); [P(30.75 + .45 * i, "ao3", -18, 0, .8, dai=.15) for i in range(2)]; tho_(28.95, -8, .9)
# 14-17. giáo sư, gãi đầu
nen("damdong1", 31.6, 32.6, -24, 1.0, 2400, vao=.05, ra=.2); nen("damdong1", 34.9, 47.6, -31, 1.0, 1800, vao=.3, ra=.4); chim(31.9, 3500, -15, -.6); tich(32.35, -9, .5); P(33.15, "cay2", -17, 0, .8, dai=.2); [tich(34.95 + .5 * i, -14, .8) for i in range(12)]
def gai(t0, n, g, p): [dat(t0 + .15 * i, loc(rng.standard_normal(int(.1 * SR)), 1200 * p, 5000 * p) * np.hanning(int(.1 * SR)) * .1, g, .1, "fx", .2) for i in range(n)]
gai(36.4, 9, -2, 1.1); gai(37.6, 9, -5, .55); P(37.35, "muc2", -17, .2, 1.0, va=False, dai=.3, vao=.05, ra=.1)
x = np.arange(int(.22 * SR)) / SR; dat(40.56, np.sin(2 * np.pi * np.cumsum(760 + 2600 * x) / SR) * np.sin(np.pi * x / .22) * .09, -6, .2, "fx", .3); LANG.append((40.8, 41.5)); tich(41.24, -12, 1.8); P(41.75, "muc2", -11, .2, 1.3, va=False, dai=.3, vao=.02, ra=.1); tich(41.78, -8, .6)
# 18-19. băng quấn tay
LANG.append((42.45, 42.6)); lon(42.62, [("dam2", -7, .7)], -3, 40, 1.4); ken(42.62, -12, -7); P(42.7, "gioroi1", -13, 0, .7, va=False, dai=1.4, vao=.05, ra=.9); [P(43.5 + .5 * i, "ao" + str(1 + i), -13, .3 * (-1) ** i, .8, dai=.3) for i in range(3)]; note(45.5, -5, -10); note(45.72, -9, -10); lon(46.45, [("dam1", -9, .7)], -6, 42, 1.3); day(46.3, 47.8, (-24, -17, -12), -11, .2, .4)
# nhạc
M1 = [0, 4, 7, 12, 11, 7, 4, 7, 5, 9, 12, 17, 16, 12, 9, 5]; day(4.6, 9.2, (-12, -5, 0, 4), -15, .6, .4); day(9.2, 14.0, (-15, -8, -3, 0), -14, .5, .5); day(17.0, 23.2, (-17, -10, -5), -13, .6, .2); day(28.7, 31.7, (-12, -5, 0, 4, 11), -11, .5, .4); day(42.6, 45.3, (-24, -17, -12), -10, .1, .3)
for i in range(13): ding(4.7 + .35 * i, 523 * 2 ** (M1[i % 16] / 12), -19, 1.3, .35 * (-1) ** i)
for i in range(9): note(9.5 + .47 * i, M1[i % 16] - 3, -15, .3 * (-1) ** i)
for i in range(8): ding(28.9 + .34 * i, 523 * 2 ** (M1[i % 16] / 12), -17, 1.6, .35 * (-1) ** i)
for i in range(7): note(18.2 + .38 * i, (0, 3, 7, 3)[i % 4] - 5, -15, .3 * (-1) ** i)
for i in range(13): note(34.9 + .42 * i, (0, 7, 4, 7, -1, 7, 2, 7)[i % 8] - 5, -16, .3 * (-1) ** i)
# chèn đoạn bóng quỷ: dời toàn bộ tiếng cũ theo hình (trước giây 9,2 cũ: +KA, sau đó: +KB)
for k in BUS:
    B = BUS[k]; Z = np.zeros_like(B); c, a, b = (int(x * SR) for x in (9.2, KA, KB)); f = int(.12 * SR); X1 = B[:c + f].copy(); X1[-f:] *= np.linspace(1, 0, f)[:, None]; Z[a:a + c + f] += X1; X2 = B[c:N - b].copy(); X2[:f // 4] *= np.linspace(0, 1, f // 4)[:, None]; Z[c + b:c + b + len(X2)] += X2; BUS[k] = Z
def that(t, n, g, tu=0, dai=None, pan=0, vao=.02, ra=.25, v=.25, bus="fx", hi=None):
    y, _ = lay(n); y = y[int(tu * SR):].copy(); y = y[:int(dai * SR)] if dai else y; y = y / (np.sqrt((y ** 2).mean()) + 1e-9) * .07; y = loc(y, 90, hi); k = int(vao * SR); y[:k] *= np.linspace(0, 1, k); k = min(len(y), int(ra * SR)); y[-k:] *= np.linspace(1, 0, k); dat(t, y, g, pan, bus, v)
def gam(t, d, g, f=46):                                        # tiếng gầm rất trầm trong cổ họng của bóng quỷ
    x = np.arange(int(d * SR)) / SR; y = np.tanh(3 * np.sin(2 * np.pi * np.cumsum(f * (1 + .1 * np.sin(2 * np.pi * 1.3 * x))) / SR) * (.55 + .45 * np.sin(2 * np.pi * 23 * x + 2 * np.sin(2 * np.pi * 3 * x)))); y = loc(y + .5 * loc(rng.standard_normal(len(x)), 80, 420), 38, 700) * np.sin(np.pi * x / d) ** .7 * .2; dat(t, y, g, 0, "fx", .5)
# A. đêm yên, vệt đen, quỷ bò ra, sừng, vuốt, nuốt
nen("gioroi2", 0, 10.5, -21, .5, 900, vao=.4, ra=.3); de(.3, 2.6, -19); [tich(.3 + .5 * i, -21, .7) for i in range(6)]; that(1.0, "mucchay1", -6, 0, 4.6, .3, .8, .8, .5); day(.8, 10.3, (-24, -23, -17, -11), -9, 2.5, .15); gam(3.5, 2.0, -5); [P(t, "choren" + str(1 + i), -12, .3, .6, .4, va=False, dai=.5) for i, t in enumerate((3.7, 4.2, 4.8))]
P(6.0, "xuyendat1", -13, .3, .7, dai=1.0); tram(6.0, -3, 36, 1.4); ding(6.0, 233, -12, 2.0); gam(6.1, .9, -3, 52); P(6.05, "bung1", -14, 0, .6, dai=.6)
that(7.05, "mucchay2", -6, .5, 1.3, -.2, .2, .2, .5); [tich(7.25 + .16 * i, -9 + .5 * i, 2.2) for i in range(7)]; gam(8.4, 1.9, -2, 42); trong(9.4, -3); ken(9.35, -14, -6); that(9.0, "ongo1", -60, 0, .5); LANG.append((10.25, 10.4))
# quỷ rình trên tường rồi khựng lại khi nghe chúc ngủ ngon
gam(KA + .9, 2.3, -11); gam(KA + 3.6, 2.4, -12); x = np.arange(int(.3 * SR)) / SR; dat(KA + 7.85, np.sin(2 * np.pi * np.cumsum(240 + 420 * x) / SR) * np.sin(np.pi * x / .3) * .1, -7, .4, "fx", .4); [P(KA + 8.45 + .33 * i, "ao1", -20, .4, 1.1, dai=.2) for i in range(3)]
# B. được thuần hoá
Q = KA - 0.0; that(Q + 9.2, "mucchay2", -13, 0, 3.0, 0, .6, .8, .4); [ding(Q + 10.6 + .14 * i, 784 * 2 ** ((0, 4, 7, 11, 14)[i] / 12), -14, 1.8, .15 * i - .3) for i in range(5)]; nen("gioroi2", Q + 9.2, Q + 20.5, -23, .6, 1100, vao=.3, ra=.2); de(Q + 12.3, Q + 18.2, -21)
[P(Q + t, "bongluot" + str(1 + i), -17, 0, 1.1, .4, va=False, dai=.5) for i, t in enumerate((13.35, 14.35))]; P(Q + 15.7, "choren2", -16, 0, .9, .5, va=False, dai=.6); [ding(Q + 15.75 + .07 * i, 1568 * 2 ** ((0, 2, 4, 7, 9)[i % 5] / 12), -19 - .4 * i, .9, .6 * (-1) ** i) for i in range(12)]; that(Q + 17.0, "mucchay1", -14, 1, 1.0, 0, .2, .4); ding(Q + 18.02, 1047, -11, 2.2); ding(Q + 18.05, 1568, -14, 2.0); [P(Q + t, "ao" + str(1 + i), -16, .2, 1.3, dai=.25) for i, t in enumerate((18.6, 18.9, 19.5))]; that(Q + 19.5, "cuoinhom1", -60, 0, .5)
day(Q + 10.7, Q + 20.5, (-12, -5, 0, 4, 11), -12, 1.0, .3)
for i in range(28): ding(Q + 10.9 + .34 * i, 523 * 2 ** ((0, 4, 7, 12, 11, 7, 4, 7, 5, 9, 12, 17, 16, 12, 9, 5)[i % 16] / 12), -18, 1.5, .35 * (-1) ** i)
VO = [(A2 + "c3quyA.wav", .5, 0, None), (A2 + "c3ngu1.wav", .5 + KA, 0, None), (A2 + "c3quyB.wav", 19.9, 0, None), (A2 + "c3ngu2.wav", 9.1 + KB, 0, None), (A1 + "030.wav", 10.7 + KB, 0, None), (A2 + "553d78a875.wav", 16.0 + KB, 0, None), (A2 + "6fb8c1e04a.wav", 23.3 + KB, 0, None), (A1 + "033.wav", 31.7 + KB, 0, None), (A1 + "034.wav", 34.8 + KB, 0, None), (A1 + "035.wav", 42.9 + KB, 0, None)]
for f, t, a, b in VO: d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f])); print(os.path.basename(f), t, "->", round(t + d, 2))
r = tron("out/sfx_c3.wav", VO, [(0, 18.1 + KB, ir(.6, (), 4000), .4), (18.1 + KB, 20.9 + KB, ir(.9, ((.1, .15),), 5000), .35), (20.9 + KB, 31.6 + KB, ir(.6, (), 4000), .4), (31.6 + KB, 70, ir(.9, ((.1, .15),), 5000), .35)], [], (6.0, 9.4, 16.95 + KB, 24.18 + KB, 28.51 + KB, 42.62 + KB, 46.45 + KB))
print([r(t, 1) for t in range(0, 69, 4)])
