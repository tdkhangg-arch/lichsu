# Tiếng cho đoạn nối trước và sau trận Rook (Shadow-NoiDong, 19,88 s) -> out/sfx_noi.wav
import os; os.environ["DAI"] = "19.88"
from tiengkit import *
A2 = "../../whatif/01-shadow/build/audio2/"; G1, G2, G3, HB = .35, 7.9, 14.75, 14.45; HUC, TU, TH, BA = G1 + 1.4, G1 + 2.72, G1 + 4.1, G1 + 5.05
# đấu trường: đám đông reo, chó lửa gầm rồi phi nặng
nen("damdong1", 0, TU + .9, -15, vao=.2, ra=.8); P(-.1, "bungchay1", -4, -.5, .8, va=False, dai=1.2, ra=.5); P(0, "gamgu1", -5, -.4, .62, va=False, dai=1.5, ra=.3, v=.5); P(.12, "het3", -9, -.6, .9, .6); nen("luanen1", 0, 2.2, -16, .8, bus="fx", vao=.2, ra=.3)
for i, t in enumerate((.3, .42, .58, .7, .85, .95, 1.08, 1.18, 1.3, 1.38, 1.48, 1.56, 1.64)): P(t, "dapdat" + str(1 + i % 4), -11 + i * .5, -.5 + .5 * i / 12, .72 + .08 * (i % 2), .5, dai=.5)
P(1.05, "gamgu2", -5, -.2, .7, va=False, dai=.6, vao=.1, ra=.1); LANG.append((HUC - .06, HUC - .004))
# cú húc: thịt, đất, lửa; người bị đẩy đi rồi mới văng
lon(HUC, [("dam4", 2, .62), ("da2", 1, .7), ("dapdat2", 0, .7), ("bungchay3", -5, .9)], 3, 46, 1.6); P(HUC + .15, "vung1", 0, .2, .75, pan2=.8); P(HUC + .17, "gioroi1", -4, .3, 1.3, tu=1.2, dai=1.2, vao=.03, ra=.3, va=False); P(HUC + .1, "soi1", -12, 0, dai=1.0)
P(2.75, "gioroi1", -5, -.3, 1.6, tu=1.0, dai=.4, vao=.25, ra=.03, va=False, pan2=.1); LANG.append((TU - .07, TU - .004))
lon(TU, [("tuong2", 3, .8), ("no2", -2, .9), ("da1", 0, .8), ("dapdat1", -2, .7)], 2, 50, 1.7, .1); P(TU + .05, "sapnha2", -4, .1, .95, .6, va=False, dai=2.0, ra=.7); P(TU + .3, "soi2", -8, .2, .9); P(TU + .12, "damdong2", -5, -.1, 1.1, .5, va=False, dai=2.0, vao=.05, ra=.8)
# ngoài trời, tháp, tiệm bánh
nen("gioroi2", 3.85, 7.75, -18, .9, vao=.15, ra=.6); P(3.86, "gioroi1", -7, -.6, 1.35, tu=1.2, dai=.6, vao=.05, ra=.05, va=False, pan2=.05); lon(TH, [("tuong3", 2, .85), ("da3", -1, .7), ("cot1", 0, .9)], 1, 52, 1.3, .1); P(TH + .1, "soi3", -8, .2, .9); P(TH + .15, "thet1", -13, .1, .7, va=False, dai=1.1, ra=.5)
P(4.98, "gioroi1", -6, -.4, 1.5, tu=1.2, dai=.42, vao=.2, ra=.03, va=False, pan2=0); LANG.append((BA - .06, BA - .004))
lon(BA, [("maisap1", 1, 1.05), ("cay1", 0, 1.0), ("dam2", 0, .8)], 0, 55, 1.2); P(BA + .03, "kinh1", -5, .2, 1.0, .4); P(BA + .06, "cay2", -6, -.2, 1.0, va=False, dai=1.2, ra=.4); P(BA + .44, "tiepdat2", -4, 0, .8); P(BA + .1, "bung3", -8, 0, .8, .3)
for i in range(16): P(6.35 + 1.0 * rng.random(), "tiepdat" + str(1 + i % 4), -17 - 4 * rng.random(), -.7 + 1.4 * rng.random(), 1.9 + .5 * rng.random(), .25, dai=.18)
P(6.95, "tiepdat4", -5, 0, 1.7, dai=.3); P(6.95, "bung2", -10, 0, 1.6, dai=.4); P(7.25, "ao2", -13, 0, .9)
# người ùa ra tường thành
nen("damdong2", 7.72, 12.3, -13, vao=.15, ra=.6); nen("damdong1", 7.72, 12.2, -14, vao=.15, ra=.6)
for k in range(5): chan(7.75 + .07 * k, 8.95 + .1 * k, .13 + .012 * k, CH, -11, -.8 + .4 * k)
for i in range(12): P(8.2 + .9 * i / 12, "namtay" + str(1 + i % 2), -14, -.9 + 1.8 * rng.random(), 1.1, dai=.3)
for t, q in ((9.5, -.4), (9.75, .3), (10.1, 0)): P(t, "bongluot" + str(1 + int(q > 0)), -9, q, 1.3, .5)
nen("luanen1", 10.8, 14.45, -15, vao=.3, ra=.1); chan(11.0, 12.15, .5, BU, -13, .1); P(11.3, "damdong2", -7, 0, .85, .4, va=False, dai=1.0, vao=.1, ra=.6)
chan(12.3, 14.3, .92 / 1.05, BU, -2, 0); [P(t, "soi" + str(1 + i), -14, .1, 1.1, dai=.6) for i, t in enumerate((12.5, 13.3))]; P(12.15, "gioroi2", -13, 0, 1, va=False, dai=2.2, vao=.3, ra=.6)
# sau trận: im phăng phắc, chỉ còn tiếng chân
nen("gioroi2", HB, 19.88, -24, .8, vao=.2, ra=.3); chan(HB + .3, 19.5, .345, BU, -5, .1, -.15); P(HB + .4, "damdong2", -13, 0, .8, .6, va=False, dai=1.6, vao=.2, ra=.8)
for i, t in enumerate((15.1, 15.4, 15.6, 15.75, 16.0, 16.2)): P(t, "ao" + str(1 + i % 3), -13, -.6 + .25 * i, 1.0, .4); P(t + .1, "tiepdat" + str(1 + i % 4), -18, -.6 + .25 * i, 1.5, dai=.3)
P(17.5, "ao1", -8, .2, 1.1); P(18.15, "ao2", -9, .25, .95); P(18.4, "ao3", -12, .25, 1.3)
# nhạc
dap(.1, 1.68, 150, -2, -8); ken(HUC, -14, -7); ken(TU, -12, -6); dap(TU + .2, 5.35, 158, 0, -9, True); ken(BA, -9, -7)
for i, s in enumerate((0, 7, 3, 7, 0, 8, 7)): note(5.95 + i * .235, s, -10, .4 * (-1) ** i)
day(7.75, 10.8, (-12, -5, 0), -13, .5, .5); dap(7.9, 10.7, 126, -2, -13); day(10.8, 14.45, (-14, -7), -11, .8, .2); [trong(t, -7, 1) for t in (12.2, 13.07, 13.95)]
day(HB + .2, 19.6, (-14, -7, -2), -16, 1.2, .8); [trong(t, -13, 1) for t in (15.2, 16.6)]; [note(18.2 + i * .235, s, -14) for i, s in enumerate((0, 3, 7, 3))]
r = tron("out/sfx_noi.wav", [(A2 + "829cf9c82c.wav", G1, 0, None), (A2 + "a8f3f36a3e.wav", G2, 0, None), (A2 + "de6970aec7.wav", G3, 0, None)], [(0, 3.85, ir(1.5, ((.16, .3), (.31, .2)), 4200), .6), (3.85, 7.7, ir(.9, ((.12, .25),), 4500), .45), (7.7, 14.45, ir(1.1, ((.18, .2),), 4200), .4), (14.45, 24, ir(1.9, ((.2, .25),), 4000), .6)], [(HB, HB + .5, .5)], (HUC, TU, TH, BA))
print({n: (r(t - .06, .05), r(t)) for n, t in (("húc", HUC), ("tường", TU), ("tháp", TH), ("bánh", BA))})
