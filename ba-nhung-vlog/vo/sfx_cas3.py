# Tiếng cho trận cuối phần 3 (Shadow-Cas3, 102 s) -> out/sfx_cas3.wav. Mốc khớp TranCas3.tsx.
import os, re; os.environ["DAI"] = "102.0"
dau = open("sfx_cas1.py").read().split("# --- 1.")[0].replace('os.environ["DAI"] = "76.0"', "").replace('open("src/TranCas1.tsx")', 'open("src/TranCas3.tsx")'); exec(dau)
def ting(t, g=0, f=2093): chuong(t, f, g, 3.2); chuong(t + .004, f * 1.5, g - 9, 2.4)
def trai(t0, t1, st, g, vao=1.5, ra=1.5):                     # hợp âm mềm như dàn dây tổng hợp
    n = int((t1 - t0) * SR); x = np.arange(n) / SR
    for i, s in enumerate(st): f = 220 * 2 ** (s / 12); y = sum(np.sin(2 * np.pi * f * h * x * (1 + d) + 2 * np.sin(2 * np.pi * 4.6 * x + i) * .02 * h) / h ** 1.5 for h in (1, 2, 3, 4) for d in (-.0016, .0016)); y *= np.minimum(1, x / vao) * np.minimum(1, (t1 - t0 - x) / ra); dat(t0, loc(y, 90, 3200) * .02, g, (-1) ** i * .35, "nhac", .6)
def gio_toi(t0, t1, g): nen("hangtinh1", t0, t1, g, .5, vao=.6, ra=.8); nen("gioroi2", t0, t1, g - 4, .4, 500, vao=.6, ra=.8)
def hat_len(t0, t1, n, g, len_=True):                         # đốm sáng bay: chuông li ti
    for i in range(n): t = t0 + (t1 - t0) * i / n; k = i if len_ else n - i; chuong(t, 660 * 2 ** ((0, 2, 4, 7, 9)[k % 5] / 12 + (k * 2 // n)), g - 2 * (i % 3), .9, .6 * (-1) ** i * rng.random())
def hut(t, g, p=1.0): P(t - .5, "gioroi1", g, 0, p, va=False, dai=.55, vao=.45, ra=.04)
def tat(t, g=-6): tram(t, g, 58, .7); P(t, "bung2", g - 4, 0, .6, .5, dai=.4)
# --- 7. hút hết ánh sáng
nen("damdong1", 0, 6.6, -25, .6, 1200, ra=1.5); nang(0, 12.9, -7, 98); nang(3, 12.9, -12, 196); day(0, 12.6, (-19, -12, -7), -15, 2, .5)
hat_len(.4, 4.2, 26, -14); tat(4.0); hat_len(4.4, 6.0, 14, -14); tat(5.9); [chuong(6.75 + .1 * i, 1318 * 2 ** (-(i % 5) * 2 / 12), -11, .8, -.4 + .1 * i) for i in range(9)]; tat(7.9)
nang(8.3, 10.6, -13, 392); P(10.6, "ao2", -13, .1, .7, dai=.4)
nen("runso1", 11.3, 13.1, -10, 1.1, bus="fx", vao=1.2, ra=.06); [chuong(11.4 + .1 * i, 330 * 2 ** (2 * i / 12), -9, 1.0, .1) for i in range(16)]; lon(13.05, [("no2", -4, 1.0)], -2, 50, 1.4); nang(13.0, 18.38, -10, 65); gio_toi(12.8, 18.4, -14); ken(13.1, -24, -8)
P(16.9, "gamgu1", -20, .2, .5, dai=.8); tat(18.42, 2)
# tối đen: chỉ còn hơi thở của đám đông, rồi hai vòng xanh
nen("gioroi2", 19.6, 25.0, -26, .45, 420, vao=1.4, ra=.5); [tram(t, -19, 48, .35) for t in (20.0, 20.3, 21.6, 21.9, 23.2, 23.5, 24.4, 24.65)]; LANG.append((24.85, 25.34)); ting(25.36, 3)
# --- mọi thứ là bóng
gio_toi(26.4, 44.4, -15); [chan and P(t, "buoc1", -8, 0, .7, .7, dai=.3) for t in (27.0, 27.6)]; tram(26.95, -10, 44, 1.4); nang(28.95, 31.5, -16, 65); day(27, 35.9, (-24, -17, -12), -15, 2, .5)
for t in (35.95, 37.27, 38.45): tram(t, -1, 40, 1.8); P(t, "bongluot" + str(1 + int(t) % 3), -5, 0, .55, .6, va=False, dai=1.1, ra=.6); ting(t + .05, -12, 1046)
nen("sannut1", 36.0, 37.0, -9, .8, bus="fx", vao=.05, ra=.3); nen("bongluot1", 38.5, 41.0, -12, .4, bus="fx", vao=.8, ra=.8); day(36, 44.3, (-24, -17, -12, -8), -12, 3, .5); [trong(41.9 + .55 * i, -13 + i, 1) for i in range(5)]
# mở mắt
gio_toi(44.4, 63.0, -12); nen("runso2", 45.2, 47.0, -9, .4, bus="fx", vao=1.3, ra=.05); LANG.append((46.85, 46.94)); lon(46.97, [("dungnham1", -1, .5), ("no1", -3, .45)], 5, 30, 3.4); ting(47.5, -3, 523); ken(47.0, -24, 0); P(48.0, "gamgu2", -2, 0, .35, .8, va=False, dai=2.6, ra=1.2); day(47, 50.8, (-24, -23, -18), -9, .5, .1)
# ném mặt trời
nen("runso1", 50.0, 50.98, -8, 1.2, bus="fx", vao=.8, ra=.03); LANG.append((50.94, 50.995)); lon(51.0, [("no2", 2, .9), ("vung1", 0, .5)], 3, 42, 1.8); P(51.05, "gioroi1", 1, 0, .9, va=False, dai=1.5, vao=.03, ra=.8, pan2=.1); nang(51.0, 53.0, -2, 82)
# bàn tay khép: nhỏ dần, dịu
nang(52.5, 57.4, -9, 131); P(53.6, "keo1", -12, 0, .35, va=False, dai=1.6, vao=.3, ra=.6); [chuong(53.7 + .42 * i, 784 * 2 ** (-(i * 2) / 12), -12, 1.6, (-1) ** i * .3) for i in range(9)]; tram(57.4, -8, 40, 1.6); P(57.4, "bung2", -9, 0, .5, .7, dai=.6)
# hoảng loạn
for i in range(12):
    t = 58.35 + .42 * i; p = .6 * (-1) ** i
    if i % 3 == 0: nang(t, t + .5, 0, 98 * (1 + .1 * (i % 4)), p); lon(t, [("no2", -5, 1.2)], -6, 56, .7, p)
    elif i % 3 == 1: [thep(t + .03 * k, -8, p, .9 + .07 * k) for k in range(5)]; P(t, "ao1", -4, p, .8)
    else: P(t, "vung4", -1, p, 1.2); P(t + .06, "ao3", -3, p, .9)
    hut(t + .62, -5, .6 + .05 * (i % 4)); tram(t + .62, -9, 46, .5)
dap(58.3, 63.0, 176, -4, -8, True); day(58.2, 63.1, (-13, -12, -7), -9, .3, .1)
# --- 8. bảy năm
gio_toi(63.3, 69.4, -17); LANG.append((63.1, 63.3)); [tram(63.6 + .8 * i + d, -9 + .6 * i, 52, .4) for i in range(7) for d in (0, .24)]; nen("bongluot1", 63.8, 67.5, -10, .35, bus="fx", vao=2.8, ra=.2); trai(63.4, 68.2, (-24, -17, -12, -9), -5, 3.0, .6); [trong(65.6 + .46 * i, -12 + 1.6 * i, 1) for i in range(5)]
LANG.append((68.6, 70.02))                                     # nín lặng rồi đấm: không một tiếng động
tram(70.02, -14, 27, 2.0)
# mây dạt, biển lặng, ánh sáng về nhà
trai(72.0, 81.2, (-24, -12, -5, 0, 4), -4, 2.5, 1.0); nen("gioroi2", 72.3, 81, -24, .7, 1600, vao=1.2, ra=1.0); [chuong(72.6 + .9 * i, (523, 659, 784, 988, 1175, 784)[i], -13, 2.6, (-1) ** i * .4) for i in range(6)]; hat_len(77.9, 81.0, 26, -13, False)
P(81.3, "gioroi1", -7, .2, 1.3, va=False, dai=.75, vao=.3, ra=.03); lon(82.1, [("dapdat3", 0, .8), ("dam3", -3, .7)], -3, 54, .9); P(82.7, "soi2", -13, .1); nen("damdong2", 81.2, 88.7, -31, .6, 900, vao=1.0, ra=.6)
[P(84.5 + .62 * i, "buoc" + str(1 + i % 2), -13, -.2 + .05 * i, .8, dai=.25) for i in range(4)]; trai(82.6, 88.7, (-24, -17, -12), -9, 1.5, 1.0)
# "ZERO": một giọng, mười, một trăm nghìn (đám đông hô theo nhịp)
def ho(t, g, n, p0=0):                                        # tiếng hô hai âm "di-râu" ghép từ nhiều giọng tổng hợp
    m = int(.62 * SR); x = np.arange(m) / SR; Y = np.zeros((m + 6000, 2))
    for i in range(n):
        f = rng.choice([118, 132, 150, 176, 208, 235, 262]) * (1 + .05 * rng.standard_normal()); fr = f * (1 + .1 * np.exp(-((x - .28) / .12) ** 2) - .12 * np.clip(x - .4, 0, 1)); ph = 2 * np.pi * np.cumsum(fr) / SR; s = sum(np.sin(h * ph) / h for h in range(1, 15)); w = np.clip((x - .2) / .1, 0, 1)
        y = (loc(s, 280, 420) + .5 * loc(s, 2000, 2700)) * (1 - w) + (loc(s, 380, 620) + .6 * loc(s, 760, 1050)) * w * 1.4; z = loc(rng.standard_normal(m), 4200, 8000) * np.exp(-((x - .03) / .03) ** 2) * .3; y = (y * np.minimum(1, x / .05) * np.minimum(1, (.62 - x) / .16) * (1 - .55 * np.exp(-((x - .2) / .03) ** 2)) + z); k = int(rng.random() * min(4000, 300 * n)); q = rng.random(); Y[k:k + m, 0] += y * (1 - q) ** .5; Y[k:k + m, 1] += y * q ** .5
    Y /= np.abs(Y).max() + 1e-9; dat(t, (Y[:, 0] + Y[:, 1]) * .16, g, p0, "fx", .7)
ho(89.35, -3, 1); ho(90.0, -4, 1); [ho(90.8 + .6 * i, -3 + i, 9) for i in range(2)]; nh = [92.05 + .74 * i for i in range(13)]; [ho(t, (0 if t < 95.2 or t > 98 else -5), 26) for t in nh if not 98.3 < t < 99.3]
nen("damdong2", 90.8, 102, -13, .9, 4200, vao=1.4, ra=.5); nen("damdong1", 91.6, 102, -14, 1.0, 4200, vao=.8, ra=.5); P(92.0, "hu1", -6, -.4, 1.0, .8, va=False); P(92.2, "hu3", -7, .4, 1.0, .8, va=False)
[trong(t, -3) for t in nh]; trai(91.4, 101.8, (-12, -5, 0, 4, 7), 0, 1.0, 1.2); [chuong(98.62 + .05 * i, 1046 * 2 ** ((0, 4, 7, 12)[i] / 12), -13, 2.4) for i in range(4)]; lon(98.62, [("no3", -13, .8)], -10, 50, 1.4); ting(100.2, -8, 1046)
VO = [(A2 + "e0133d0d31.wav", .6, 0, None), (A1 + "141.wav", 11.75, 0, None), (A1 + "142.wav", 13.9, 1.1, None), (A1 + "143.wav", 18.85, 0, None), (A2 + "e1589669de.wav", 26.95, 0, None), (A1 + "145.wav", 32.05, 0, None), (A2 + "2a64736146.wav", 36.1, 0, None), (A1 + "147.wav", 44.6, 0, None), (A1 + "148.wav", 51.2, 0, None), (A1 + "149.wav", 63.5, 0, None), (A1 + "150.wav", 70.95, 0, None), (A2 + "c85660beaa.wav", 82.6, 0, None), (A2 + "3d928cd7ea.wav", 88.85, 0, None), (A1 + "153.wav", 98.7, 0, None)]
for f, t, a, z in VO: d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f])); print(os.path.basename(f), round(t, 2), "->", round(t + (min(z, d) if z else d) - a, 2))
r = tron("out/sfx_cas3.wav", VO, [(0, 26, ir(1.8, ((.16, .28), (.3, .16)), 4300), .5), (26, 81.2, ir(3.0, ((.24, .2), (.5, .14)), 4200), .5), (81.2, 106, ir(1.8, ((.16, .28), (.3, .16)), 4600), .55)], [(68.4, 70.0, .9), (95.6, 98.2, .35), (98.65, 99.5, .55)], (13.05, 47.0, 51.0))
print({n: (r(t - .06, .05), r(t)) for n, t in (("giáo", 13.05), ("ting", 25.36), ("mắt", 47.0), ("ném", 51.0), ("đấm", 70.02), ("rơi", 82.1), ("hô", 93.53), ("5/5", 98.7))})
