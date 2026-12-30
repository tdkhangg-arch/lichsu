# Tiếng cho trọn trận "ZERO vs ROOK" (Shadow-Tran4), dựng như phim: kho tiếng riêng tieng/*.mp3 (nghe.py để soi), nhiều lớp mỗi cú đánh, vang theo từng không gian, trái phải theo hình, lặng trước cú lớn, nhạc trống và dây tự dựng từ nốt lẻ. -> out/sfx_tran4.wav
import glob, subprocess, sys, wave, numpy as np
from scipy.signal import butter, fftconvolve, sosfilt
SR = 44100; DAI = 97.66; N = int(DAI * SR) + SR * 4; rng = np.random.default_rng(23); db = lambda x: 10 ** (x / 20)
D = [("a", 0, 13.8, 13.8), ("b", -2.65, 14.88, 17.53), ("b", 14.88, 15.3, .94), ("b", 15.3, 17.5, 2.2), ("b", 17.5, 17.84, .76), ("b", 17.84, 33.06, 15.22), ("b", 33.06, 33.4, .78), ("b", 33.4, 34.05, 1.4), ("b", 34.05, 37.14, 3.09), ("b", 37.14, 37.32, .46), ("b", 37.32, 38.85, 1.53), ("x", 0, 5.55, 5.55), ("b", 41, 61.95, 20.95), ("l", 0, 2.02, 2.02), ("l", 2.02, 2.28, .5), ("l", 2.28, 2.44, .16), ("l", 2.44, 2.8, .72), ("b", 61.95, 72.01, 10.06)]
def m(k, s):
    T = 0
    for q, a, b, d in D:
        if q == k and a <= s < b: return T + (s - a) / (b - a) * d
        T += d
    raise ValueError((k, s))
b = lambda s: m("b", s); x = lambda s: m("x", s); l = lambda s: m("l", s)
def loc(y, lo=None, hi=None):
    if lo: y = sosfilt(butter(2, lo / (SR / 2), "high", output="sos"), y)
    if hi: y = sosfilt(butter(2, min(.99, hi / (SR / 2)), "low", output="sos"), y)
    return y
kho = {}
def lay(n):
    if n not in kho:
        y = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"tieng/{n}.mp3", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).astype(float); w = 2205; e = np.sqrt((y[:len(y) // w * w].reshape(-1, w) ** 2).mean(1)); e1 = np.sqrt((y[:len(y) // 220 * 220].reshape(-1, 220) ** 2).mean(1)); kho[n] = (y / e.max() * .25, np.argmax(e1 > .5 * e1.max()) * 220)
    return kho[n]
BUS = {k: np.zeros((N, 2)) for k in ("fx", "nen", "nhac", "vang")}
def dat(t, y, g=0, pan=0, bus="fx", v=.3, pan2=None):
    i = int(round(t * SR)); y = y * db(g)
    if i < 0: y = y[-i:]; i = 0
    n = min(len(y), N - i)
    if n <= 0: return
    p = np.linspace(pan, pan if pan2 is None else pan2, n); th = (np.clip(p, -1, 1) + 1) * np.pi / 4; s = np.stack([y[:n] * np.cos(th), y[:n] * np.sin(th)], 1) * 1.2; BUS[bus][i:i + n] += s; BUS["vang"][i:i + n] += s * v
def P(t, n, g=0, pan=0, p=1.0, v=.3, lo=None, hi=None, va=True, dai=None, tu=0, vao=.004, ra=.05, bus="fx", pan2=None):
    """đặt tiếng n sao cho điểm va rơi đúng t; g dB, p cao độ, v lượng vang"""
    y, o = lay(n); p *= 1 + .03 * (rng.random() - .5); y = y[int(tu * SR):]; o = max(0, o - int(tu * SR)); y = np.interp(np.arange(0, len(y) - 1, p), np.arange(len(y)), y); o = int(o / p)
    if va and o > .35 * SR: c = o - int(.35 * SR); y = y[c:]; o -= c
    if dai: y = y[:int(dai * SR)].copy()
    y = loc(y, lo, hi).copy(); k = min(len(y), int(vao * SR)); y[:k] *= np.linspace(0, 1, k); k = min(len(y), int(ra * SR)); y[-k:] *= np.linspace(1, 0, k); dat(t - (o / SR if va else 0), y, g, pan, bus, v, pan2)
def nen(n, t0, t1, g, p=1.0, hi=None, lo=None, vao=.6, ra=.6, bus="nen", v=.1):
    y, _ = lay(n); y = np.interp(np.arange(0, len(y) - 1, p), np.arange(len(y)), y); c = int(.5 * SR); y0 = y[:-c].copy(); r = np.linspace(0, 1, c); y0[:c] = y0[:c] * np.sqrt(r) + y[-c:] * np.sqrt(1 - r); L = int((t1 - t0) * SR); y = loc(np.tile(y0, L // len(y0) + 1)[:L], lo, hi); k = int(vao * SR); y[:k] *= np.linspace(0, 1, k); k = int(ra * SR); y[-k:] *= np.linspace(1, 0, k); dat(t0, y, g, 0, bus, v)
def tram(t, g=0, f=52, d=1.1): n = int(d * SR); tt = np.arange(n) / SR; fr = f * (.62 + .38 * np.exp(-tt * 5)); y = np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.minimum(1, tt / .004) * np.exp(-tt * 3.4 / d); dat(t, np.tanh(y * 1.6) * .34, g, 0, "fx", .05)
def buoc_le(n):                                            # tách từng bước chân
    y, _ = lay(n); e = np.sqrt((y[:len(y) // 441 * 441].reshape(-1, 441) ** 2).mean(1)); L = []; i = 0
    while i < len(e):
        if e[i] > .3 * e.max(): L.append(i); i += 18
        else: i += 1
    return [y[max(0, i * 441 - 300): i * 441 + int(.22 * SR)] * np.r_[np.ones(int(.12 * SR)), np.linspace(1, 0, 10 ** 6)][:len(y[max(0, i * 441 - 300): i * 441 + int(.22 * SR)])] for i in L]
CH, BU = buoc_le("chay1") + buoc_le("chay2"), buoc_le("buoc1") + buoc_le("buoc2"); BU = [z / (np.abs(z).max() + 1e-6) * .5 for z in BU]; CH = [z / (np.abs(z).max() + 1e-6) * .6 for z in CH]
def chan(t0, t1, nhip, L, g, pan=0, pan2=None):
    T = np.arange(t0, t1, nhip)
    for i, t in enumerate(T): dat(t + .012 * rng.random(), L[rng.integers(len(L))] * (.8 + .3 * rng.random()), g, pan + ((pan2 if pan2 is not None else pan) - pan) * i / max(1, len(T) - 1), "fx", .2)
def lon(t, L, tr=0, f=52, d=1.2, pan=0, v=.5):             # cú va lớn: nhiều lớp + nền trầm
    for n, g, p in L: P(t, n, g, pan, p, v)
    tram(t, tr, f, d)
LANG = []                                                   # khoảng lặng trước cú lớn
# ================= PHỐ =================
nen("luanen1", 0, b(17.48), -13); nen("gioroi2", 0, b(17.45), -27, .7, 900)
P(.05, "cuoi1", -13, .45, .97, va=False, v=.35); chan(.18, 2.35, .37, BU, -9, -.6, -.25); P(1.5, "cuoi2", -11, .4, .95, va=False, dai=1.1, ra=.3)
P(2.85, "ao3", -10, .3); P(3.3, "bungchay1", -4, .3, 1.1); P(3.35, "bungchay3", -9, .3, 1.4); P(3.15, "het4", -12, .3, .85)
chan(4.18, 4.95, .118, CH, -5, .5, .1); P(4.98, "het1", -8, .1); P(5.02, "vung2", -3, .1, 1.15); P(5.0, "ao1", -8, -.1); P(5.04, "bungchay2", -14, .1, 2.0, dai=.5)
P(5.4, "het3", -9, .05, 1.04); P(5.41, "vung4", -2, 0, 1.05); P(5.42, "ao2", -8, -.1); P(5.47, "soi2", -14, 0, dai=1.0)
P(5.84, "vung1", -1, 0, .8); P(5.86, "het2", -8, .05, .97); P(5.74, "ao3", -9, -.1); P(6.22, "batnhay3", -5, -.1); P(6.45, "ao1", -8, 0, .8); P(6.95, "tiepdat2", -3, -.15); P(6.95, "dapdat3", -9, -.15, 1.1); P(7.05, "soi1", -16, -.1, dai=1.2)
P(7.32, "ao2", -9, .1); P(7.75, "runso2", -8, .1, 1.1, va=False, dai=.55); P(8.06, "ao3", -8, -.1, .9); P(8.16, "vung3", -8, -.1, .7)
LANG.append((8.2, 8.315)); lon(8.32, [("da2", 3, 1), ("dam4", 0, .82), ("da3", -1, .9), ("roi2", -9, .8), ("dapdat2", -6, .8)], 3, 55, 1.5); P(8.37, "hu4", -5, .1); P(8.42, "gioroi1", -5, .1, 1.35, tu=1.2, dai=1.6, vao=.02, ra=.4, pan2=.8, va=False); P(8.5, "thet2", -12, .1, 1.08, va=False, dai=1.4, ra=.5, pan2=.6, v=.7)
for i, (t, n) in enumerate(((8.54, "tuong2"), (9.03, "tuong3"), (9.52, "tuong4"))): q = -.5 + .5 * i; P(t, n, 0, q, .94 + .05 * i, .45); P(t, "dapdat1", -7, q, .8); P(t + .03, "kinh" + str(1 + i % 2), -10, q, .9 + .12 * i, .5); P(t + .25, "soi" + str(1 + i), -13, q, dai=1.6); tram(t, -4, 60 - 6 * i, .7)
lon(9.95, [("dapdat4", 1, .85), ("dapdat1", -1, .7), ("da1", -2, 1)], 0, 48, 1.3, .3); P(10.07, "vung1", -8, .35, .9); P(10.19, "dapdat2", -4, .4); P(10.2, "cay1", -2, .3, .9, va=False, tu=.35, dai=1.5, ra=.5, pan2=.65); P(10.2, "cay2", -6, .3, .75, va=False, dai=1.4, ra=.5, pan2=.6); P(10.22, "hu1", -9, .4); P(10.5, "soi3", -11, .4); P(11.3, "hu2", -11, .5, .88); P(11.35, "soi2", -13, .5)
P(11.5, "sapnha1", -3, -.6, .9, .6, hi=5000, va=False); P(12.05, "sapnha2", -5, -.3, .82, .6, hi=3500, va=False); P(11.6, "kinh2", -17, -.5, .8, .6); tram(11.7, -7, 40, 2)
P(12.27, "batnhay2", -2, -.5, .95); P(12.4, "gioroi1", -8, -.5, 1.2, tu=1.4, dai=.6, vao=.1, ra=.12, pan2=0, va=False); lon(12.98, [("tiepdat1", -1, .95), ("dapdat3", -1, .85)], -3, 50, .9, -.05); P(13.05, "soi1", -12, 0, dai=1.6)
P(12.75, "hu3", -12, .4, .85); P(13.12, "bungchay3", -3, .35, 1.05); P(13.3, "het3", -8, .35, .84, .5); nen("bungchay1", 13.3, b(-1.4), -14, .9, bus="fx", vao=.2, ra=.3)
P(b(-2.4), "batnhay1", -5, .1, pan2=.6); P(b(-2.38), "bungchay1", -3, .2, pan2=.7); P(b(-2.3), "gioroi1", -9, .1, 1.2, tu=1.3, dai=.7, vao=.05, ra=.3, pan2=.8, va=False); P(b(-1.48), "het2", -7, .5, .86, .6); P(b(-1.46), "bungchay2", -1, .5, .85); tram(b(-1.46), -4, 50, 1.4)
for i in range(9): P(b(-1.3 + .14 * i), "bungchay" + str(1 + i % 3), -9 - i * .4, .2 + .7 * rng.random(), 1.1 + .6 * rng.random(), dai=1.0)
P(b(-.9), "gamgu1", -7, .5, .95, va=False, vao=.4, ra=.8); P(b(.3), "cuoi3", -12, .6, .96, .5, va=False); P(b(1.5), "gamgu2", -15, .6, .85, va=False, vao=.5, ra=1); P(b(3.0), "gamgu1", -18, .6, .8, va=False, vao=.5, ra=1, hi=1500)
P(b(3.75), "ao1", -9, 0); P(b(4.3), "ao2", -9, 0, .8); LANG.append((b(4.4), b(4.57))); lon(b(4.58), [("dapdat3", -2, .7), ("taiko1", 2, .8), ("bongluot2", -7, .5)], 2, 44, 2.2); P(b(4.7), "muc1", -3, 0, .85, va=False, vao=.2, ra=.8); P(b(7.2), "muc2", -5, 0, .9, va=False, vao=.4, ra=.8); P(b(5.2), "bongluot1", -9, 0, .45, .8)
P(b(7.1), "bongluot3", -4, -.3, .6, .7); P(b(7.15), "taiko3", -5, -.3, .9)
for i in range(12): P(b(8.0 + 1.55 * i / 12), "bongluot" + str(1 + i % 3), -12 + i * .35, -.8 + 1.6 * rng.random(), .55 + .35 * rng.random(), .6)
P(b(8.75), "runso2", -9, .5, 1.12, va=False, dai=.7); lon(b(9.9), [("kentram1", -12, .8), ("taiko4", -6, .9)], -7, 42, 1.8); P(b(10.3), "gamgu2", -13, .5, 1.1, va=False, dai=2.6, ra=.6); P(b(11.7), "het4", -13, .5, .84)
P(b(13.15), "het3", -8, .4, .9); P(b(13.5), "choxong1", -3, .7, 1, va=False, tu=.6, vao=.1, ra=.4, pan2=.1); P(b(14.0), "choxong2", -6, .6, .88, va=False, tu=.4, dai=1.8, ra=.4, pan2=0)
for i in range(10): P(b(14.2 + .42 * i / 10), "thoi" + str(1 + i % 2), -17, -.7 + 1.4 * rng.random(), .5 + .3 * rng.random(), .5, lo=200)
P(b(14.4), "bongluot2", -12, 0, .5, .8); P(b(14.72), "ao3", -8, 0, .85)
# ================= BAY LÊN, ROOK TƯỞNG THẮNG, CHÓ ĐUỔI THEO =================
lon(b(14.88), [("batnhay1", -5, .85), ("dapdat4", -10, .9)], -8, 52, 1.0); P(b(14.9), "gioroi1", -7, 0, .92, .3, tu=.7, dai=1.4, vao=.15, ra=.35, va=False); P(b(15.02), "soi1", -14, .1, dai=1.0)
P(b(16.85), "cuoi3", -15, .3, 1.0, .5, va=False, dai=.8, ra=.3); P(b(17.12), "choxong1", -4, .5, .95, va=False, tu=.6, dai=1.0, vao=.05, ra=.3, pan2=-.1); P(b(17.15), "gioroi1", -10, .3, 1.1, tu=1.2, dai=.6, vao=.1, ra=.2, va=False)
lon(b(17.84), [("tiepdat4", 0, .9), ("sannut1", -8, 1.3)], -5, 56, .7); P(b(17.9), "soi3", -17, .1, dai=1.2, lo=2000)
nen("gioroi2", b(17.5), b(33.3), -19, .8, 1200); nen("luanen1", b(18.4), b(33.4), -23, .8, 700)
for i in range(9): P(b(18.75 + .75 * i / 9), "dapdat" + str(1 + i % 4), -14, .3 + .6 * rng.random(), 1.3 + .3 * rng.random(), .4, dai=.5)
P(b(18.6), "choxong2", -8, .7, .9, va=False, tu=.4, dai=1.4, ra=.4, pan2=.3); P(b(19.2), "gamgu2", -7, .6, 1.0, va=False, dai=1.2, vao=.2, ra=.4); P(b(20.2), "het3", -9, .5, .9); P(b(20.4), "choxong1", -5, .7, 1.05, va=False, tu=.6, dai=1.6, vao=.1, ra=.5, pan2=-.2); P(b(21.3), "ao3", -9, 0, 1.1); LANG.append((b(22.08), b(22.19)))
def xach(s, g, pan): P(b(s), "ao" + str(rng.integers(1, 4)), -5 + g, pan, 1.1); P(b(s) + .01, "dam3", -10 + g, pan, 1.5, lo=150); P(b(s) + .06, "bongluot" + str(rng.integers(1, 4)), -12 + g, pan, 1.0, .5); P(b(s) + .12, "choren" + str(rng.integers(1, 5)), -6 + g, pan, .82 + .4 * rng.random(), .35)
xach(22.2, 4, .2); tram(b(22.2), -4, 60, .6); xach(22.95, 1, .5); xach(23.55, 1, -.4); xach(24.15, 1, .1)
for i in range(11): xach(22.9 + 1.8 * i / 11, -7, -.9 + 1.8 * rng.random())
for i in range(12): P(b(25.72 + .5 * i / 12), "thoi" + str(1 + i % 2), -9, -.8 + 1.6 * rng.random(), .55 + .3 * rng.random(), .5, lo=200)
P(b(27.35), "cauluaden2", -5, 0, 1.3, va=True, dai=1.6, ra=.3); lon(b(27.4), [("bungchay3", 1, .7), ("no3", -4, .85)], 1, 42, 2.0); P(b(26.7), "het4", -10, .5, .82); P(b(27.5), "het2", -9, .4, .82, .6)
P(b(28.0), "canh1", -2, -.2, .85, .4, va=False, vao=.2, ra=.5); nen("bungchay1", b(27.8), b(33.2), -13, .7, 2500, bus="fx"); P(b(31.05), "phuong1", -3, -.1, .85, .8); P(b(31.08), "phuong2", -6, .1, .7, .8); tram(b(31.05), -4, 45, 1.6); P(b(31.2), "cuoi3", -14, .5, .94, .5, va=False); P(b(32.2), "het3", -9, .5, .88, .6)
P(b(33.0), "cauluaden1", 1, -.2, 1.05, .4, dai=2.6, pan2=0); P(b(32.4), "phuong2", -4, -.3, .9, .7)
LANG.append((b(33.075), b(33.118))); lon(b(33.12), [("maisap1", 1, .95), ("no2", 0, .95), ("dapdat1", -4, .75)], 3, 48, 1.6); P(b(33.2), "soi2", -10, .3); P(b(33.41), "maisap2", 0, .1, .9, .8); P(b(33.45), "gioroi1", -4, 0, 1.0, tu=1.4, dai=1.1, vao=.1, ra=.15, va=False); P(b(33.6), "soi1", -9, -.3, .9, .7)
lon(b(34.05), [("tiepdat1", 1, .85), ("dapdat4", 0, .85)], -1, 52, 1.0, v=.8); P(b(34.1), "soi3", -10, 0, 1, .7); P(b(34.17), "kinh1", 0, .1, .9, .9); P(b(34.22), "kinh2", -2, -.1, .78, .9); P(b(34.3), "phuong2", -4, .05, .78, 1.0)
nen("cauluaden1", b(34.4), b(37.3), -7, .8, bus="fx", vao=1.5, ra=.05); P(b(37.25), "cauluaden2", 2, 0, 1.0, .5, va=True, dai=1.9, ra=.05); P(b(35.35), "namtay1", 2, 0, 1, .05, va=False); P(b(35.9), "namtay2", 3, 0, .9, .05, va=False); P(b(36.1), "canh1", -5, .2, 1.05, .5, va=False, dai=1.2)
chan(b(36.24), b(37.06), .118, CH, -3, -.4, 0); P(b(37.12), "vung1", 0, -.1, .7); P(b(37.2), "ao2", -6, 0, .8); LANG.append((b(37.27), b(37.395)))
lon(b(37.4), [("dam4", 4, .85), ("dam2", 2, .7), ("da3", 3, 1), ("roi1", -7, .7)], 3, 60, .6); LANG.append((b(37.5), b(37.545)))
lon(b(37.55), [("no1", 5, .9), ("no2", 3, 1.1), ("bungchay3", 1, .6), ("maisap2", -5, .7)], 5, 40, 2.8, v=.9); P(b(37.65), "phuong1", -9, .1, .6, 1.0); P(b(37.6), "hu4", -8, .3, 1, .8)
nen("luanen1", b(37.9), x(1.5), -10, 1.0, bus="fx", vao=.3); P(b(38.3), "soi1", -13, .3, 1, .8)
# ================= GIÁNG XUYÊN ĐẤT =================
P(x(.46), "batnhay2", -1, -.1, .9, .6); P(x(.5), "gioroi1", -8, 0, 1.3, tu=1.4, dai=.5, vao=.1, ra=.15, va=False); P(x(.72), "runso2", -6, .15, 1.2, .5, va=False, dai=.4); P(x(.9), "ao1", -6, 0, .8); P(x(1.08), "vung2", 1, 0, .62); LANG.append((x(1.1), x(1.195)))
lon(x(1.2), [("da2", 4, .9), ("dam2", 3, .75), ("dam4", 2, .7), ("roi3", -5, .7)], 4, 58, .9, v=.8); P(x(1.24), "hu1", -4, .1, 1, .7)
lon(x(1.33), [("dapdat1", 3, .75), ("cot3", 0, .7), ("no3", 1, .9), ("sannut2", -2, 1.2)], 3, 40, 1.8, v=.9); P(x(1.45), "cot1", -5, -.2, .75, .8, dai=1.6); nen("gioroi1", x(1.45), x(4.1), -6, 1.05, bus="fx", vao=.25, ra=.1, v=.5); nen("gioroi1", x(1.6), x(4.1), -12, .5, bus="fx", vao=.5, ra=.1)
P(x(1.85), "thet1", -6, .05, 1.0, .9, va=False, dai=2.2, ra=.6); P(x(3.05), "thet3", -9, 0, .96, 1.0, va=False, dai=1.1, ra=.3)
TY = [1.45 + 2.6 * (y / 8800) ** .8 for y in (700, 1900, 3100, 4300, 6400, 8800)]
for i, t in enumerate(TY): P(x(t), "xuyendat" + str(1 + i % 4), 3, 0, .85, .6); P(x(t), "dapdat" + str(1 + i % 4), 0, 0, .72 + .05 * i, .6); P(x(t) + .03, "tuong" + str(1 + (i + 1) % 4), -5, 0, .8, .5, dai=.8, ra=.3); tram(x(t), -2, 62 - 4 * i, .5)
P(x(TY[0]) + .14, "thungruou1", 0, -.3, 1, .5); P(x(TY[1]) - .02, "thungruou2", 0, .3, .9, .5); P(x(TY[0]) + .2, "kinh1", -9, .3, 1.1, .5); P(x(TY[3]) + .15, "kinh2", -5, .2, 1.45, .8); P(x(TY[3]) + .32, "kinh1", -8, -.3, 1.6, .8); P(x(TY[4]) + .1, "bungchay3", -1, 0, .8, .5)
lon(x(4.05), [("cot2", 1, .7), ("maisap1", -3, .7), ("no3", 0, 1.1)], 0, 46, 1.0, v=.9); LANG.append((x(4.42), x(4.495))); lon(x(4.5), [("dapdat4", 5, .7), ("da1", 3, .95), ("dapdat2", 3, .6), ("no1", 1, 1.2)], 5, 40, 2.2, .2, v=.9); P(x(4.56), "hu3", -5, .2, .92, .7); P(x(4.7), "soi3", -7, .2, .85, .7); P(x(4.75), "sannut2", -4, .1, .9, .6)
P(x(5.05), "gioroi1", -8, -.3, 1.2, tu=1.3, dai=.55, vao=.15, ra=.1, va=False); lon(b(41.0), [("tiepdat2", 1, .85), ("dapdat3", -1, .8)], -2, 50, 1.0, -.2, v=.7); P(b(41.1), "soi2", -12, -.2, 1, .7)
# ================= HANG DUNG NHAM =================
nen("dungnham1", x(4.05), l(.2), -14, .9); nen("hangtinh1", b(41), l(.05), -17); P(x(.2), "chayao1", -14, -.1, va=False); P(b(41.2), "chayao1", -9, -.2, va=False, dai=1.6, ra=.5)
P(b(43.4), "hu2", -14, .2, .8, .5); P(b(45.2), "hu3", -15, .2, .78, .5); P(b(45.4), "ao3", -13, .2, .8); P(b(48.25), "bung1", -2, .15, 1.05, .35); P(b(48.27), "thoi2", -15, .15, 1.6, .3, dai=.4); chan(b(48.95), b(52.45), .53, BU, -10, -.4, 0); P(b(50.7), "bung2", -4, .15, 1.0, .35); P(b(51.7), "bungchay1", -17, .1, 2.6, .2, dai=.5); P(b(51.8), "chayao1", -19, .1, 1.5, .1, va=False, dai=2.4, ra=.4, lo=300)
P(b(54.42), "thoi1", -4, 0, 1.1, .15); P(b(55.2), "runso2", -11, .2, 1.05, .3, va=False, dai=1.6, ra=.4); P(b(58.5), "runso1", -9, .1, 1.05, .25, va=False, dai=3.0, ra=.3); chan(b(59.35), b(59.8), .3, BU, -9, -.2)
P(b(59.75), "ao1", -12, -.1, .9); LANG.append((b(61.4), b(61.695))); lon(b(61.7), [("roi1", 4, .95), ("roi3", 2, .6), ("da2", 4, 1), ("dam4", 0, .8)], 5, 56, 1.4, v=.9)
P(b(61.76), "gioroi1", 0, 0, 1.4, .5, tu=1.3, dai=1.6, vao=.03, ra=.2, va=False); P(l(.05), "thet2", -8, 0, 1.12, 1.0, va=False, dai=1.5, ra=.5)
for i, s in enumerate((.12, .34, .55, .75, .93)): P(l(s), "vung" + str(1 + i % 4), 0, (-1) ** i * .5, .6, .6); P(l(s), "xuyendat" + str(1 + i % 4), -7, 0, 1.2, .5, dai=.4)
P(l(1.27), "gioroi1", -5, 0, 1.25, .5, tu=1.3, dai=.6, vao=.03, ra=.2, va=False); P(l(1.3), "dapdat2", -5, 0, .9, .8); P(l(1.3), "soi1", -11, 0, 1, .7); P(l(1.75), "runso2", -8, .2, 1.15, .6, va=False, dai=.45); P(l(1.98), "namtay1", 1, -.1, 1.1, .05, va=False, dai=.3); P(l(2.22), "vung1", -2, -.1, .75); LANG.append((l(2.25), l(2.345)))
lon(l(2.35), [("dam4", 4, .85), ("dam2", 2, .75), ("da2", 3, 1), ("roi1", -6, .7)], 4, 56, 1.3, .05, v=.9); P(l(2.4), "gioroi1", -3, .1, 1.35, .5, tu=1.3, dai=1.0, vao=.03, ra=.3, pan2=.6, va=False); P(l(2.42), "hu4", -6, .2, .95, .8)
# ================= TRỞ LẠI SẢNH =================
for i, s in enumerate((62.2, 62.65, 63.1)): q = .2 + .15 * i; P(b(s), "cot" + str(1 + i), 1, q, .82 + .06 * i, .7); P(b(s), "dam" + str(2 + i), -1, q, .8, .5); P(b(s), "dapdat" + str(1 + i), -4, q, .85, .6); tram(b(s), -2, 60 - 5 * i, .7); P(b(s) + .5, "dapdat" + str(4 - i), -7, q, .65, .8)
lon(b(63.6), [("co1", 2, .85), ("co2", 0, .75), ("da3", 0, .9)], 0, 50, 1.2, .4, v=.8); P(b(63.65), "hu2", -8, .4, .9, .8); P(b(64.0), "soi1", -12, .4, .9, .8); P(b(64.6), "damdong2", -7, 0, 1.0, .9, va=False); lon(b(65.82), [("tiepdat1", 0, .9), ("dapdat3", -3, .85)], -4, 50, .9, v=.7); P(b(65.9), "soi3", -14, 0, dai=1.2)
P(b(67.5), "taiko1", 2, 0, .85, .8); tram(b(67.5), -3, 46, 1.4); P(b(67.2), "ao2", -10, 0, 1.1); P(b(67.85), "bung3", -16, 0, 1.5, .3)
for i in range(9): P(b(68.75 + .8 * i / 9), "bongluot" + str(1 + i % 3), -12, -.8 + 1.6 * i / 9, .5 + .2 * rng.random(), .9)
# ================= năng lượng tụ và gió rít theo tay chân =================
for s, d, g in ((8.32, .42, -15), (b(37.36), 1.3, -13), (b(61.7), .9, -17), (x(1.2), .5, -14), (l(2.33), .8, -13)): P(s - d, "gioroi1", g, 0, 1.75, .4, tu=1.0, dai=d, vao=d * .85, ra=.02, va=False, lo=500)
for s, q in ((5.04, .1), (5.43, .05), (5.88, .05)): P(s - .3, "bungchay3", -15, q, 1.5, va=False, dai=.45, vao=.2, ra=.15)
# ================= NHẠC: trống lớn, dây kéo giật, kèn trầm =================
def note(t, st, g, p0=0): P(t, "keo" + str(rng.integers(1, 5)), g, p0, 2 ** (st / 12), .5, bus="nhac", va=False, dai=.42, ra=.16)
def trong(t, g, n=None): P(t, "taiko" + str(n or rng.integers(1, 5)), g, .25 * (rng.random() - .5), .9 + .15 * rng.random(), .5, bus="nhac")
def dap(t0, t1, bpm, goc, g, day=False):                    # nhịp 3+3+2, mỗi ô nhịp đổi cách chơi cho khỏi lặp
    u = 60 / bpm / 2; k = 0; t = t0; MAU = [(0, 0, 3, 0, 0, 5, 3, 0), (0, 0, 3, 0, 7, 5, 3, 2), (0, 0, 3, 0, 0, 8, 7, 3), (0, 3, 5, 0, 7, 5, 2, 0)]
    while t < t1 - .05:
        o, i = divmod(k, 8); w = g + 5 * min(1, (t - t0) / (t1 - t0))
        if i in (0, 3, 6): trong(t, w - 1)
        elif day and rng.random() > .35: trong(t, w - 9)
        acc = 0 if i in (0, 3, 6) else -5; note(t, goc - 12 + MAU[o % 4][i], w - 5 + acc, -.3); note(t, goc + MAU[o % 4][i], w - 9 + acc, .3)
        t += u; k += 1
def day(t0, t1, st, g, vao=1.2, ra=1.0):
    y, _ = lay("daytram1")
    for s, gg in zip(st, (0, -3, -5, -6)): nen("daytram1", t0, t1, g + gg, 2 ** (s / 12), 2600, vao=min(vao, (t1 - t0) / 2), ra=min(ra, (t1 - t0) / 2), bus="nhac", v=.5)
def ken(t, st, g): P(t, "kentram" + str(rng.integers(1, 4)), g, 0, 2 ** (st / 12), .6, bus="nhac", va=False)
day(0, 3.2, (-12, -5), -11); [trong(t, -9) for t in (.35, 1.25, 2.15)]; dap(3.35, 8.15, 138, 0, -9); ken(8.45, -12, -9); day(9.9, 13.6, (-12, -11, -5), -11); trong(11.4, -6); trong(12.98, -4)
dap(b(-1.48), b(1.4), 126, -2, -10); day(b(1.4), b(4.55), (-14, -7), -14); [trong(b(s), -12, 1) for s in (2.0, 2.25, 3.2, 3.45, 4.1, 4.3)]; day(b(4.6), b(9.9), (-12, -5, -1, 2), -11, 2); ken(b(9.95), -14, -7); dap(b(10.0), b(13.0), 104, -2, -12); dap(b(13.1), b(14.86), 150, 0, -7, True); ken(b(14.88), -10, -8)
ken(b(17.86), -12, -9); day(b(18.0), b(22.1), (-12, -11, -5), -13); [trong(b(s), -11, 1) for s in (18.8, 19.05, 19.8, 20.05)]; dap(b(20.4), b(21.9), 140, -2, -10)
for i, s in enumerate((0, 7, 3, 7, 0, 8, 7, 3, 0, 7, 3, 10, 7, 5)): note(b(22.45) + i * .235, s, -11, .4 * (-1) ** i)   # đoạn hài: dây nhón
day(b(25.6), b(27.35), (-14, -8), -13); dap(b(27.4), b(33.05), 116, -4, -7, True); [ken(b(s), k, -7) for s, k in ((27.4, -16), (29.5, -14), (31.05, -11))]; day(b(34.2), b(37.2), (-16, -9, -3, 3), -10, 2.6, .05)
dap(x(1.5), x(4.0), 168, -2, -7, True); ken(x(4.52), -16, -6); day(b(43.0), b(48.0), (-12,), -23, 2, 2); day(b(56.8), b(61.35), (-13, -12, -6), -15, 3, .1); [trong(b(s), -13 + i * .8, 1) for i, s in enumerate((57.6, 57.85, 58.7, 58.95, 59.7, 59.95, 60.5, 60.75, 61.15))]
dap(l(0), l(1.7), 160, 0, -8, True); dap(l(2.4), b(63.5), 160, 0, -8, True); ken(b(63.62), -9, -6); day(b(65.2), b(68.4), (-12, -5), -15); ken(b(67.5), -12, -9); day(b(68.6), DAI + 1, (-12, -5, -1, 4), -10, .8, 1.4); trong(b(68.7), -4); trong(b(69.55), -3); trong(b(70.4), -1)
# ================= không gian vang =================
def ir(d, tre=(), hi=6000, t0=.012): n = int(d * SR); t = np.arange(n) / SR; z = np.stack([loc(np.random.default_rng(5 + c).standard_normal(n), 120, hi) * np.exp(-6.9 * t / d) * np.minimum(1, t / t0) for c in (0, 1)], 1); z /= np.sqrt((z ** 2).sum(0)); [z.__setitem__((int(s * SR) + c * 260, c), z[int(s * SR) + c * 260, c] + a) for s, a in tre for c in (0, 1)]; return z
KG = [(0, b(17.5), ir(.9, ((.09, .35), (.19, .22)), 5000), .55), (b(17.5), b(33.4), ir(1.5, ((.24, .16),), 3200), .4), (b(33.4), x(1.76), ir(3.2, (), 5200), .62), (x(1.76), x(4.05), ir(1.7, ((.045, .4), (.09, .3)), 2600), .7), (x(4.05), l(0), ir(2.7, (), 3000), .55), (l(0), l(1.25), ir(1.7, ((.045, .4),), 2600), .7), (l(1.25), N / SR, ir(3.2, (), 5200), .62)]
wet = np.zeros((N, 2)); T = np.arange(N) / SR
for t0, t1, z, g in KG:
    w = np.clip((T - t0) / .03 + (t0 <= 0), 0, 1) * np.clip((t1 - T) / .03, 0, 1); i0, i1 = max(0, int((t0 - .1) * SR)), min(N, int((t1 + .1) * SR)); s = BUS["vang"][i0:i1] * w[i0:i1, None]
    for c in (0, 1): y = fftconvolve(s[:, c], z[:, c])[:N - i0]; wet[i0:i0 + len(y), c] += y * g
# ================= giọng =================
VO = [(86, .4, 0, None), (87, b(-1.2), 0, 3.05), (88, b(1.7), 0, 1.12), (88, b(3.0), 1.2, 2.55), (88, b(5.0), 2.88, 4.98), (88, b(7.05), 5.28, None), (89, b(9.3), 0, None), ("x", b(14.22), .5, 1.75), ("r", b(15.5), 0, None), (90, b(22.35), 0, None), (91, b(26.6), 0, None), ("x", b(31.5), 1.99, 4.4), ("x", b(34.75), 5.03, 6.05), ("x", b(36.35), 6.53, 7.4), ("x", b(37.95), 7.8, 10.05), ("x", b(41.35), 10.48, None), (93, b(43.8), 0, None), ("k", b(56.98), .2, None), (95, b(59.3), 0, 2.06), (95, b(61.97), 2.24, 6.36), (95, b(67.45), 6.56, 7.3), (95, b(68.75), 7.6, None)]
vo = np.zeros(N)
for n, t0, a, z in VO:
    y = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", "out/vo_rook2.mp3" if n == "x" else "giong/rook-bo-chay.mp3" if n == "r" else "giong/094-ke.mp3" if n == "k" else f"../../whatif/01-shadow/build/audio/{n:03d}.wav", *(["-af", "atempo=1.06"] if n == "x" and a == 7.8 else []), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).astype(float); q = 1.06 if n == "x" and a == 7.8 else 1; y = y[int(a / q * SR): int(z / q * SR) if z else None].copy(); y *= .13 / np.sqrt((y[np.abs(y) > .04 * np.abs(y).max()] ** 2).mean()); k = int(.015 * SR); y[:k] *= np.linspace(0, 1, k); y[-k:] *= np.linspace(1, 0, k); i = int(t0 * SR); c = min(len(y), N - i); vo[i:i + c] += y[:c]
w = int(.02 * SR); en = np.sqrt(np.add.reduceat(vo ** 2, np.arange(0, N, w)) / w); sp = np.convolve((en > .01).astype(float), np.ones(16) / 16, "same"); noi = np.interp(np.arange(N), np.arange(len(sp)) * w, np.minimum(1, sp * 1.8))
# ================= trộn =================
lang = np.ones(N)
for t0, t1, k in ((b(9.3), b(12.6), .3), (b(36.35), b(37.25), .25), (b(37.92), b(38.8), .5), (x(0), x(1.05), .5), (x(1.8), x(4.0), .4), (b(67.4), b(68.3), .5)): lang *= 1 - k * np.clip((T - t0) / .06, 0, 1) * np.clip((t1 - T) / .1, 0, 1)
for t0, t1 in LANG: lang *= 1 - .96 * np.clip((T - t0) / .03, 0, 1) * np.clip((t1 - T) / .004, 0, 1)
e = np.sqrt(np.convolve((BUS["fx"] ** 2).sum(1), np.ones(2205) / 2205, "same")); ep = np.maximum.accumulate(e[::1]) if False else e; k = np.exp(-1 / (.25 * SR / 64)); de = ep[::64].copy()
for i in range(1, len(de)): de[i] = max(de[i], de[i - 1] * k)
ne = 1 - .6 * np.clip((np.interp(np.arange(N), np.arange(len(de)) * 64, de) - .16) / .4, 0, 1)
fx = BUS["fx"] * (1 - .7 * noi)[:, None] + wet * (1 - .72 * noi)[:, None] + BUS["nen"] * (1 - .5 * noi)[:, None] + BUS["nhac"] * .62 * ne[:, None] * (1 - .55 * noi)[:, None]
fx *= lang[:, None]; vv = loc(vo, 75); vr = np.stack([fftconvolve(vv, ir(.35, (), 4000)[:, c])[:N] for c in (0, 1)], 1) * .06; out = fx * 1.0 + vv[:, None] * 1.25 + vr
out = out[:int(DAI * SR)]; k = int(.7 * SR); out[-k:] *= np.linspace(1, 0, k)[:, None]; out = np.tanh(out * 1.35) / np.tanh(1.35) if False else np.where(np.abs(out) < .6, out, np.sign(out) * (.6 + .38 * np.tanh((np.abs(out) - .6) / .38))); out /= np.abs(out).max() / .97
with wave.open("out/sfx_tran4.wav", "wb") as q: q.setnchannels(2); q.setsampwidth(2); q.setframerate(SR); q.writeframes((out * 32767).astype(np.int16).tobytes())
f1 = fx.mean(1); print("giọng trên nền (dB):", [round(20 * np.log10(np.sqrt((vo[int(t * SR):int((t + 1.0) * SR)] ** 2).mean()) * 1.25 / (np.sqrt((f1[int(t * SR):int((t + 1.0) * SR)] ** 2).mean()) + 1e-9)), 1) for _, t, _, _ in VO])
r = lambda t, d=.25: round(20 * np.log10(np.sqrt((out[int(t * SR):int((t + d) * SR)] ** 2).mean()) + 1e-9), 1); print("cú lớn (dBFS):", {n: (r(t - .07, .06), r(t)) for n, t in (("đá", 8.32), ("tường", 9.03), ("mái", b(33.12)), ("đấm", b(37.4)), ("nổ", b(37.55)), ("giáng", x(1.2)), ("hang", x(4.5)), ("búng", b(61.7)), ("đấm trên không", l(2.35)))})
