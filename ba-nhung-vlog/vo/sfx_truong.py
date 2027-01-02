# Tiếng cho đoạn thử sân trường (Shadow-Truong, 16 s) -> out/sfx_truong.wav
import os; os.environ["DAI"] = "16"
from tiengkit import *
def chim(t, f, g, pan, n=3):                                   # tiếng chim hót: vài nốt lướt nhanh lên xuống
    for i in range(n): d = .05 + .07 * rng.random(); x = np.arange(int(d * SR)) / SR; q = f * (1 + .22 * np.sin(np.pi * x / d) * (1 if rng.random() > .4 else -1)) * (1 + .1 * rng.random()); dat(t + i * (.1 + .05 * rng.random()), np.sin(2 * np.pi * np.cumsum(q * np.ones(len(x))) / SR) * np.sin(np.pi * x / d) ** 1.5 * .05, g, pan, "fx", .5)
def chuong(t, f, g, d=2.6, pan=0): x = np.arange(int(d * SR)) / SR; dat(t, (np.sin(2 * np.pi * f * x) + .5 * np.sin(2 * np.pi * f * 2.02 * x) * np.exp(-x * 2) + .35 * np.sin(2 * np.pi * f * 2.76 * x) * np.exp(-x * 4) + .2 * np.sin(2 * np.pi * f * 5.4 * x) * np.exp(-x * 9)) * np.exp(-x * 4 / d) * np.minimum(1, x / .004) * .12, g, pan, "fx", .7)
def nuoc(t0, t1, g0, g1, pan):                                 # nước đài phun: ồn trắng lọc, lăn tăn
    n = int((t1 - t0) * SR); x = np.arange(n) / SR; y = loc(rng.standard_normal(n), 900, 6500) * (.7 + .3 * np.interp(x, np.arange(0, t1 - t0 + .1, .05), rng.random(int((t1 - t0 + .1) / .05) + 1)[:len(np.arange(0, t1 - t0 + .1, .05))])) * .09 * db(np.linspace(g0, g1, n)); k = int(.3 * SR); y[:k] *= np.linspace(0, 1, k); y[-k:] *= np.linspace(1, 0, k); dat(t0, y, 0, pan, "nen", .2)
def la(t0, t1, g):                                             # lá xào xạc theo cơn gió 0.83 rad/s
    n = int((t1 - t0) * SR); x = np.arange(n) / SR + t0; y = loc(rng.standard_normal(n), 2200, 9000) * (.45 + .4 * np.sin(.83 * x) + .24 * np.sin(1.9 * x + 1.1)).clip(.08) * .07; k = int(.4 * SR); y[:k] *= np.linspace(0, 1, k); y[-k:] *= np.linspace(1, 0, k); dat(t0, y, g, 0, "nen", .15)
la(0, 16, 0); nen("damdong1", 0, 16, -22, 1.05, 2600, vao=1.2, ra=.8); nuoc(2.5, 9.8, -16, -6, .1); nuoc(9.8, 13, -6, -5, .5); nuoc(13, 16, -8, -9, -.3)
for t, f, p in ((.4, 3400, -.6), (1.3, 4200, .5), (2.4, 3000, -.2), (3.6, 3900, .7), (5.1, 3300, -.7), (6.4, 4400, .3), (9.1, 3600, -.4), (10.6, 4100, .6), (12.1, 3200, -.5), (13.4, 3800, .4), (15.1, 4300, -.3)): chim(t, f, -4, p, 3 + int(rng.integers(0, 3)))
chuong(1.0, 262, -13, 3.4, .2); chuong(2.7, 330, -15, 3.4, .2)
chan(.6, 7.4, .52, BU, -13, 0); chan(4.3, 7.3, .6, BU, -20, .5, .8); chan(9.9, 12.9, .57, BU, -20, -.6, .6)
for t in (4.6, 6.2, 10.9, 12.4): P(t, "cuoi" + str(rng.integers(1, 4)), -17, 1.2 * (rng.random() - .5), 1.05, .5, va=False, dai=1.2, ra=.4)
for i in range(22): dat(8.0 + .1 * rng.random() + .062 * i, loc(rng.standard_normal(int(.045 * SR)), 500, 3800) * np.hanning(int(.045 * SR)) * .22, -4 - .5 * i, .8 * (rng.random() - .5), "fx", .4)   # bồ câu vỗ cánh
for i in range(5): x = np.arange(int(.3 * SR)) / SR; dat(9.95 + .92 * i, loc(rng.standard_normal(len(x)), 1800, 6000) * np.sin(np.pi * x / .3) ** 2 * .10, -9, -.6 + .2 * i, "fx", .3)        # chổi quét
chan(13.2, 14.9, .19, CH, -8, -.9, .9); P(14.05, "ao1", -4, .1, 1.1, dai=.6); P(14.03, "gioroi1", -10, 0, 1.6, va=False, dai=.6, vao=.05, ra=.4)
for i, (t, st) in enumerate(((.2, 0), (.9, 4), (1.6, 7), (2.3, 12), (3.2, 11), (4.2, 7), (4.9, 4), (5.6, 9), (6.3, 12), (7.4, 14), (8.0, 16), (8.6, 19), (9.8, 12), (10.5, 9), (11.2, 7), (11.9, 4), (13.0, 7), (13.7, 12), (15.0, 16))): note(t, st, -13, .3 * (-1) ** i)
day(0, 16, (-12, -5, 0), -15, 1.2, 1.4)
r = tron("out/sfx_truong.wav", [], [(0, 16.5, ir(1.3, ((.09, .2),), 5200), .4)])
print([r(t, 1) for t in range(0, 16, 2)])
