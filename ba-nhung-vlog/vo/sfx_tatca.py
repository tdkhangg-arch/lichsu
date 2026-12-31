# Tiếng cho đoạn "Tất cả cùng lúc" (Shadow-TatCa, 74 s) -> out/sfx_tatca.wav. Mốc khớp TranTat.tsx.
import os, re; os.environ["DAI"] = "77.6"
dau = open("sfx_cas1.py").read().split("# --- 1.")[0].replace('os.environ["DAI"] = "76.0"', "").replace('open("src/TranCas1.tsx")', 'open("src/TranTat.tsx")'); exec(dau)
def trai(t0, t1, st, g, vao=1.5, ra=1.5):
    n = int((t1 - t0) * SR); x = np.arange(n) / SR
    for i, s in enumerate(st): f = 220 * 2 ** (s / 12); y = sum(np.sin(2 * np.pi * f * h * x * (1 + d) + 2 * np.sin(2 * np.pi * 4.6 * x + i) * .02 * h) / h ** 1.5 for h in (1, 2, 3, 4) for d in (-.0016, .0016)); y *= np.minimum(1, x / vao) * np.minimum(1, (t1 - t0 - x) / ra); dat(t0, loc(y, 90, 3200) * .02, g, (-1) ** i * .35, "nhac", .6)
def run(t0, t1, g):                                           # tiếng lập cập của những cái bóng run
    t = t0
    while t < t1: P(t, "da" + str(rng.integers(1, 4)), g + 3 * rng.random(), -.5 + .5 * rng.random(), 2.2 + .6 * rng.random(), .3, dai=.06); t += .06 + .05 * rng.random()
nen("damdong1", 0, 20, -21, .6, 1800, ra=1.0); nen("gioroi2", 0, 74, -27, .6, 900)
day(.3, 6.8, (-19, -12), -15, 2, .5); P(2.0, "ao2", -14, 0, .7, dai=.4); [P(t, "da" + str(1 + i), -11, -.4 + .3 * i, .8, dai=.5) for i, t in enumerate((5.2, 5.6, 6.0))]; P(6.2, "ao1", -13, .3, .8, dai=.4)
for i, (t, f) in enumerate(((7.0, 1.0), (7.8, .8), (8.6, 1.4), (9.4, 1.2))): lon(t, [("dapdat" + str(1 + i), -1, .8), (("no3", "sannut1", "kinh2", "keo2")[i], -4, (1.1, .6, 1.3, .8)[i])], -1, 50, 1.0, -.3 + .2 * i); [chuong(t + .02, 220 * f * 2 ** (k / 12), -9, .9, -.3 + .2 * i) for k in (0, 3, 7)]; trong(t, -3, 1); trong(t + .4, -8, 2)
ken(7.02, -19, -5)
# từng lớp của quả cầu
nang(11.5, 47, -19, 82); nen("luanen1", 12.2, 57.8, -17, .9, bus="fx", vao=1.2, ra=.3); lon(13.4, [("no2", 0, .8)], 1, 44, 1.6); P(13.2, "gioroi1", -4, 0, .8, va=False, dai=1.6, vao=.1, ra=.8)
lon(14.5, [("dapdat1", 0, .6), ("sapnha2", -4, .7)], 4, 34, 2.0); [P(14.3 + .09 * i, "da" + str(1 + i % 3), -5, .5 * (-1) ** i, .6, dai=.5) for i in range(8)]
P(15.7, "kinh1", -3, -.2, 1.2); [thep(15.6 + .06 * i, -11, .5 * (-1) ** i, 1.2 + .06 * i) for i in range(10)]
[P(16.6 + .16 * i, "keo" + str(1 + i % 4), -7, .4 * (-1) ** i, 1.1 + .1 * i, .4, va=False, dai=.35) for i in range(9)]; P(18.1, "keo1", -3, 0, .5, va=False, dai=.5)
day(10.3, 20.6, (-19, -18, -12, -11), -11, 3.5, .6); nen("runso1", 13, 57.8, -21, .5, bus="fx", vao=2, ra=.2); tram(20.75, -2, 36, 2.2); P(21.0, "hu2", -8, -.2, 1.0, .8, va=False); P(21.3, "hu4", -9, .3, 1.1, .8, va=False); [trong(10.4 + .84 * i, -11 + .5 * i, 1) for i in range(12)]
# tháo kính: mọi thứ lùi ra xa, nghe rõ từng tiếng nhỏ
P(23.45, "ao1", -10, 0, 1.1, dai=.35); P(24.85, "cay2", -9, .05, 2.6, .3, dai=.08); P(25.25, "cay2", -10, -.05, 2.9, .3, dai=.08); [chuong(t, f, -18, 1.0) for t, f in ((23.6, 880), (24.9, 1175), (25.3, 1318))]; P(26.4, "ao2", -11, .1, 1.0, dai=.4); run(26.0, 30.0, -21); chuong(28.95, 1568, -14, 1.4)
# những cái bóng còn run
P(30.6, "bongluot1", -8, 0, .7); P(31.3, "muc2", -8, -.2, .9); run(32.6, 37.2, -15); trai(30.4, 37.2, (-24, -17, -12), -8, 2, 1)
P(34.5, "ao1", -14, -.1, .8, dai=.4); lon(37.45, [("namtay1", -6, .8)], -8, 60, .6, -.2); [chuong(37.47 + .06 * i, 523 * 2 ** ((0, 4, 7, 12)[i] / 12), -8, 1.8, -.2) for i in range(4)]
for i in range(26): t = 38.2 + 4.0 * (i / 26) ** .8; P(t, "bongluot" + str(1 + i % 3), -14 + .15 * i, .7 * (-1) ** i * rng.random(), 1.2 + .4 * rng.random(), .5, va=False, dai=.4)
nen("bongluot2", 42.4, 47.2, -8, .5, bus="fx", vao=2.4, ra=.8); nen("damdong2", 42.4, 47.6, -20, .5, 900, vao=2, ra=.8); trai(37.4, 50.8, (-24, -17, -12, -5, 0), -5, 5, .8); [trong(39.6 + 1.0 * i, -10 + .7 * i, 1) for i in range(9)]
[chuong(39.7 + .28 * i, 392 * 2 ** ((0, 2, 4, 7, 9)[i % 5] / 12 + i // 5 / 2), -17, .6, .4 * (-1) ** i) for i in range(24)]
lon(49.5, [("dapdat4", 2, .55), ("no3", -1, .6)], 5, 34, 2.4); ken(49.52, -17, -3)
# nhảy, đấm
P(51.0, "gioroi1", -8, 0, .5, va=False, dai=1.35, vao=1.1, ra=.03); day(50.8, 52.35, (-14, -9, -5), -9, 1.0, .04); LANG.append((52.32, 52.395)); lon(52.42, [("dapdat1", 2, .75), ("batnhay1", 1, .7)], 3, 42, 1.6); P(52.5, "bongluot3", 0, 0, .6); nen("gioroi1", 52.45, 54.6, -5, .9, bus="fx", vao=.03, ra=.4); P(52.9, "gamgu1", -3, .1, .4, .8, va=False, dai=2.0, ra=.9)
nen("runso1", 53.6, 55.5, -6, .8, bus="fx", vao=1.2, ra=.04); day(53.4, 55.48, (-19, -12, -7, 0), -8, 1.4, .04); [trong(53.6 + .24 * i, -10 + i, 1) for i in range(8)]; LANG.append((55.48, 55.595))
lon(55.6, [("dam1", 4, .55), ("no1", 3, .6), ("thet1", -3, .5)], 7, 32, 3.0); ken(55.62, -9, -2); [P(56.0 + .17 * i, ("kinh1", "sannut1", "kinh2", "sannut2")[i % 4], -6 + .5 * i, .4 * (-1) ** i, .8 + .06 * i, dai=.5) for i in range(11)]
LANG.append((57.9, 57.985)); lon(58.0, [("no2", 3, .8), ("kinh1", 2, .7), ("sapnha1", -1, 1.0)], 5, 38, 2.2); P(58.2, "gioroi1", -3, 0, 1.2, va=False, dai=1.6, vao=.1, ra=.3)
for i, t in enumerate((59.7, 60.15, 60.6, 61.05)): p = (-.6, -.25, .25, .6)[i]; lon(t, [(("no3", "dapdat1", "kinh1", "keo3")[i], 1, (1.1, .7, 1.0, .7)[i]), ("dam" + str(1 + i), 0, .75)], 1, 48, 1.1, p); P(t + .5, "dapdat3", -4, p, .9, dai=.8)
nen("damdong2", 61.4, 64.6, -12, .9, 4000, vao=.3, ra=1.0); P(61.5, "hu1", -7, -.3, 1.0, .8, va=False); nen("damdong1", 63.5, 74, -23, .7, 2400, vao=1, ra=1.0); P(62.6, "soi1", -10, .2); P(63.4, "soi2", -13, -.3)
P(66.5, "da2", -13, -.2, .9, dai=.4); P(67.3, "ao1", -12, -.2, 1.0, dai=.4); chuong(67.75, 1046, -14, .9, -.2); P(68.0, "gioroi1", -20, -.2, 1.6, va=False, dai=.6)
P(23.0, "batnhay1", -3, 0, .9); P(23.05, "gioroi1", -8, 0, 1.3, va=False, dai=.75, vao=.05, ra=.3); day(69.8, 77.6, (-19, -12, -7), -11, 2.4, .4); nang(71.0, 77.5, -9, 131); LANG.append((72.3, 72.38)); P(72.4, "vung1", 3, 0, .5); lon(72.5, [("no3", 0, .7), ("bung2", 0, .6)], 2, 40, 1.6); nen("gioroi1", 72.6, 75.3, 1, .7, bus="fx", vao=.25, ra=.5); nen("bongluot1", 72.6, 75.0, -4, .4, bus="fx", vao=.2, ra=.5); nen("runso1", 72.7, 74.4, -8, .8, bus="fx", vao=.2, ra=.4); [P(72.8 + .12 * i, "ao" + str(1 + i % 3), -2, .5 * (-1) ** i, .9) for i in range(4)]; [(P(73.7 + .12 * i, "vung" + str(1 + i), 0, .6 * (-1) ** i, .7, .3), chuong(75.0 + .12 * i, 1568 * 2 ** (i * 3 / 12), -10, 1.4, .6 * (-1) ** i)) for i in range(4)]; chuong(75.9, 392, -10, 3.0); ken(71.3, -19, -7); [trong(t, -8 + i, 1) for i, t in enumerate((71.4, 72.2, 73.0, 73.5))]
VO = [(A1 + "124.wav", .5, 0, None), (A1 + "125.wav", 4.25, 0, None), (A2 + "d7455504fa.wav", 10.4, 0, None), (A2 + "957dc2efca.wav", 23.0, 0, None), (A2 + "7666f6d7f1.wav", 28.25, 0, None), (A2 + "55a934a33a.wav", 30.55, 0, None), (A1 + "131.wav", 37.0, 0, None), (A1 + "132.wav", 51.3, 0, None), (A2 + "ac42460ad9.wav", 58.35, 0, None), (A1 + "134.wav", 64.6, 0, None)]
for f, t, a, z in VO: d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f])); print(os.path.basename(f), round(t, 2), "->", round(t + (min(z, d) if z else d) - a, 2))
r = tron("out/sfx_tatca.wav", VO, [(0, 82, ir(1.7, ((.16, .28), (.3, .16)), 4300), .5)], [(23.0, 30.0, .6), (30.6, 37.0, .35), (58.6, 59.4, .5), (51.2, 52.1, .75)], (49.5, 55.6, 58.0, 59.7, 60.15, 60.6, 61.05, 72.5))
print({n: (r(t - .06, .05), r(t)) for n, t in (("S", 7.0), ("nhảy", 52.42), ("đấm", 55.6), ("vỡ", 58.0), ("Rook", 59.7))})
