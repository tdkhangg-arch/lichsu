# Tiếng cho trận 2 "ZERO vs BRAM" (Shadow-Bram, 53,78 s) -> out/sfx_bram.wav
import os; os.environ["DAI"] = "53.78"
from tiengkit import *
A1, A2 = "../../whatif/01-shadow/build/audio/", "../../whatif/01-shadow/build/audio2/"; QUY, BUA, TRA, NGA, DE, N10, N100, CHAM = 7.0, 25.5, 27.7, 29.55, 32.9, 34.9, 36.4, 44.5
nen("gioroi2", 0, 5.2, -20, .8); nen("damdong1", 0, 3.4, -22, .8, 2500, ra=1.2); chan(.2, 2.2, .345, BU, -6, .6, .25)
for i in range(7): P(1.9 + .13 * i, "soi" + str(1 + i % 3), -20, -.3 + .1 * i, 1.5, dai=.35)
P(2.78, "da1", -6, -.1, 1.3, dai=.5); tram(2.78, -8, 60, .6)
# kéo trời
P(3.1, "ao3", -8, -.1, .8); P(4.6, "gioroi1", -5, 0, .55, .6, va=False, dai=2.0, vao=1.3, ra=.1); nen("hangtinh1", 3.2, 47.9, -17, .7, vao=1.8, ra=1.5); nen("gioroi2", 4.4, 30.9, -15, .5, 1500, vao=1.0, ra=2); LANG.append((5.04, 5.11))
lon(5.12, [("no2", 1, .7), ("dapdat4", 0, .7), ("taiko1", 0, .7)], 4, 38, 2.6); P(5.2, "sannut2", -4, -.1, .8); P(5.3, "thet1", -12, .4, .5, .7, va=False, dai=1.6, vao=.3, ra=.8)
# Kneel
LANG.append((QUY - .1, QUY - .006)); lon(QUY, [("no1", 2, .62), ("tuong4", 0, .7), ("taiko4", 2, .65)], 5, 34, 3.0); P(QUY + .05, "bongluot3", -4, 0, .4, .8); P(QUY + .1, "damdong2", -3, 0, .8, .6, va=False, dai=2.2, vao=.05, ra=1.0)
for i in range(26): P(QUY + .3 + 1.1 * (i / 26) ** .8, "dapdat" + str(1 + i % 4), -13 - 3 * rng.random(), -.9 + 1.8 * rng.random(), .9 + .4 * rng.random(), .5, dai=.4)
P(8.9, "damdong2", -5, 0, .75, .5, va=False, dai=1.3, vao=.05, ra=.4)
for i in range(12): P(9.0 + .4 * i / 12, "tiepdat" + str(1 + i % 4), -9, -.7 + 1.4 * i / 12, .8 + .3 * rng.random(), .3, dai=.3)
for d, q in ((0, .4), (.06, -.4), (.12, 0)): P(10.14 + d, "roi" + str(1 + int(d * 20) % 3), -5, q, 1.1, dai=.6); P(10.15 + d, "dapdat3", -5, q, .9); P(10.16 + d, "thet3", -14, q, 1.5, dai=.35)
for d, q in ((0, 0), (.05, -.5), (.1, .5)): P(11.1 + d, "cay2", -7, q, 1.3, dai=.4); P(11.1 + d, "bung2", -10, q, .8, dai=.4)
nen("damdong1", 11.5, 18.2, -20, .6, 1400); nen("damdong2", 13.3, 14.7, -14, .7, 2200, vao=.1, ra=.3); P(15.4, "ao1", -14, 0); P(16.85, "ao2", -12, .1, 1.2)
# bước không tiếng: chỉ nghe sàn nứt
for i in range(6): t = 18.35 + i * .46; P(t, "sannut" + str(1 + i % 2), -5 - i * .5, .4 - .1 * i, 1.0 + .06 * i, .5, dai=.8); P(t + .05, "soi" + str(1 + i % 3), -15, .4 - .1 * i, 1.2, dai=.4)
# búa
P(23.0, "het2", -9, -.2, .62, .5)
for i in range(18): P(23.1 + .8 * i / 18, "da" + str(1 + i % 3), -12 + i * .3, -.7 + 1.4 * rng.random(), .8 + .4 * rng.random(), .4, dai=.4)
nen("runso1", 23.0, 25.4, -14, .7, bus="fx", vao=.6, ra=.1); lon(24.02, [("tuong1", 0, .8), ("da2", 0, .6), ("thet2", -10, .6)], 0, 46, 1.2, -.2); P(24.5, "batnhay1", -4, -.2, .75); P(24.95, "het3", -6, -.2, .62, .5); P(25.36, "vung1", 2, -.1, .5, .3); P(25.1, "gioroi1", -4, -.2, .8, tu=1.0, dai=.38, vao=.3, ra=.02, va=False); LANG.append((BUA - .07, BUA - .005))
lon(BUA, [("no1", 3, .7), ("tuong3", 2, .7), ("dapdat4", 2, .65), ("thet1", -8, .5)], 5, 36, 2.8); P(BUA + .08, "sapnha1", -5, 0, .7, .6, va=False, dai=2.4, ra=1.2); P(BUA + .3, "soi2", -8, .1, .8)
P(26.8, "bung3", -9, -.1, 1.6, dai=.4); P(27.15, "het4", -15, -.5, .7, dai=.6); P(TRA + .1, "vung3", -4, -.1, .8); P(TRA + .1, "ao2", -8, 0); P(TRA + .44, "dapdat2", -3, -.4, .85); P(28.35, "dam3", -4, -.3, .7); P(28.95, "cay1", -10, -.3, .6, va=False, dai=.7, ra=.2); P(29.2, "runso2", -10, -.4, .8, va=False, dai=.4); LANG.append((NGA - .06, NGA - .005))
lon(NGA, [("dapdat1", 3, .65), ("tuong2", 1, .75), ("no3", -4, .7)], 4, 40, 2.0, -.4); P(NGA + .15, "sannut1", -5, -.4, .8); P(30.2, "het1", -12, -.4, .6)
# bóng trườn, nặng dần
nen("bongluot1", 31.3, 32.9, -13, .4, bus="fx", vao=.3, ra=.1); P(32.35, "bongluot2", -8, -.2, 1.5, .5, dai=.6); lon(DE, [("muc1", -2, .7), ("dapdat3", -5, .7)], -2, 50, 1.2)
lon(N10, [("taiko1", 2, .75), ("sannut2", -1, .9), ("da3", -3, .7)], 2, 44, 1.6); LANG.append((N100 - .1, N100 - .006)); lon(N100, [("taiko4", 4, .6), ("tuong4", 1, .7), ("no2", 0, .65), ("sannut1", 0, .8)], 5, 34, 3.0); P(N100 + .1, "soi3", -7, 0, .8); nen("runso1", N100, 41.5, -19, .55, bus="fx", vao=.2, ra=1)
P(35.0, "het4", -11, -.1, .6, dai=.8); P(37.0, "gamgu1", -15, -.1, .75, va=False, dai=1.6, vao=.3, ra=.7); P(39.62, "dapdat3", -3, -.1, .75); P(39.65, "sannut2", -7, 0, 1.1, dai=.9); P(40.9, "cay2", -14, 0, .5, va=False, dai=.8, vao=.1, ra=.3); P(41.15, "bung1", -8, 0, .7, dai=.5)
P(CHAM, "bung2", -5, 0, .75, .5); tram(CHAM, -9, 48, .8); chan(46.0, 47.9, .345, BU, -3, .5, .1)
# hai / năm
lon(48.02, [("taiko1", -3, .85), ("dapdat4", -8, .8)], -4, 46, 1.6); nen("damdong2", 48.05, 50.5, -14, vao=.15, ra=.12); nen("damdong1", 48.05, 50.5, -16, vao=.1, ra=.12)
for i in range(10): P(50.98 + i * .13, "keo" + str(1 + i % 4), -9, -.6 + .13 * i, 2 ** ((i * 2 % 7 + 12) / 12), .8, va=False, dai=.5, ra=.3)
nen("gioroi2", 50.45, 53.78, -26, .5, 900, ra=.4)
# nhạc
day(0, 3.0, (-14, -7), -13); [trong(t, -8, 1) for t in (.35, 1.2, 1.9, 2.05)]; ken(3.05, -14, -9); day(3.2, 5.05, (-14, -13, -7), -10, 1.6, .05); ken(5.14, -16, -4); ken(QUY + .02, -19, -2)
day(8.2, 14.6, (-19, -12, -11), -12, 1, .6); [trong(t, -9, 1) for t in (9.0, 10.14, 11.1, 12.0, 12.9, 13.8)]
for i, s in enumerate((0, 7, 3, 7, 0, 8, 7, 3)): note(15.0 + i * .33, s - 2, -13, .4 * (-1) ** i)
day(20.3, 22.9, (-14, -8), -15, .6, .1); dap(23.0, 25.35, 144, -2, -8, True); ken(BUA, -19, -4)
for i, s in enumerate((0, 7, 3, 7, 0, 8)): note(26.7 + i * .2, s, -11, .4 * (-1) ** i)
ken(NGA, -14, -6); day(31.0, 36.3, (-19, -18, -12), -11, 1.2, .05); [trong(t, -8 + 1.2 * i, 1) for i, t in enumerate((33.6, 34.25, 35.3, 35.65, 35.95, 36.15))]; ken(N100, -21, -2); day(37.0, 45.6, (-14, -7, -2, 1), -13, 2, 1.8); [trong(t, -14, 1) for t in (38.6, 40.0, 41.6)]
ken(48.02, -9, -5); dap(48.2, 50.3, 138, 0, -10, True); day(50.45, 53.78, (-13, -7, -1), -12, .5, .5)
r = tron("out/sfx_bram.wav", [(A1 + "096.wav", .4, 0, None), (A1 + "097.wav", 6.3, 0, None), (A1 + "098.wav", 8.35, 0, None), (A2 + "ddf44303df.wav", 18.4, 0, None), (A1 + "100.wav", 23.1, 0, None), (A1 + "101.wav", 31.0, 0, None), (A1 + "102.wav", 38.8, 0, None), (A2 + "03d4584630.wav", 46.1, 0, None), (A1 + "104.wav", 48.2, 0, None)], [(0, 60, ir(1.8, ((.16, .28), (.31, .2)), 4000), .6)], [(13.2, 14.6, .2), (43.0, 45.8, .45), (45.8, 47.9, .35), (18.2, 22.9, .15)], (5.12, QUY, BUA, NGA, N10, N100))
print({n: (r(t - .06, .05), r(t)) for n, t in (("trời", 5.12), ("quỳ", QUY), ("búa", BUA), ("đổ", NGA), ("x10", N10), ("x100", N100), ("trán", CHAM))})
