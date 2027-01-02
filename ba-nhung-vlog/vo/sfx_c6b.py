# Tiếng chương 6 bản có trận đấu với cái bóng (159,3 s) -> out/sfx_c6b.wav. Lấy lại toàn bộ sfx_c6.py, dời giờ cho khớp chỗ chèn, rồi thêm tiếng của DauBong.tsx
s6 = open("sfx_c6.py").read(); a, b = s6.index("nen(\"hangtinh1\""), s6.index("V5 = A2"); exec(s6[:a].replace("75.6", "159.3"))
import sys; goc = dat; m6 = lambda t: t if t < 35.5 else None if t < 39.7 else t + 13.8 if t < 45.9 else t + 31.8 if t < 47.6 else None if t < 51.4 else t + 83.7; md = lambda t: t + 59.7 if t < 18 else t + 61.45 if t < 20.5 else None if t < 24.15 else t + 69.75; mt = lambda t: t + 51.15; mn = lambda t: t + 119.15; mk = lambda t: t + 35.55; ml = lambda t: t + 81.95
def doi(f):
    g = lambda t, *q, **k: goc(f(t), *q, **k) if f(t) is not None else None; globals()["dat"] = g
    if "tiengkit" in sys.modules: sys.modules["tiengkit"].dat = g
doi(m6); exec(s6[s6.index("\n", a) + 1:b].replace('nen("gioroi2", 46, 75.4', 'nen("gioroi2", 48, 75.4')); L6 = [(m6(x), m6(y)) for x, y in LANG if m6(x) is not None and m6(y) is not None]; LANG.clear(); LANG.extend(L6)
doi(lambda t: t); nen("hangtinh1", 0, 158.9, -15, .6, 700, vao=.3, ra=.4)
doi(md); LG = lambda x, y: LANG.append((md(x), md(y)))
def quet(t, g=-8, p=1.0): P(t, f"vung{1 + int(t * 9) % 4}", g, .2 * (-1) ** int(t * 5), p, dai=.25)
def muc(t, g=-8, p=.8): P(t, f"muc{1 + int(t * 3) % 2}", g, 0, p, dai=.6, ra=.2)
# 1-2 thách đấu
ken(.15, -12, -5); day(0, 4.5, (-24, -17, -12), -9, .8, .4); P(1.3, "ao1", -13, .4, .8, dai=.3); P(3.1, "co1", -12, .3, .8, .5, dai=.3); that(3.3, "naclen1", -11, .9, .9, -.2, .05, .3)
# 3 đấm vào khoảng không
chan(4.5, 5.35, .17, BU, -9, -.1); quet(5.48, -5); muc(5.35, -5); muc(5.9, -5, .7); P(6.48, "namtay1", -5, 0, 1.5, dai=.2); P(6.5, "dam2", -9, 0, 1.5); uych(6.95, 3)
# 4 soi gương
[quet(7.68, -6, 1.1 + .2 * i) for i in range(2)]; lon(7.79, [("dam1", -2, .8), ("bung2", -8, 1.1)], -2, 48, .9); ding(7.8, 1175, -12, 1.4); quet(8.68, -5); lon(8.77, [("dam3", -2, .8), ("namtay2", -3, .9)], -1, 46, .9); P(8.85, "gioroi1", -6, -.3, 1.3, va=False, dai=.6, vao=.02, ra=.2)
# 5 mực quấn
muc(9.7, -4, .6); gam(9.7, 1.2, -9, 44); P(10.0, "soi2", -7, 0, .7, .4, dai=.8); P(10.3, "gioroi1", -8, 0, 1.1, va=False, dai=.5, vao=.1, ra=.1); [P(10.6 + .16 * i, "ao3", -15, 0, 1.6, dai=.12) for i in range(3)]
# 6 năm cái bóng
[quet(11.4 + .09 * i, -9, 1 + .08 * i) for i in range(5)]; LG(11.8, 11.93); lon(11.95, [("dam1", -1, .7), ("dam4", -2, .9), ("bung3", -5, .9)], 2, 40, 1.4); P(12.05, "gioroi1", -5, 0, 1.2, va=False, dai=.7, vao=.02, ra=.2)
# 7 cú bổ khổng lồ
P(13.12, "gioroi1", -3, 0, .7, va=False, dai=.25, vao=.15, ra=.03); lon(13.35, [("xuyendat1", -2, .7), ("dam1", -3, .6)], 2, 36, 1.4); gam(13.4, 1.05, -5, 38); [P(13.6 + .22 * i, "sannut" + str(1 + i % 2), -10 + i, 0, 1.1, dai=.3) for i in range(4)]; LG(14.38, 14.44); lon(14.45, [("bung1", -1, .6), ("xuyendat2", -1, .6), ("da1", -4, .6)], 4, 32, 2.0); nuoc(14.45, 15.4, -3, 0, 0); P(14.6, "maisap1", -9, .2, .9, dai=1.0, ra=.5)
# 8 im lặng, tự đứng dậy
[tho_(15.3 + .5 * i, -5 - i, .8, .4) for i in range(4)]; [giotn(15.65 + .7 * i, -5) for i in range(4)]; P(16.4, "co1", -11, -.2, .7, .5, dai=.4); nuoc(16.5, 17.5, -14, -9, -.2); P(17.6, "namtay2", -9, 0, .9, dai=.25); tram(17.6, -6, 50, .6)
for i in range(6): note(15.2 + .5 * i, (0, 3, 7, 3, 8, 7)[i] - 5, -13, .3 * (-1) ** i)
dap(4.5, 9.5, 126, 0, -7, True); dap(9.7, 14.3, 132, 2, -6, True)
# 9 giọt nước
day(18, 20.5, (-24, -17), -11, .4, .1); [trong(18.3 + .7 * i, -9) for i in range(3)]; LG(20.15, 20.33); giotn(20.36, 4); tram(20.4, -6, 60, .6)
# 10 giáp lá cà
for t, k in ((21.0, 0), (22.22, 1), (22.7, 2), (23.72, 4)): lon(t, [(f"dam{1 + int(t * 7) % 4}", -2 + k * .5, .85), (f"namtay{1 + int(t * 3) % 2}", -5, 1.0)], -3 + k, 50, .8)
[quet(t, -5, 1.1) for t in (20.9, 21.34, 21.76, 22.14, 22.62, 23.12, 23.18, 23.64)]; P(23.8, "xuyendat2", -7, -.2, .9, dai=.6, ra=.3); dap(20.6, 26.1, 144, 0, -4, True)
# 11 lưỡi mực
for t in (24.75, 25.2, 25.7): P(t - .05, "choren" + str(1 + int(t) % 4), -6, 0, 1.3, va=False, dai=.5, vao=.04, ra=.2); quet(t, -4, .8)
# 12-13 rồng mực
gam(26.2, 1.6, -2, 34); nen("gioroi1", 26.2, 31.0, -12, .8, vao=.2, ra=.8); muc(26.3, -4, .5); [quet(t, -8, .6) for t in (27.1, 28.0, 28.9, 29.6)]; gam(28.4, 1.5, -6, 40); day(26.2, 30.8, (-24, -12, -5, 0), -9, .5, .6); dap(26.3, 30.0, 150, 3, -9, True)
# 14-15 im, rồi ra đòn trước
LG(30.55, 30.75); [trong(30.9 + .3 * i, -7 + i) for i in range(3)]; day(30.8, 32.1, (-12, -5, 0), -11, 1.0, .03); P(31.8, "gioroi1", 0, 0, 1.3, va=False, dai=.34, vao=.1, ra=.02); LG(32.04, 32.13)
lon(32.14, [("bung1", 1, .6), ("bung3", 0, .6), ("dam1", -1, .55)], 5, 30, 2.6); noTo(32.16, -1); ken(32.16, 0, -2); [muc(32.4 + .2 * i, -9, .6 + .1 * i) for i in range(5)]; day(32.2, 34.0, (-12, -5, 0, 4, 7), -5, .05, .8)
# 16 đòn cuối
uych(34.0, 5); lon(34.0, [("tiepdat1", -2, .7)], 0, 40, 1.0); muc(34.2, -5, .7); [tho_(34.45 + .25 * i, -5, .8, .25) for i in range(2)]; [trong(34.7 + .15 * i, -6 + i) for i in range(5)]; chan(35.28, 35.9, .12, BU, -5, 0); nuoc(35.3, 35.95, -6, 0, 0); P(35.85, "gioroi1", -1, 0, 1.1, va=False, dai=.3, vao=.2, ra=.02); LG(35.94, 35.985)
lon(36.0, [("bung2", -2, .6), ("xuyendat1", -2, .6)], 4, 30, 2.4); P(36.02, "gioroi1", 1, .4, .7, va=False, dai=.95, vao=.01, ra=.6); P(36.1, "maisap2", -6, .6, .9, dai=1.2, ra=.5); P(36.12, "tuong2", -5, .6, .7, dai=.9, ra=.4)
# 17-19 lặng
[giotn(t, -9) for t in (37.6, 38.4, 39.5, 40.4)]; [tho_(37.7 + .6 * i, -9 - i, .8, .45) for i in range(3)]; P(39.6, "ao2", -13, 0, .8, dai=.35); day(37.4, 42.2, (-12, -5, 0, 4), -15, 1.5, .5); ding(41.0, 1319, -10, 2.4, .1); ding(41.25, 1760, -13, 2.2, -.1)
# 20 con quỷ năm xưa
ding(42.28, 988, -13, 2.0); gam(42.4, 2.1, -5, 42); day(42.3, 44.7, (-20, -14, -8), -9, .2, .1); [P(42.8 + .5 * i, "ao1", -18, .2, .6, dai=.4) for i in range(3)]; LG(44.66, 44.72)
# 21-22 quỳ xuống
P(45.1, "ao1", -8, .2, .6, dai=.6); lon(45.6, [("tiepdat1", -7, .8)], -6, 44, .9); ken(45.65, -12, -8); [ding(45.7 + .28 * i, 1046 * 2 ** ((0, 4, 7, 12)[i] / 12), -12, 2.6, .25 * (-1) ** i) for i in range(4)]; day(45.5, 49.4, (-12, -5, 0, 4, 7), -8, 1.0, .5); P(47.8, "ao2", -11, -.2, .8, dai=.4); that(48.2, "naclen1", -9, .5, 1.0, -.2, .05, .3)
for i in range(18): note(37.5 + .5 * i, M1[i % 8] + (0 if i < 9 else -3), -17, .3 * (-1) ** i)
for i in range(7): note(45.8 + .5 * i, M1[i % 8], -12, .3 * (-1) ** i)
# khổ luyện
doi(mk); LK = lambda x, y: LANG.append((mk(x), mk(y)))
[tho_(.15 + .36 * i, -5, .7, .26) for i in range(3)]; [P(.3 + .7 * i, "co1", -13, 0, .8, .5, dai=.3) for i in range(2)]; [P(t, f"da{1 + i % 3}", -15, .3, 1.3, dai=.15) for i, t in enumerate((1.5, 1.72, 1.95, 2.05, 2.2))]; P(1.9, "ao2", -8, .1, 1.4, dai=.25); P(2.12, "namtay2", -5, .2, .9, dai=.25)
[P(2.7 + .37 * i, "co2", -9, -.3, .6, .5, dai=.3) for i in range(4)]; nen("xuyendat2", 2.6, 4.0, -18, .5, 500, vao=.2, ra=.2); [chan(2.65 + .37 * i, 2.75 + .37 * i, .2, BU, -8, .2) for i in range(4)]
damda(4.25, 1); that(4.6, "naclen1", -5, 0, 1.0, 0, .05, .3); [tho_(5.0 + .3 * i, -9, 1.2, .22) for i in range(2)]; [P(t, f"ao{1 + i % 3}", -11, 0, 1.5, dai=.2) for i, t in enumerate((5.7, 5.95, 6.15))]; P(6.3, "soi1", -7, 0, 1.0, .3, dai=.3)
gam(6.8, .5, -20, 60); uych(7.5, 4); [P(7.52 + .05 * i, f"da{1 + i}", -5, .3 * (-1) ** i, .9, dai=.3) for i in range(2)]; [P(8.2 + .49 * i, "ao1", -12, 0, .7, dai=.35) for i in range(4)]; [tho_(8.4 + .5 * i, -8, .8, .35) for i in range(3)]
that(10.3, "naclen1", -5, .3, 1.6, 0, .1, .3); nen("gioroi2", 9.9, 12.5, -14, .5, 700, vao=.4, ra=.4); P(11.1, "ao2", -11, -.2, .7, dai=.5); ding(11.5, 1175, -15, 2.2)
day(12.5, 14.25, (-24, -12, -5), -9, 1.5, .03); [trong(12.9 + .3 * i, -9 + 1.5 * i) for i in range(5)]
for i, t in enumerate((14.28, 14.7, 15.0, 15.22, 15.42)): damda(t, 1 + .5 * i, .95); trong(t, -3 + i * .6)
[note(.2 + .5 * i, (0, 3, 7, 3, 8, 7, 3, 0)[i % 8] - 5, -14, .3 * (-1) ** i) for i in range(24)]; dap(0, 4.0, 118, 0, -9, True)
# đấu nhanh như điện
doi(ml); LL = lambda x, y: LANG.append((ml(x), ml(y)))
P(.3, "gioroi1", -3, 0, 1.7, va=False, dai=.3, vao=.02, ra=.1)
def chop(t, k=0, pan=0): P(t - .05, f"vung{1 + int(t * 9) % 4}", -9 + k, pan, 1.7, dai=.14); P(t, f"dam{1 + int(t * 13) % 4}", -5 + k, pan, 1.25, dai=.22); n = int(.16 * SR); x = np.arange(n) / SR; dat(t, loc(rng.standard_normal(n), 1800, 9000) * np.exp(-x * 30) * (.6 + .4 * np.sin(2 * np.pi * 61 * x)) * .2, -8 + k, pan, "fx", .5)
[chop(.42 + .2 * i - .0035 * i * i, -4 + .2 * i, .5 * (-1) ** i) for i in range(13)]
for t, k in ((3.07, 0), (3.72, 2), (4.01, 3), (4.56, 4)): chop(t, k); lon(t, [("dam1", -4 + k, .8)], -4 + k, 48, .5)
quet(3.38, -5, 1.2); quet(4.27, -5, 1.2); nen("gioroi1", 4.75, 6.75, -9, 1.2, vao=.1, ra=.2); chan(4.8, 6.7, .13, BU, -8, 0); [chop(t, 1) for t in (5.3, 5.72, 6.1, 6.45)]
[muc(6.75 + .07 * i, -9, 1.0) for i in range(4)]; [trong(7.0 + .3 * i, -9) for i in range(3)]; LL(7.82, 7.98); P(8.02, "gioroi1", -4, 0, 1.6, va=False, dai=.45, vao=.05, ra=.1); [(chop(t, 0, .5 * (-1) ** i), muc(t, -6, 1.1)) for i, t in enumerate((8.12, 8.2, 8.28, 8.36))]
muc(8.66, -3, .6); P(8.98, "gioroi1", -3, 0, 1.3, va=False, dai=.5, vao=.02, ra=.2); LL(9.5, 9.68); P(9.72, "kinh1", -9, 0, 1.6, dai=.25); P(9.78, "kinh2", -8, .3, 1.4, dai=.3); P(9.86, "gioroi1", 0, .2, 1.6, va=False, dai=.16, vao=.05, ra=.02); lon(10.02, [("bung2", -2, .8), ("xuyendat1", -3, .8), ("dam1", -2, .7)], 3, 36, 1.2)
P(10.3, "gioroi1", -3, 0, 1.2, va=False, dai=.3, vao=.2, ra=.02); LL(10.54, 10.605); lon(10.62, [("bung1", 0, .6), ("bung3", -1, .7), ("dam1", -1, .6)], 5, 31, 2.0); noTo(10.64, -3); ken(10.62, -5, -3); nuoc(10.95, 12.0, -6, -4, 0); [giotn(11.1 + .09 * i, -9, .5 * (-1) ** i) for i in range(8)]; [lon(11.16, [("tiepdat1", -5, .9)], -6, 46, .6) for _ in (0,)]
dap(.3, 4.7, 156, 0, -8, True); dap(4.75, 7.7, 162, 2, -7, True); dap(8.7, 10.2, 162, 3, -6, True); day(0, 10.5, (-24, -12, -5), -11, .5, .1)
# tua nhanh: ngày nào cũng đấm dưới chân núi
doi(mt); [damda(.1 + .095 * i, -5 + .15 * i, .95) for i in range(24)]; [trong(.1 + .19 * i, -7 + .3 * i) for i in range(12)]; day(0, 2.4, (-17, -10, -5), -11, 1.8, .05); P(1.2, "sannut2", -9, .2, .9, dai=1.0, ra=.4)
# ngày cuối cùng: đấm bay cả ngọn núi
doi(mn); LN = lambda x, y: LANG.append((mn(x), mn(y)))
nen("gioroi2", 0, 8.2, -14, .6, 800, vao=.5, ra=.3); day(.3, 5.4, (-24, -17, -12), -10, 1.5, .5); [P(.3 + .42 * i, "buoc1", -10, -.2, .8, dai=.2) for i in range(5)]; ken(.9, -12, -7); P(2.95, "namtay1", -12, 0, .7, dai=.25); tram(3.0, -10, 46, .8); [note(2.4 + .5 * i, (0, 4, 7, 12, 11, 7)[i] - 5, -12, .3 * (-1) ** i) for i in range(6)]
muc(4.3, -5, .6); muc(4.8, -6, .8); [ding(4.95 + .14 * i, 784 * 2 ** ((0, 4, 7, 12)[i] / 12), -14, 1.6, .2 * (-1) ** i) for i in range(4)]; gam(4.9, 2.2, -7, 40); ding(5.95, 1760, -10, 1.4)
[trong(5.6 + .27 * i, -8 + 1.6 * i) for i in range(6)]; day(5.5, 7.1, (-12, -5, 0, 7), -8, 1.4, .02); P(6.5, "co1", -9, 0, .6, .5, dai=.4); P(7.02, "gioroi1", -2, 0, 1.4, va=False, dai=.2, vao=.1, ra=.02); LN(7.08, 7.185)
lon(7.2, [("dam1", 0, .6), ("da1", -3, .6), ("bung2", -4, .7)], 2, 38, 1.0); LN(7.62, 8.42); goc(mn(8.15), lay("da3")[0][:int(.15 * SR)], -11, .2, "nhac", .6)
[P(8.45 + .16 * i, f"sannut{1 + i % 2}", -15 + 1.4 * i, .1 * i, 1.3 - .07 * i, dai=.5, ra=.2) for i in range(8)]; gam(8.5, 1.8, -9, 30); day(8.5, 10.25, (-24, -12, 0, 7), -12, 1.6, .02); P(9.5, "maisap1", -7, .3, .7, dai=1.0, ra=.3); LN(10.2, 10.33)
lon(10.35, [("bung1", 2, .5), ("bung3", 1, .5), ("xuyendat1", 1, .5), ("tuong1", 0, .5)], 7, 27, 3.2); noTo(10.37, 1); noTo(10.7, -5, .4); ken(10.35, -12, 0); ken(10.4, -5, -4); P(10.6, "maisap2", -2, .3, .7, dai=2.4, ra=1.0); P(10.9, "maisap1", -3, .5, .6, dai=2.2, ra=1.0); nen("gioroi1", 10.5, 13.0, -4, .7, vao=.1, ra=.6); day(10.4, 13.0, (-24, -12, -5, 0, 7), -4, .05, .4); [trong(10.36 + .36 * i, 1 - .6 * i) for i in range(7)]
lon(13.35, [("bung2", -13, .6), ("xuyendat3", -13, .6)], -8, 34, 1.0); [P(13.38 + .2 * i, "kinh" + str(1 + i % 2), -12 - i, .3, .7, dai=.8) for i in range(5)]; day(13.4, 16.2, (-12, -5, 0, 4, 7), -9, 1.2, .9); nen("gioroi2", 13.4, 16.0, -13, .8, 1400, vao=.3, ra=.5)
[P(14.5 + .13 * i, f"da{1 + i % 3}", -13 - .3 * i, .4 * (-1) ** i, 1.2, dai=.2) for i in range(9)]; muc(14.5, -8, .9); tho_(14.55, -7, .8, .35); that(15.42, "vomot2", -8, .2, .3, .2, .005, .1)
doi(lambda t: t)
c = s6[b:s6.index("H = ir(")]; exec(c); VO = [(f, m6(t), x, y if not (f.endswith("062.wav") and x == 0) else .95) for f, t, x, y in VO if m6(t) is not None]; VO += [(V5, mn(1.5), 6.2, 7.15), (V5, mn(8.6), 7.15, None), (A1 + "062.wav", mn(13.25), 2.15, 3.95)]; B = "../../whatif/01-shadow/giong/chuong6-bong-%d.mp3"
VO += [(B % 1, md(.5), 0, None), (B % 2, md(5.0), 0, None), (B % 3, md(9.9), 0, None), (B % 4, md(27.2), 0, None), (B % 5, md(36.9), 0, None), (B % 6, md(40.45), 0, None), (B % 7, mk(3.9), 0, None), (B % 8, ml(.5), 0, None)]
H = ir(2.4, ((.18, .3), (.33, .22)), 3600); r = tron("out/sfx_c6b.wav", VO, [(0, 159.3, H, .55)], [(mn(13.2), mn(15.2), .6)], tuple(map(m6, (1.5, 25.85))) + tuple(map(mn, (7.2, 10.35))) + tuple(map(md, (11.95, 14.45, 32.14, 36.0))))
print([float(r(t, 1)) for t in range(0, 158, 4)])
