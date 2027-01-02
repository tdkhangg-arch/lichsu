# Tiếng trận Brock, đoạn cao trào 4:04-4:40 (BL-BrockF, 68,3 giây; mốc viết theo giờ trận u rồi đổi sang giờ phim) -> out/sfx_brockF.wav. Mốc khớp MB trong src/BrockF.tsx, bản một cú máy
import os; os.environ["DAI"] = "68.3"
from tiengkit import *; import tiengkit as K; import numpy as np
import re as _re
WT = [tuple(map(float, x)) for x in _re.findall(r"\[([-\d.]+), ([-\d.]+)\]", open("src/BrockF.tsx").read().split("const WT: [number, number][] = [", 1)[1].split("], noiW")[0] + "]")]; TP = lambda u: float(np.interp(u, [b for _, b in WT], [a for a, _ in WT])); _P, _n, _t, _no = P, nen, tram, noTo
def P(t, *a, **k): _P(TP(t), *a, **k)
def nen(n, t0, t1, *a, **k): _n(n, TP(t0), max(TP(t1), TP(t0) + .62), *a, **k)
def tram(t, *a, **k): _t(TP(t), *a, **k)
def noTo(t, *a, **k): _no(TP(t), *a, **k)
def nap(t):                                                   # mẫu thu trong amnhac/mau (tạo lại bằng amnhac/tachchuoi.py)
    y = np.load(f"../amnhac/mau/{t}.npy").astype(float).mean(1); w = 2205; e = np.sqrt((y[:len(y) // w * w].reshape(-1, w) ** 2).mean(1)); e1 = np.sqrt((y[:len(y) // 220 * 220].reshape(-1, 220) ** 2).mean(1)); kho[t] = (y / e.max() * .25, np.argmax(e1 > .5 * e1.max()) * 220); return t
def M(t, n, g=0, pan=0, p=1.0, **k): nap(n); P(t, n, g, pan, p, **k)
def nhac(t0, tep, tu, dai, g, vao=.1, ra=.3):
    y = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(tu), "-t", str(dai), "-i", f"../amnhac/nhac/{tep}.mp3", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).astype(float).copy(); y *= .11 / np.sqrt((y ** 2).mean()) * db(g + 5); n = len(y); k = int(vao * SR); y[:k] *= np.linspace(0, 1, k)[:, None]; k = int(ra * SR); y[-k:] *= np.linspace(1, 0, k)[:, None]; i = int(t0 * SR); BUS["nhac"][i:i + n] += y
def vut(t, g=0, p=1.0, pan=0): M(t, f"vut_{rng.integers(0, 5)}", g - 3, pan, p); P(t, f"bongluot{rng.integers(1, 4)}", g - 5, pan, p)
def no_lon(t, g=0, nut=True): g -= 7; M(t, "no_1", g, 0, .9); M(t, "hit1_0", g + 2, 0, .9); noTo(t, g - 3, hut=0); M(t, "dam_6", g + 1, 0, .8); tram(t, g + 1, 44, 1.8); nut and P(t + .05, "sannut1", g - 1)
def nap_luc(t0, t1, g=0): a0, a1 = TP(t0), TP(t1); x = np.arange(int((a1 - a0) * SR)) / SR; u = x / (a1 - a0); dat(a0, np.sin(2 * np.pi * np.cumsum(70 + 260 * u ** 2) / SR) * u ** 1.5 * .1 + loc(rng.standard_normal(len(x)), 300, 5200) * u ** 3 * .11, g, 0, "fx", .4); nap("riser1_0"); P(t1, "riser1_0", g - 8, va=False, dai=.01)
# nền phòng lab, đám đông
nen("damdong1", 0, 8, -24, 1, 2600); nen("cuoidam1", .0, 2.2, -26); nen("gioroi1", 21.1, 23.3, -12, 1.2, vao=.1, ra=.1); _n("gioroi2", 0, 68, -29, .6, 900)
# 1-3 bước chân, đấm hai nắm thép, lao tới
for b in (.45, 1.0, 1.55): P(b, "dapdat2", -5, .2, .8); tram(b, -7, 58, .6)
M(1.5, "dam_0", -3, 0, 1.3); P(1.5, "kentram2", -12, 0, 1.6)
M(1.78, "phale_0", -12); nap_luc(1.75, 2.5, -6)
for i, b in enumerate((2.8, 2.98, 3.14, 3.28)): P(b, "buoc1", -4 + i, 0, .8); tram(b, -9, 62, .4)
nap_luc(2.7, 3.4, 2); vut(3.36, 3, .8)
# 4 né quay chậm: tiếng bị nén trầm
P(3.75, "gioroi2", -4, 0, .45, hi=900, va=False, dai=1.1); vut(4.15, 1, .45, -.3); tram(4.1, -3, 40, 1.4); M(4.2, "tiasang_0", -12, 0, .5)
for b in (3.95, 4.5): tram(b, -8, 48, .3); tram(b + .16, -11, 44, .3)
vut(4.95, 0, 1.2)
# 5 bốn đòn
for i, b in enumerate((5.3, 5.72, 6.12, 6.62)): vut(b - .05, 3, 1.1 + .08 * i, (-1) ** i * .3); P(b + .02, f"bung{1 + i % 3}", -7, 0, .9); M(b + .03, f"dam_{1 + i}", -8, 0, 1.25); P(b + .1, "choren1", -14, 0, 1.3)
# 6-7 nện vỡ sàn, lộn người, tiếp đất
nap_luc(7.35, 8.0, 1); vut(7.98, 3, .75); no_lon(8.05, 3); nen("ongo1", 8.3, 9.6, -12); vut(8.5, -3, 1.3, -.4); vut(9.25, -2, 1.5, -.4); P(10.05, "tiepdat2", 2, -.3); tram(10.05, -3); P(10.12, "cay1", -3, -.3, 1.1)
# 8-9 dồn lực rồi nện tấm chắn
nap_luc(10.8, 11.58, 5); M(11.1, "set_1", -7); nen("chay1", 10.8, 11.6, -10, vao=.3, ra=.03); K.LANG.append((TP(11.60), TP(11.74))); vut(11.7, 4, .8); no_lon(11.75, 5); P(11.76, "kinh1", 0, -.3); P(11.78, "kentram1", -2, 0, .7); P(11.95, "cay2", 1, -.5, .8); M(11.9, "set_0", -7, 0, 1.1)
nen("bungchay1", 12.0, 14.2, -14); P(13.9, "ao1", -8); P(14.3, "thoi1", -8, -.3); P(14.62, "keo3", -12, -.4); P(15.45, "dapdat1", -5, -.4, .9); P(15.47, "kinh1", -9, -.4, .8); P(15.46, "kentram2", -10, -.4, 1.2)
# 11 cười chế nhạo
nen("cuoidam2", 15.15, 17.9, -5, vao=.2); nen("cuoikhay1", 15.3, 16.9, -5, .8)
for i, b in enumerate((16.35, 17.0, 17.65, 18.2)): P(b, "dapdat2", -8, -.1 + .1 * i, .85); tram(b, -11, 58, .5)
for i in range(5): P(16.0 + .36 * i, f"buoc{1 + i % 2}", -14, -.5)
# 12-13 nhổ bàn thép, nạp 7,6
P(18.66, "kentram3", -4, .3, .7); P(18.95, "kentram2", -4, .3, .6); P(19.0, "sannut2", -9, .3); P(20.8, "ao3", -6, .2); tram(19.0, -4, 46, 1.2); M(20.25, "phale_0", -6); M(20.25, "chuong_0", -3); nap_luc(20.25, 20.95, 0)
# 14-16 ném, trượt, vỡ
vut(20.98, 6, .6, .4); vut(21.15, 3, .8, .2); tram(21.1, 0, 50, 1); P(21.6, "cay1", -2, -.3, 1.3); vut(21.85, 1, 1.0); vut(22.55, 3, .5, 0); tram(22.5, -4, 42, 1.0); no_lon(23.35, 1, False); P(23.36, "kinh2", 2, -.5); P(23.4, "tuong2", 0, -.5); P(23.6, "choxong1", -5, -.5); P(24.05, "kentram1", -5, -.5, 1.1); P(24.3, "kentram3", -12, -.5, 1.4); P(24.55, "kentram2", -17, -.5, 1.6)
# 17-19 hai lòng bàn tay
nap_luc(24.72, 25.6, 6); M(24.9, "tiasang_1", -8); nen("hangtinh1", 24.3, 25.62, -10, ra=.03); K.LANG.append((TP(25.60), TP(25.74))); M(25.75, "chuong_0", -1, 0, .9); no_lon(25.75, 6, False); M(25.8, "braam_0", -3); M(25.9, "set_0", -5); M(25.85, "phale_0", -4); nen("gioroi2", 25.9, 27.4, -8, 1.0, vao=.05, ra=.8)
for i in range(4): P(26.35 + .17 * i, "cay2", -4 - 2 * i, -.3, .8)
P(27.1, "dapdat3", 2, -.3); P(27.12, "sannut1", -2, -.3); P(27.1, "kentram1", -5, -.3, .8); nen("ongo2", 26.6, 28.6, -14)
# 20-21 lặng, rồi Brock đứng dậy
P(30.3, "ao2", -8); M(30.4, "phale_0", -18, 0, .8); tram(32.9, -6, 50, .8); nap_luc(33.5, 34.28, 1); P(34.3, "gamgu1", 0, -.3, .8); tram(34.3, 1, 44, 1.6); M(34.3, "no_2", -6, 0, 1.0, dai=1.6, ra=.9); M(34.32, "braam_2", -4, dai=1.7, ra=.9); nen("bungchay2", 34.3, 36, -12, vao=.05); M(34.7, "phale_0", -10)
# G01: Chloe vu oan, Brock bước vào
P(-9.2, "kinh2", -3, .1); P(-9.15, "kinh1", -5, .1); M(-9.0, "ongo_1", -8, 0, dai=2.4, ra=.5); nen("cuoinhom1", -6.2, -3.4, -15); nen("damdong2", -9, 0, -25, 1, 2600)
for b in (-6.1, -5.5, -4.9, -4.3, -3.7): P(b, "dapdat2", -8, .4, .8); tram(b, -9, 58, .6)
M(-2.33, "dam_0", -2, .3, 1.3); P(-2.33, "kentram2", -10, .3, 1.6)
# biến mất lần 1: đấm trúng ảnh, tan, hiện ra sau lưng
def bien(a, b, g=0, pan=0): M(a + .01, "phale_0", g - 5, pan, 1.2); vut(a + .04, g + 2, 1.5, pan); P(a, "gioroi1", g - 8, pan, 1.6, va=False, dai=.5); M(b, "tiasang_2", g - 9, -pan, 1.3); vut(b - .03, g + 2, 1.15, -pan); tram(b, g - 5, 60, .5)
vut(22.93, 4, .8, -.2); bien(23.0, 24.35, 1); nen("ongo1", 23.6, 24.6, -14)
# G04: loạt đòn biến mất
for i in range(6): P(35.25 + .12 * i, f"buoc{1 + i % 2}", -5 + i, -.3, .8); tram(35.25 + .12 * i, -8, 60, .4)
vut(35.95, 5, .8); bien(36.02, 36.22, 2, .3); M(36.42, "hit2_0", -5, -.2, 1.1); M(36.42, "dam_2", -1); P(36.43, "kentram1", -6, 0, .9); tram(36.42, 0, 50, 1)
vut(36.93, 5, .9, -.3); bien(36.97, 37.13, 2, -.3); no_lon(37.4, 2); vut(37.8, 4, 1.2); M(37.88, "phale_0", -4, 0, 1.3)
for i, b in enumerate((38.0, 38.17, 38.34, 38.51, 38.68, 38.85)): vut(b - .06, 2, 1.4 + .07 * i, (-1) ** i * .6); M(b, f"dam_{i % 8}", 0, (-1) ** i * .4, 1.15 + .04 * i); M(b, "tiasang_1", -12, (-1) ** i * .5, 1.2, dai=.35, ra=.2); P(b, "kentram2", -9, 0, 1 + .08 * i)
vut(39.0, 3, .9, .5); P(39.08, "cay1", -4, .5, 1.2); nen("cuoikhay1", 39.3, 40.2, -14); P(39.55, "gamgu1", 0, 0, .8)
nap_luc(39.9, 40.26, 3); no_lon(40.3, 5); [P(40.36 + .05 * i, f"xuyendat{1 + i % 4}", -4, .2 + .05 * i) for i in range(8)]; P(40.46, "batnhay1", -2, .5); vut(41.0, 1, 1.3, .5); P(41.78, "tiepdat2", 1, .5); tram(41.78, -4)
# G05: cú đấm lớn nhất, đỡ bằng một tay: lặng, rồi nổ
nap_luc(42.3, 43.38, 8); M(42.6, "set_1", -6); nen("chay1", 42.4, 43.4, -8, vao=.3, ra=.03); vut(43.42, 5, .7); M(43.5, "dam_5", 1, 0, .7); tram(43.5, 0, 46, .5); K.LANG.append((TP(43.62), TP(43.875))); no_lon(43.88, 7); M(43.9, "braam_0", -3); M(43.9, "chuong_0", -2, 0, .8); M(44.0, "set_0", -5); nen("gioroi2", 43.95, 45.3, -9, 1, vao=.05, ra=.6); nen("runso1", 44.0, 45.3, -12)
bien(45.3, 45.5, 1, .3); P(45.9, "kentram3", 0, 0, 1.3); M(45.92, "phale_0", -4, 0, .7); [P(45.95 + .1 * i, "kentram2", -7, 0, .8 + .1 * i) for i in range(4)]; M(46.3, "chuong_1", 0, 0, 1.0); M(46.3, "hit3_0", -8); vut(46.4, 2, .8, .4); P(47.1, "bung1", 0, .5, .6); tram(47.1, 0, 48, .8); P(47.12, "ao2", 0, .5, .6)
for i in range(3): P(47.35 + .4 * i, "gioroi1", -9 - 2 * i, .5, 1.9, va=False, dai=.8, lo=1400, ra=.4)
nen("ongo2", 47.2, 49.4, -12)
def coi(t, f, d, g): x = np.arange(int(d * SR)) / SR; y = np.sign(np.sin(2 * np.pi * f * x)) * np.minimum(1, x / .01) * np.minimum(1, (d - x) / .03); dat(TP(t), loc(y, 200, 2600) * .05, g, 0, "fx", .5)
coi(47.7, 392, .5, 0); coi(48.3, 392, .8, 0)
for i in range(6): P(47.95 + .27 * i, f"buoc{1 + i % 2}", -11, .3)
P(50.69, "vomot2", -3, .4); M(50.69, "dam_3", -12, .4, 1.5)
# G06-G07: Julian, đám đông, Arthur
for i in range(11): P(49.4 + .33 * i, f"buoc{1 + i % 2}", -13, -.6 + .08 * i)
nen("xixao", 54.6, 60.6, -9) if os.path.exists("tieng/xixao1.mp3") else nen("damdong2", 54.6, 60.8, -14, 1.05, 3200); nen("cuoikhay2", 56.3, 58.4, -11); nen("cuoinhom2", 57.0, 58.8, -16)
for i in range(8): P(63.5 + .36 * i, f"buoc{1 + i % 2}", -9, -.6 + .05 * i, .9)
nen("damdong1", 60.8, 70, -27, 1, 1800); M(66.25, "phale_0", -12, -.3, 1.4); M(69.3, "hit4_0", -8, 0, .8)
# nhạc riêng của trận (amnhac/nhac/bl_brock.mp3): trống thép, ghi-ta; tắt hẳn ở cú đỡ một tay
c0, c1 = TP(43.5), TP(43.88); nhac(0, "bl_brock", 0, c0, 1, .5, .04); nhac(c1, "bl_brock", 64 - (c1 - 41.68), 7.2, 2, .03, 2.2); nhac(48.6, "bl_brock", .2, 11.3, -2, 1.5, 1.2); nhac(58.9, "bl_brock", .2, 9.3, -1, 1.2, .5)
G = "../../whatif/02-backlash/giong/"; KG = [(0, 68.3, ir(1.1, ((.021, .3), (.037, .2)), 5200), .22)]; A, B = G + "G01-07-minku.mp3", G + "G01-05-brock.mp3"
do = tron("out/sfx_brockF.wav", [(A, .15, .2, 7.35), (B, 7.45, .2, 2.15), (G + "G02-brock.mp3", 9.45, 0, None), (G + "G02-minku.mp3", 11.95, 0, None), (G + "G03-brock.mp3", 20.5, 0, None), (A, 27.9, 9.15, 13.75), (B, 32.75, 3.6, 4.8), (G + "G04-nhanvien.mp3", 37.0, .2, None), (B, 40.0, 7.4, 8.56), (A, 42.35, 15.65, 19.1), (G + "G06-julian.mp3", 50.0, .1, 3.45), (A, 53.75, 20.95, 24.05), (G + "G06-julian.mp3", 57.0, 4.5, None), (A, 58.95, 25.38, None), (G + "G07-arthur.mp3", 64.6, .2, None)], KG, vat=[(11.9, 13.9, .5), (13.9, 15.4, .62), (20.4, 22.2, .45), (22.2, 24.1, .55), (27.95, 32.4, .15), (32.7, 33.9, .55), (39.95, 41.2, .5), (TP(3.55), TP(4.95), .1), (TP(43.52), TP(43.87), .9), (42.3, 45.9, .5)], nhan=(TP(3.36), TP(43.88), TP(37.4)))
print({t: float(do(t)) for t in (.5, 5, 8.5, 12.6, 15, 16.35, 20, 25.35, 27, 30, 34.2, 35.25, 36.3, 38.15, 41.5, 41.75, 44.2, 47, 52, 55, 61, 65.5)})
