# Tiếng cho trận cuối phần 3 (Shadow-Cas3, 107.9 s) -> out/sfx_cas3.wav. Mốc khớp TranCas3.tsx.
import os, re; os.environ["DAI"] = "112.3"
dau = open("sfx_cas1.py").read().split("# --- 1.")[0].replace('os.environ["DAI"] = "76.9"', "").replace('open("src/TranCas1.tsx")', 'open("src/TranCas3.tsx")'); exec(dau)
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
# mở mắt, ZERO nhập vào bóng
gio_toi(44.4, 50.7, -12); nen("runso2", 45.0, 46.6, -9, .4, bus="fx", vao=1.3, ra=.05); LANG.append((46.45, 46.56)); lon(46.6, [("dungnham1", -1, .5), ("no1", -3, .45)], 5, 30, 3.0); ting(46.9, -3, 523); ken(46.6, -24, 0); P(47.4, "gamgu2", -2, 0, .35, .8, va=False, dai=1.6, ra=.8)
P(48.35, "gioroi1", -3, 0, .8, va=False, dai=1.15, vao=.5, ra=.05); nen("bongluot1", 48.4, 50.6, -8, .5, bus="fx", vao=.6, ra=.4); lon(49.5, [("bung2", 1, .6), ("dungnham1", -3, .7)], 3, 36, 2.2); trai(49.5, 53.0, (-24, -17, -12, -5, 0), -5, .2, 1.4)
# mặt trời phình to, ném
nen("runso1", 50.7, 53.8, -11, .8, bus="fx", vao=2.2, ra=.04); nang(50.7, 53.9, -9, 65); [chuong(50.9 + .16 * i, 262 * 2 ** (2 * (i % 13) / 12 + i // 13), -10, 1.2, .3) for i in range(17)]; day(50.8, 53.6, (-24, -17, -12), -12, .8, .08); LANG.append((53.8, 53.88))
lon(53.9, [("no2", 3, .7), ("vung1", 1, .4), ("no1", 0, .5)], 4, 34, 2.4, .3); P(53.95, "gioroi1", 1, .5, .6, va=False, dai=2.6, vao=.05, ra=1.4, pan2=-.1); nang(53.9, 62.85, -8, 49); nen("dungnham1", 54.6, 62.8, -13, .55, bus="fx", vao=1.6, ra=.05)
# lấy đà: nhịp tim, trống dồn, rồi nín
[tram(57.0 + .78 * i + d, -8 + .7 * i, 52, .4) for i in range(6) for d in (0, .22)]; nen("bongluot1", 57.0, 60.6, -11, .35, bus="fx", vao=2.6, ra=.2); trai(56.9, 61.2, (-24, -17, -12, -9), -6, 2.6, .5); [trong(59.4 + .34 * i, -11 + 1.7 * i, 1) for i in range(6)]; nen("runso1", 60.8, 62.68, -5, 1.0, bus="fx", vao=1.6, ra=.02); LANG.append((62.68, 62.78)); P(62.72, "vung1", 2, -.2, .5)
# nắm đấm chặn mặt trời, giằng co, nứt, vỡ
lon(62.9, [("no1", 4, .6), ("dam1", 3, .45), ("bung2", 2, .5), ("no3", 1, .8)], 7, 28, 3.6); ken(62.9, -24, 1); nang(62.95, 66.1, -4, 82); nen("dungnham1", 63.0, 66.1, -5, .8, bus="fx", vao=.1, ra=.04); nen("runso1", 63.0, 66.1, -5, .7, bus="fx", vao=.1, ra=.04); dap(63.2, 66.0, 176, -2, -8, True); day(63.0, 66.0, (-12, -9, -5, 0), -8, .1, .08)
[P(65.35 + .11 * i, "kinh" + str(1 + i % 2), -9 + 1.3 * i, .3, 1.3 - .06 * i, dai=.4) for i in range(7)]; [chuong(65.4 + .1 * i, 1046 * 2 ** (i / 12), -9, .8, .3) for i in range(7)]
lon(66.15, [("no2", 4, .6), ("no1", 3, .7), ("kinh1", 2, .7), ("tuong1", 0, .8)], 6, 32, 3.0, .2); P(66.2, "lua1", -4, .2, .7, va=False, dai=1.0, ra=.6) if False else None; hat_len(66.3, 67.3, 16, -11, False); P(66.75, "gioroi1", 0, -.4, .5, va=False, dai=.78, vao=.6, ra=.02, pan2=.2)
LANG.append((67.58, 68.55)); tram(67.6, -12, 27, 2.0)     # cú đấm trúng hắn: không một tiếng động
# bay lên, xuyên mây, tới mặt trời
P(69.1, "gioroi1", -11, .2, .8, va=False, dai=2.6, vao=.4, ra=1.2); [P(t, "vung1", -9, 0, .7) for t in (70.15, 70.75, 71.35)]; trai(69.8, 83.0, (-24, -12, -5, 0, 4), -5, 2.5, 1.4); nen("gioroi2", 72, 77.2, -23, .7, 1600, vao=1.2, ra=1.0); [chuong(72.0 + .9 * i, (523, 659, 784, 988, 1175, 784)[i], -14, 2.6, (-1) ** i * .4) for i in range(6)]
nen("dungnham1", 77.2, 83.0, -15, .5, bus="fx", vao=.6, ra=.8); nang(77.2, 82.6, -11, 98); hat_len(79.2, 81.9, 24, -14); lon(81.9, [("bung2", -5, .6)], -5, 44, 2.0); ting(81.95, -6, 1046)
# ánh sáng về nhà
trai(83.0, 88.2, (-24, -12, -5, 0, 4, 7), -5, .8, 1.2); hat_len(83.1, 87.9, 44, -13, False)
# Cassian rơi, không còn phát sáng
P(81.95, "gioroi1", -3, 0, 1.2, va=False, dai=1.0, vao=.05, ra=.2); nen("gioroi2", 88.1, 92.4, -12, 1.0, 1800, vao=.3, ra=.3); trai(88.2, 92.6, (-24, -17, -14, -9), -9, 1.0, .8); [chuong(88.6 + .5 * i, (784, 659, 587, 494, 392, 330)[i], -16, 2.0, .2 * (-1) ** i) for i in range(6)]; P(92.2, "bung2", -14, .4, .6, dai=.5)
# ZERO lao xuống, đáp đất (dời DS giây)
DS = 4.4; _s = {n: globals()[n] for n in ("P", "nen", "lon", "trai", "trong", "chuong", "ting")}; _L0 = LANG
def P(t, *a, **k): return _s["P"](t + DS, *a, **k)
def nen(f, a, b, *r, **k): return _s["nen"](f, a + DS, b + DS, *r, **k)
def trai(a, b, *r): return _s["trai"](a + DS, b + DS, *r)
def lon(t, L, *r):
    global P; Q, P = P, _s["P"]; _s["lon"](t + DS, L, *r); P = Q
class _D0(list):
    def append(self, q): _L0.append((q[0] + DS, q[1] + DS))
LANG = _D0()
nen("gioroi2", 88.0, 90.0, -9, 1.2, bus="fx", vao=.3, ra=.3); P(89.9, "gioroi1", -2, .1, 1.2, va=False, dai=1.2, vao=.5, ra=.02); LANG.append((91.0, 91.05)); lon(91.1, [("dapdat4", 3, .7), ("dapdat3", 1, .8), ("no3", -2, .7)], 5, 40, 2.2); P(91.6, "da2", -11, .2, .8, dai=.5); P(91.9, "soi2", -13, -.2); nen("damdong2", 91.4, 95, -29, .6, 900, vao=1.0, ra=.6); trai(92.6, 95.2, (-24, -17, -12, -5), -9, 1.2, .8)
def ho(t, g, n, p0=0):                                        # tiếng hô hai âm "di-râu" ghép từ nhiều giọng tổng hợp
    m = int(.62 * SR); x = np.arange(m) / SR; Y = np.zeros((m + 6000, 2))
    for i in range(n):
        f = rng.choice([118, 132, 150, 176, 208, 235, 262]) * (1 + .05 * rng.standard_normal()); fr = f * (1 + .1 * np.exp(-((x - .28) / .12) ** 2) - .12 * np.clip(x - .4, 0, 1)); ph = 2 * np.pi * np.cumsum(fr) / SR; s = sum(np.sin(h * ph) / h for h in range(1, 15)); w = np.clip((x - .2) / .1, 0, 1)
        y = (loc(s, 280, 420) + .5 * loc(s, 2000, 2700)) * (1 - w) + (loc(s, 380, 620) + .6 * loc(s, 760, 1050)) * w * 1.4; z = loc(rng.standard_normal(m), 4200, 8000) * np.exp(-((x - .03) / .03) ** 2) * .3; y = (y * np.minimum(1, x / .05) * np.minimum(1, (.62 - x) / .16) * (1 - .55 * np.exp(-((x - .2) / .03) ** 2)) + z); k = int(rng.random() * min(4000, 300 * n)); q = rng.random(); Y[k:k + m, 0] += y * (1 - q) ** .5; Y[k:k + m, 1] += y * q ** .5
    Y /= np.abs(Y).max() + 1e-9; dat(t, (Y[:, 0] + Y[:, 1]) * .16, g, p0, "fx", .7)
_d = dat; _P, _nen, _tr, _ch, _lon, _ting, _trai, _ho = P, nen, trong, chuong, lon, ting, trai, ho; D2 = 5.9
P = lambda t, *a, **k: _P(t + D2, *a, **k)
nen = lambda f, a, b, *r, **k: _nen(f, a + D2, b + D2, *r, **k)
trong = lambda t, *a: _tr(t + D2 + DS, *a)
chuong = lambda t, *a: _ch(t + D2 + DS, *a)
lon = lambda t, *a: _lon(t + D2, *a)
ting = lambda t, *a: _ting(t + D2 + DS, *a)
trai = lambda a, b, *r: _trai(a + D2, b + D2, *r)
ho = lambda t, *a: _ho(t + D2 + DS, *a)
ho(89.35, -3, 1); ho(90.0, -4, 1); [ho(90.8 + .6 * i, -3 + i, 9) for i in range(2)]; nh = [92.05 + .74 * i for i in range(13)]; [ho(t, (0 if t < 95.2 or t > 98 else -5), 26) for t in nh if not 98.3 < t < 99.3]
nen("damdong2", 90.8, 102, -13, .9, 4200, vao=1.4, ra=.5); nen("damdong1", 91.6, 102, -14, 1.0, 4200, vao=.8, ra=.5); P(92.0, "hu1", -6, -.4, 1.0, .8, va=False); P(92.2, "hu3", -7, .4, 1.0, .8, va=False)
[trong(t, -3) for t in nh]; trai(91.4, 101.8, (-12, -5, 0, 4, 7), 0, 1.0, 1.2); [chuong(98.62 + .05 * i, 1046 * 2 ** ((0, 4, 7, 12)[i] / 12), -13, 2.4) for i in range(4)]; lon(98.62, [("no3", -13, .8)], -10, 50, 1.4); ting(100.2, -8, 1046)
VO = [(A2 + "e0133d0d31.wav", .6, 0, None), (A1 + "141.wav", 11.75, 0, None), (A1 + "142.wav", 13.9, 1.1, None), (A1 + "143.wav", 18.85, 0, None), (A2 + "e1589669de.wav", 26.95, 0, None), (A1 + "145.wav", 32.05, 0, None), (A2 + "2a64736146.wav", 36.1, 0, None), (A1 + "147.wav", 44.6, 0, None), (A1 + "148.wav", 52.2, 0, 1.6), (A1 + "149.wav", 56.7, 0, None), (A1 + "150.wav", 67.95, 0, 6.5), (G + "mattroi.mp3", 77.9, 0, None), (A1 + "150.wav", 83.3, 6.75, None), (A2 + "c85660beaa.wav", 88.35, 0, None), (A2 + "3d928cd7ea.wav", 99.15, 0, None), (A1 + "153.wav", 109.0, 0, None)]
for f, t, a, z in VO: d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f])); print(os.path.basename(f), round(t, 2), "->", round(t + (min(z, d) if z else d) - a, 2))
r = tron("out/sfx_cas3.wav", VO, [(0, 26, ir(1.8, ((.16, .28), (.3, .16)), 4300), .5), (26, 92.5, ir(3.0, ((.24, .2), (.5, .14)), 4200), .5), (92.5, 118, ir(1.8, ((.16, .28), (.3, .16)), 4600), .55)], [(61.2, 62.6, .7), (105.9, 108.5, .35), (108.95, 109.8, .55)], (13.05, 46.6, 53.9, 62.9, 66.15, 95.5))
print({n: (r(t - .06, .05), r(t)) for n, t in (("gom", 13.05), ("ting", 25.36), ("mắt", 46.6), ("ném", 53.9), ("chặn", 62.9), ("vỡ", 66.15), ("trúng", 67.62), ("đáp", 95.5), ("hô", 103.83), ("5/5", 109.0))})
