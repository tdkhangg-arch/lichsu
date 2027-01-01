# Tiếng cho chương 2 (Shadow-C2, 62 s) -> out/sfx_c2.wav. Mốc khớp Chuong2.tsx
src1 = open("sfx_c1.py").read(); exec(src1[:src1.index("# 1-5. ngoài trời")].replace("67.6", "62"))
def coi(t, d, g, f=620):                                       # còi hơi nước: ba nốt chồng nhau, hơi lẫn tiếng
    x = np.arange(int(d * SR)) / SR; v = 1 + .012 * np.sin(2 * np.pi * 7 * x); e = np.minimum(1, x / .03) * np.minimum(1, (d - x) / .08); s = sum(a * np.sin(2 * np.pi * np.cumsum(f * r * v * (1 - .05 * np.exp(-x * 18))) / SR) for r, a in ((1, .5), (1.26, .4), (1.5, .3))); dat(t, (np.tanh(1.5 * s) * .11 + loc(rng.standard_normal(len(x)), 1500, 7000) * .035) * e, g, .1, "fx", .6)
def chay(t0, t1, g, pan=0): nen("luanen1", t0, t1, g, 1.0, vao=.12, ra=.3)
def bupboc(t, g): n = int(.5 * SR); x = np.arange(n) / SR; dat(t, loc(rng.standard_normal(n), 120, 2600) * np.minimum(1, x / .05) * np.exp(-x * 7) * .3, g, 0, "fx", .3)   # lửa bùng
def lach(t0, t1, n, g, hi=9000):                               # tiếng nổ lách tách nhỏ
    for i in range(n): t = t0 + (t1 - t0) * rng.random(); m = int((.006 + .01 * rng.random()) * SR); dat(t, loc(rng.standard_normal(m), 1400, hi) * np.hanning(m) * .3, g - 8 * rng.random(), rng.random() - .5, "fx", .3)
def bangn(t, g, n=10):                                         # băng kết lại: chuông thuỷ tinh rất nhỏ, dồn nhanh
    for i in range(n): ding(t + .09 * i * (1 + .03 * i), 2300 * 2 ** (rng.integers(0, 9) / 6), g - .5 * i, .5, rng.random() - .5)
    lach(t, t + .1 * n, 5 * n, g + 4)
def vo(t, g, n=14, r=.05):                                     # một tiếng vỗ tay của cả phòng, tay không đều nhau
    for i in range(n): m = int(.035 * SR); x = np.arange(m) / SR; dat(t + r * (rng.random() - .35), loc(rng.standard_normal(m), 700, 4800) * np.exp(-x * 130) * .26, g - 6 * rng.random(), 1.6 * (rng.random() - .5), "fx", .55)
def tho_(t, g, p=1.0): n = int(.5 * SR); dat(t, loc(rng.standard_normal(n), 500 * p, 2600 * p) * np.hanning(n) * .08, g, 0, "fx", .3)
def phan(t, d, g): n = int(d * SR); x = np.arange(n) / SR; dat(t, loc(rng.standard_normal(n), 1900, 6000) * (.6 + .4 * np.sin(2 * np.pi * 31 * x)) * np.minimum(1, x / .01) * np.minimum(1, (d - x) / .05) * .14, g, -.3, "fx", .35)   # phấn rít trên gỗ
# 1-4. năm hồi còi, năm cột sáng
nen("damdong1", 0, 7.5, -20, 1.05, 3200, vao=.1, ra=.4); nen("damdong2", 2.0, 6.4, -18, 1.1, vao=.3, ra=.8); P(0.0, "gioroi1", -11, 0, .9, va=False, dai=1.4, vao=.05, ra=.8)
for i, t in enumerate((1.55, 1.98, 2.41, 2.84, 3.27)): coi(t, .36 if i < 4 else .62, -7, 600 * 2 ** (i * 2 / 12)); tram(t, -7, 54, .7); trong(t, -7); ding(t, 523 * 2 ** ((0, 4, 7, 9, 12)[i] / 12), -8, 1.6, .3 * (i - 2)); P(t + .06, "hu" + str(1 + i % 3), -15, .4 * (i - 2) / 2, 1.1, .6, va=False, dai=.8, ra=.4)
[vo(4.2 + .23 * i, -17, 8, .2) for i in range(10)]; [P(4.12 + .1 * i, "thet" + str(1 + i % 2), -19, .3 * (i - 2), 1.5, dai=.2) for i in range(5)]; day(6.3, 7.6, (-24, -17, -11), -11, .8, .2)
# 5-9. Rook
nen("gioroi2", 7.5, 12.4, -24, .8, vao=.1, ra=.2); [chim(t, f, -12, p) for t, f, p in ((7.8, 3500, .5), (9.0, 3900, -.5))]; P(7.55, "gioroi1", -11, .3, 1.3, va=False, dai=.5, vao=.1, ra=.3)
bupboc(8.15, -1); chay(8.15, 9.6, -13); P(9.58, "gioroi1", -12, 0, 1.4, va=False, dai=.4, vao=.05, ra=.3); bupboc(10.18, -2); chay(10.15, 12.4, -10); lach(10.2, 12.3, 40, -10); P(10.1, "ao1", -13, 0, 1.3, dai=.25)
bupboc(11.3, -3); [P(11.42 + .242 * i, "co1", -11, .15 * (-1) ** i, 1.1, dai=.14) for i in range(4)]; P(11.5, "cuoi1", -18, .6, 1.0, .5, va=False, dai=.8, ra=.3)
chay(13.25, 15.2, -17); lach(13.3, 15.4, 46, -13); tho_(15.25, -6); tho_(15.9, -8, .9)
# 10-13. Bram: sức nặng
nen("damdong1", 16.4, 18.4, -26, 1, 2400, vao=.1); P(16.42, "gioroi1", -10, 0, .8, va=False, dai=.5, vao=.1, ra=.3); lon(17.7, [("da1", -6, .7), ("dam2", -7, .6)], -2, 38, 1.5); nen("hangtinh1", 17.7, 23.4, -9, .4, 300, vao=.2, ra=.4)
for i, t in enumerate((18.45, 19.25, 19.95)): lon(t, [("da" + str(1 + i), -6, .7), ("sannut" + str(1 + i % 2), -6, .8)], -2, 40 - 3 * i, 1.2); tho_(t + .12, -7, .8)
lon(20.75, [("sannut1", -3, .7), ("dam1", -8, .8)], -3, 34, 1.4); ding(20.77, 3100, -13, .5); lach(20.75, 21.0, 12, -4); tho_(21.2, -9, .8); chan(21.75, 23.3, .5, BU, -12, 0); [P(21.9 + .22 * i, "cuoi" + str(1 + i % 3), -20, 1.2 * (rng.random() - .5), 1.0, .5, va=False, dai=.8, ra=.3) for i in range(5)]
# 14-17. Isolde: đêm, băng, cái lạnh
nen("gioroi2", 23.4, 31.9, -20, .5, 900, vao=.5, ra=.4); nen("hangtinh1", 23.4, 31.9, -15, .7, 600, vao=.5, ra=.4); ding(24.4, 2093, -11, 1.8, .3); ding(24.55, 2637, -14, 1.6, .3); bangn(25.1, -11, 13); P(25.7, "kinh1", -14, 0, .7, dai=.5); bangn(25.75, -13, 8)
[tich(26.3 + .066 * i, -24 - 3 * np.sin(i * .5), 1.9) for i in range(80)]                                                   # răng va lập cập
[ding(27.15 + .52 * i, 392, -12, 1.8, .5) for i in range(4)]; [tho_(t, -12) for t in (27.4, 28.5, 29.4, 30.3)]; P(30.5, "muc1", -12, .4, .6, va=False, dai=1.3, vao=.2, ra=.5); ding(30.65, 1175, -13, 1.2, .4); ding(30.85, 1760, -16, 1.1, .4)
# 18-21. Wren: tơ và tiếng vỗ tay
nen("damdong1", 31.9, 38.6, -19, 1.05, 3200, vao=.1, ra=.4); [(P(32.95 + .035 * i, "soi1", -15, .2 * (i - 5) / 2, 1.2 + .05 * i, .3, dai=.25) if True else 0) for i in range(8)]
b = 34.3
while b < 38.2: P(b, "soi1", -11, .3 * (-1) ** int(b * 9), 1.0, .3, dai=.25); P(b, "ao2", -12, 0, 1.2, dai=.2); P(b + .2, "cay1", -11, -.1, 1.0, .3, dai=.12); trong(b, -13); b += .46
b = 36.0 + .23
while b < 38.3: vo(b, -7, 22); b += .46
b = 38.3
for i, d in enumerate((.25, .55, .72, .86)): vo(b + d - .2 if i == 0 else b, -6 - 1.5 * i, 20, .07); b += d
nen("damdong2", 35.9, 38.5, -18, 1.1, vao=.4, ra=.5); [P(35.0 + .28 * i, "cuoi" + str(1 + i % 3), -20, 1.4 * (rng.random() - .5), 1.05, .5, va=False, dai=.8, ra=.3) for i in range(11)]; tho_(39.3, -7)
# 22-25. Cassian: cửa mở
n = int(.9 * SR); x = np.arange(n) / SR; dat(40.72, np.tanh(2 * np.sin(2 * np.pi * np.cumsum(210 + 70 * x + 24 * np.sin(2 * np.pi * 13 * x)) / SR)) * np.sin(np.pi * x / .9) ** .5 * .06, -5, -.3, "fx", .5); P(40.72, "namtay1", -13, -.2, 1.3, dai=.15); day(40.8, 44.6, (0, 4, 7, 12), -11, .8, .3); [ding(41.2 + .13 * i, 1047 * 2 ** ((0, 4, 7, 11, 12)[i % 5] / 12), -18, 1.2, .1 * i - .3) for i in range(8)]; chan(41.0, 42.2, .5, BU, -14, -.2); P(44.25, "ao1", -14, 0, 1.0, dai=.3)
[P(45.2 + .42 * i, "ao2", -13, .2, .8, .3, dai=.3) for i in range(3)]; [giot(t) if "giot" in globals() else ding(t, 1900, -19, .3, .4) for t in (45.7, 46.6, 47.6)]; nen("damdong2", 46.3, 50.0, -17, 1.15, 4200, vao=.9, ra=.35); [P(46.6 + .17 * i, "cuoi" + str(1 + i % 3), -20 + .2 * i, .9 * (rng.random() - .5), 1 + .3 * rng.random(), .6, va=False, dai=.9, ra=.3) for i in range(17)]; LANG.append((49.85, 50.1))
# 26-28. gác mái, phấn
nen("gioroi2", 50.1, 62, -20, .6, 1200, vao=.3, ra=.6); de(50.5, 55.0, -18); [phan(50.45 + (2.75) * (i / 26) ** .55, .07, -12 - .1 * i) for i in range(27)]; tho_(53.3, -8)
[tho_(54.5 + 1.3 * i, -14, .6) for i in range(3)]; phan(55.95, .7, -1); tich(56.66, -11, 1.4); P(57.9, "muc1", -11, .1, .55, va=False, dai=1.8, vao=.3, ra=.6); day(57.6, 61.9, (-24, -17, -11), -9, 1.0, .5); tich(59.3, -12, .8); ding(59.5, 1175, -9, 1.6); ding(59.62, 1760, -12, 1.5); tram(59.5, -8, 40, 1.2)
# nhạc: vui giả tạo rồi chìm dần, mỗi người một màu
M2 = [0, 3, 7, 12, 10, 7, 3, 7, -4, 0, 3, 8, 7, 3, 0, 3]; day(7.6, 12.3, (-12, -5, 0), -15, .4, .1); day(12.5, 16.5, (-15, -8, -3, 0), -12, .6, .5); day(16.5, 23.4, (-24, -17, -12), -11, .5, .4); day(23.5, 31.9, (-8, -3, 4, 11), -16, 1.2, .5); day(38.4, 40.6, (-15, -8, -3), -12, .4, .2); day(45.2, 50.0, (-17, -10, -5), -11, .6, .2); day(50.3, 57.6, (-15, -8, -3, 0), -13, .8, .6)
for i in range(13): note(7.7 + .35 * i, M2[i % 16] - 3, -15, .3 * (-1) ** i)
for i in range(8): note(12.6 + .5 * i, (12, 7, 3, 0, 8, 3, 0, -5)[i] - 3, -12, .2 * (-1) ** i)
for i in range(14): ding(23.8 + .56 * i, 880 * 2 ** ((0, 3, 7, 10, 7, 3, 2)[i % 7] / 12), -20, 1.8, .5 * (-1) ** i)
for i in range(18): t = 34.3 + .23 * i; t < 38.3 and note(t, (0, 12, 4, 12, 7, 12, 4, 12)[i % 8] + 2, -12, .3 * (-1) ** i)
for i in range(15): note(50.4 + .47 * i, M2[i % 16] - 3, -14, .3 * (-1) ** i)
VO = [(A2 + "2f6dc99be6.wav", .4, 0, None), (A2 + "72813d54e6.wav", 7.6, 0, None), (A2 + "d0bde0887f.wav", 16.5, 0, None), (A2 + "0ca0231665.wav", 23.6, 0, None), (A2 + "0680d4009e.wav", 32.1, 0, None), (A2 + "5ec516056d.wav", 40.7, 0, None), (A1 + "026.wav", 50.3, 0, None), (A1 + "027.wav", 54.3, 0, None)]
for f, t, a, b in VO: d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f])); print(os.path.basename(f), t, "->", round(t + d, 2))
r = tron("out/sfx_c2.wav", VO, [(0, 7.5, ir(2.1, ((.12, .3), (.26, .2)), 4600), .6), (7.5, 16.4, ir(1.1, ((.12, .15),), 5000), .35), (16.4, 40.5, ir(2.1, ((.12, .3), (.26, .2)), 4600), .6), (40.5, 63, ir(.7, (), 4000), .4)], [], (1.55, 17.7, 18.45, 19.25, 19.95, 20.75))
print([r(t, 1) for t in range(0, 61, 5)])
