# Tiếng cho chương 5 (Shadow-C5, 52,4 s) -> out/sfx_c5.wav. Mốc khớp Chuong5.tsx
src1 = open("sfx_c1.py").read(); exec(src1[:src1.index("# 1-5. ngoài trời")].replace("67.6", "52.4"))
src3 = open("sfx_c3.py").read(); i = src3.index("def that("); exec(src3[i:src3.index("# A. đêm yên", i)])
def giotn(t, g, pan=0): x = np.arange(int(.16 * SR)) / SR; dat(t, np.sin(2 * np.pi * np.cumsum(620 + 1500 * x / .16) / SR) * np.exp(-x * 26) * np.minimum(1, x / .002) * .16, g, pan, "fx", 1.0)   # giọt nước rơi trong hang
def xoang(t, g): P(t, "ao2", g, 0, .8, .5, dai=.4)
# nền hang: gió hun hút, giọt nước vọng
for a, b in ((0, 16.9), (21.4, 52.2)): nen("hangtinh1", a, b, -13, .6, 700, vao=.5, ra=.4); nen("gioroi2", a, b, -24, .5, 900, vao=.5, ra=.4)
[giotn(t, -9 - 4 * (i % 3), (-.6, .5, .1, .7)[i % 4]) for i, t in enumerate((2.3, 4.1, 6.5, 8.9, 12.0, 15.9, 24.0, 26.3, 29.9, 33.2, 41.9, 45.9, 48.0))]
# 1-2. đặt xuống nước
ding(0.02, 1175, -4, 2.6); ding(.04, 1760, -8, 2.4); tram(.02, -5, 48, 1.4); that(.1, "mucchay1", -7, .5, 1.6, 0, .2, .6); nuoc(1.05, 1.9, -9, -6, 0); P(1.08, "co1", -9, 0, .8, .5, dai=.25); P(1.35, "co1", -12, 0, .9, .5, dai=.2); that(1.3, "naclen1", -13, .9, 1.4, -.3, .1, .4); chan(2.5, 3.5, .5, BU, -18, .3)
# 3-4. vuốt tóc, vẽ kính, khoe vai
[P(6.1 + .19 * i, "ao3", -17, .2, 1.5, dai=.12) for i in range(3)]; [ding(6.95 + .06 * i, 1568 * 2 ** ((0, 4, 7, 12, 16, 19)[i] / 12), -13 - i * .6, 1.3, .2) for i in range(6)]; ding(7.42, 2637, -8, 1.5)
P(8.2, "ao1", -9, .3, .7, dai=.4); [P(8.55 + .45 * i, "ao2", -14, .3, .6, dai=.2) for i in range(3)]; note(9.25, -5, -11); note(9.45, -9, -11)
# 5. vấp ngã
[P(10.1 + .28 * i, "co1", -10, -.2, .9, .5, dai=.18) for i in range(4)]; nuoc(11.25, 12.0, -6, -4, -.2); lon(11.3, [("tiepdat1", -10, 1.0)], -10, 64, .5); that(10.1, "naclen1", -12, 0, .9, -.3, .02, .3)
# 6. dỗi rồi ngồi xuống
P(13.15, "ao1", -12, .4, .8, dai=.35); xoang(14.5, -13); P(15.2, "co1", -14, .3, .7, .5, dai=.25)
# 7-8. ký ức
ding(16.88, 1976, -12, 2.2); nen("gioroi2", 16.9, 19.45, -24, .5, 900, vao=.2, ra=.2); de(17.0, 19.3, -23); gam(17.0, .9, -15); [P(18.0 + .33 * i, "ao1", -22, -.3, 1.4, dai=.2) for i in range(3)]
ding(19.43, 1760, -14, 1.8); nen("damdong1", 19.45, 21.4, -25, 1.0, 2400, vao=.2, ra=.2)
for t in (19.95, 20.45, 20.95): dat(t, BU[int(t * 7) % len(BU)], -3, 0, "fx", .3); tram(t, -7, 58, .3); P(t + .02, "muc2", -9, .1, .8, va=False, dai=.25, vao=.01, ra=.1)
# 9-11
ding(21.38, 1568, -14, 2.2); [ding(t, 2093, -18, 1.2, .1) for t in (22.9, 23.7)]; P(24.35, "ao2", -16, -.2, 1.0, dai=.3); that(25.6, "naclen1", -8, .5, 1.6, 0, .1, .3); P(27.0, "ao1", -13, 0, .9, dai=.35); tram(28.0, -11, 52, .8)
# 12. lửa bên trong ăn mòn bóng
nen("luanen1", 29.45, 33.1, -16, .8, vao=.5, ra=.3); [dat(30.9 + .07 * i, loc(rng.standard_normal(int(.012 * SR)), 1400, 8000) * np.hanning(int(.012 * SR)) * .3, -14 - 6 * rng.random(), rng.random() - .5, "fx", .3) for i in range(28)]
# 13-14. thứ gì lớn lên trong bóng tối; "Tôi."
day(33.2, 37.05, (-24, -17, -12), -8, 2.8, .05); that(33.4, "mucchay1", -9, 0, 3.6, 0, 1.2, .1); gam(35.0, 2.0, -6, 38); [trong(34.9 + .5 * i, -14 + 2 * i) for i in range(4)]; LANG.append((36.9, 37.08))
lon(37.1, [("bung1", -3, .6), ("xuyendat1", -3, .6), ("dam1", -4, .6)], 2, 32, 2.4); nen("gioroi1", 37.1, 39.5, -6, .8, vao=.04, ra=.25); ken(37.12, -12, -3); ken(37.12, -5, -6); day(37.1, 39.5, (-24, -12, -5, 0, 7), -5, .05, .2); that(37.15, "mucchay2", -3, 0, 2.3, 0, .05, .2); [trong(37.1 + .6 * i, 0 - i) for i in range(4)]
P(39.4, "gioroi1", -9, 0, 1.6, va=False, dai=.35, vao=.2, ra=.03); ding(39.72, 1319, -9, .9); note(39.9, -5, -11)
# 15-17
P(40.35, "ao2", -13, .2, .9, dai=.4); [ding(41.0 + .16 * i, 1568 * 2 ** ((0, 4, 7, 11)[i] / 12), -19, 2.0, .3 * (-1) ** i) for i in range(4)]; P(42.3, "ao1", -9, .2, .8, dai=.3); P(43.45, "ao3", -10, .2, .8, dai=.3); tram(43.5, -9, 50, .7); nuoc(44.0, 44.8, -14, -8, -.3)
that(45.9, "naclen1", -7, .5, 1.5, 0, .1, .3); P(47.45, "namtay1", -12, 0, .8, dai=.2); tram(47.5, -8, 50, .5)
# 18-19. buộc dây giày, vào thế
[P(t, "ao" + str(1 + i % 3), -8, (-.3, .3)[i % 2], 1.4, dai=.16) for i, t in enumerate((48.3, 48.55, 48.95, 49.2, 49.5))]; P(49.88, "soi1", -4, 0, .8, .3, dai=.3); lon(49.9, [("namtay2", -5, .9)], -5, 56, .6); trong(49.9, -1)
LANG.append((50.9, 50.97)); lon(51.0, [("tiepdat1", -4, .8), ("dam1", -7, .7)], -1, 42, 1.2); trong(51.0, 1); trong(51.25, -5); trong(51.5, -3); ding(51.02, 1175, -9, 1.6)
# nhạc: piano rất nhỏ, ấm dần
M1 = [0, 4, 7, 12, 11, 7, 4, 7, 5, 9, 12, 17, 16, 12, 9, 5]; day(1.8, 12.0, (-12, -5, 0, 4), -16, 1.2, .5); day(12.4, 24.0, (-15, -8, -3, 0), -13, 1.0, .6); day(24.2, 29.3, (-20, -13, -8), -14, .6, .4); day(40.2, 47.2, (-12, -5, 0, 4, 7), -13, 1.0, .4)
for i in range(18): note(3.0 + .5 * i, M1[i % 16], -17, .3 * (-1) ** i)
for i in range(24): note(12.6 + .48 * i, M1[i % 16] - 3, -14, .3 * (-1) ** i)
for i in range(10): note(24.4 + .5 * i, (0, 3, 7, 3, -2, 3, 7, 10)[i % 8] - 8, -15, .3 * (-1) ** i)
for i in range(14): note(40.3 + .5 * i, M1[i % 16], -13, .3 * (-1) ** i)
VO = [(A2 + "67c10f84d5.wav", 3.0, 0, None), (A2 + "59877078f1.wav", 9.9, 0, None), (A1 + "048.wav", 12.4, 0, None), (A2 + "b3ecc67ba1.wav", 24.3, 0, None), (A1 + "050.wav", 26.9, 0, None), (A1 + "051.wav", 36.35, 0, None), (A1 + "052.wav", 40.2, 0, None), (A1 + "053.wav", 46.0, 0, None)]
for f, t, a, b in VO: d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f])); print(os.path.basename(f), t, "->", round(t + d, 2))
H = ir(2.6, ((.18, .3), (.33, .22)), 3600); r = tron("out/sfx_c5.wav", VO, [(0, 16.9, H, .6), (16.9, 19.45, ir(.6, (), 4000), .4), (19.45, 21.4, ir(.9, ((.1, .15),), 5000), .35), (21.4, 53, H, .6)], [], (11.3, 37.1, 49.9, 51.0))
print([r(t, 1) for t in range(0, 52, 3)])
