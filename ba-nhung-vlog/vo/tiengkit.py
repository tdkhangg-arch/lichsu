# Bộ đồ nghề tiếng dùng chung (tách từ sfx_tran4.py). Đặt biến môi trường DAI (giây) trước khi import; cuối tệp gọi tron(...).
import os, subprocess, wave, numpy as np
from scipy.signal import butter, fftconvolve, sosfilt
SR = 44100; DAI = float(os.environ["DAI"]); N = int(DAI * SR) + SR * 4; rng = np.random.default_rng(23); db = lambda x: 10 ** (x / 20); T = np.arange(N) / SR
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
def ir(d, tre=(), hi=6000, t0=.012): n = int(d * SR); t = np.arange(n) / SR; z = np.stack([loc(np.random.default_rng(5 + c).standard_normal(n), 120, hi) * np.exp(-6.9 * t / d) * np.minimum(1, t / t0) for c in (0, 1)], 1); z /= np.sqrt((z ** 2).sum(0)); [z.__setitem__((int(s * SR) + c * 260, c), z[int(s * SR) + c * 260, c] + a) for s, a in tre for c in (0, 1)]; return z
def tron(ra, VO, KG, vat=(), nhan=()):
    """VO: [(tệp, t đặt, cắt từ, cắt tới)]; KG: [(t0, t1, ir, mức)]; vat: [(t0, t1, bớt)]; nhan: các cú lớn được phép át giọng trong chớp mắt"""
    wet = np.zeros((N, 2))
    for t0, t1, z, g in KG:
        w = np.clip((T - t0) / .03 + (t0 <= 0), 0, 1) * np.clip((t1 - T) / .03, 0, 1); i0, i1 = max(0, int((t0 - .1) * SR)), min(N, int((t1 + .1) * SR)); s = BUS["vang"][i0:i1] * w[i0:i1, None]
        for c in (0, 1): y = fftconvolve(s[:, c], z[:, c])[:N - i0]; wet[i0:i0 + len(y), c] += y * g
    vo = np.zeros(N)
    for f, t0, a, z in VO:
        y = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).astype(float); y = y[int(a * SR): int(z * SR) if z else None].copy(); y *= .13 / np.sqrt((y[np.abs(y) > .04 * np.abs(y).max()] ** 2).mean()); k = int(.015 * SR); y[:k] *= np.linspace(0, 1, k); y[-k:] *= np.linspace(1, 0, k); i = int(t0 * SR); c = min(len(y), N - i); vo[i:i + c] += y[:c]
    w = int(.02 * SR); en = np.sqrt(np.add.reduceat(vo ** 2, np.arange(0, N, w)) / w); sp = np.convolve((en > .01).astype(float), np.ones(16) / 16, "same"); noi = np.interp(np.arange(N), np.arange(len(sp)) * w, np.minimum(1, sp * 1.8)); lang = np.ones(N)
    for t in nhan: noi = noi * (1 - .85 * np.clip((T - t + .01) / .01, 0, 1) * np.exp(-np.maximum(0, T - t) / .16))
    for t0, t1, k in vat: lang *= 1 - k * np.clip((T - t0) / .06, 0, 1) * np.clip((t1 - T) / .1, 0, 1)
    for t0, t1 in LANG: lang *= 1 - .96 * np.clip((T - t0) / .03, 0, 1) * np.clip((t1 - T) / .004, 0, 1)
    e = np.sqrt(np.convolve((BUS["fx"] ** 2).sum(1), np.ones(2205) / 2205, "same")); k = np.exp(-1 / (.25 * SR / 64)); de = e[::64].copy()
    for i in range(1, len(de)): de[i] = max(de[i], de[i - 1] * k)
    ne = 1 - .6 * np.clip((np.interp(np.arange(N), np.arange(len(de)) * 64, de) - .16) / .4, 0, 1)
    fx = BUS["fx"] * (1 - .7 * noi)[:, None] + wet * (1 - .72 * noi)[:, None] + BUS["nen"] * (1 - .5 * noi)[:, None] + BUS["nhac"] * .62 * ne[:, None] * (1 - .55 * noi)[:, None]; fx *= lang[:, None]; vv = loc(vo, 75); vr = np.stack([fftconvolve(vv, ir(.35, (), 4000)[:, c])[:N] for c in (0, 1)], 1) * .06; out = fx + vv[:, None] * 1.25 + vr
    out = out[:int(DAI * SR)]; k = int(.25 * SR); out[-k:] *= np.linspace(1, 0, k)[:, None]; out = np.where(np.abs(out) < .6, out, np.sign(out) * (.6 + .38 * np.tanh((np.abs(out) - .6) / .38))); out /= np.abs(out).max() / .97
    with wave.open(ra, "wb") as q: q.setnchannels(2); q.setsampwidth(2); q.setframerate(SR); q.writeframes((out * 32767).astype(np.int16).tobytes())
    f1 = fx.mean(1); print("giọng trên nền (dB):", [round(20 * np.log10(np.sqrt((vo[int(t * SR):int((t + 1.0) * SR)] ** 2).mean()) * 1.25 / (np.sqrt((f1[int(t * SR):int((t + 1.0) * SR)] ** 2).mean()) + 1e-9)), 1) for _, t, _, _ in VO])
    return lambda t, d=.25: round(20 * np.log10(np.sqrt((out[int(t * SR):int((t + d) * SR)] ** 2).mean()) + 1e-9), 1)

def noTo(t, g=0, pan=0, hut=.45, set_=True, sang=0):          # nổ lớn của đòn quyết định, t là giờ thật: gió bị hút vào, nổ trầm, sét rền, tàn lách tách (sang > 0: tiếng băng lấp lánh)
    if hut > 0: x = np.arange(int(hut * SR)) / SR / hut; dat(t - hut, loc(rng.standard_normal(len(x)), 250, 3800) * x ** 3 * .16, g, pan, "fx", .4)
    x = np.arange(int(2.8 * SR)) / SR; f = 30 + 52 * np.exp(-x * 6); y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.minimum(1, x / .004) * np.exp(-x * 1.7) * .42 + loc(rng.standard_normal(len(x)), 45, 420) * np.minimum(1, x / .01) * np.exp(-x * 2.3) * .55; dat(t, y, g, pan * .4, "fx", .6)
    if set_: n = rng.standard_normal(len(x)); dat(t + .02, (loc(n, 1700, 8500) * np.exp(-x * 24) + loc(n, 70, 540) * np.exp(-x * 1.9) * (.6 + .5 * np.sin(2 * np.pi * 6.7 * x) * np.sin(2 * np.pi * 2.9 * x)) * 1.4) * .26, g - 1, pan, "fx", .7)
    for i in range(26): d = .12 + 1.6 * rng.random() ** 1.4; z = np.arange(int(.05 * SR)) / SR; dat(t + d, loc(rng.standard_normal(len(z)), 2500, 9000) * np.exp(-z * 130) * .10, g - 6 * d, 1.6 * (rng.random() - .5), "fx", .5)
    for i in range(int(sang)): d = .05 + 1.5 * rng.random(); z = np.arange(int(.5 * SR)) / SR; q = 2100 + 3600 * rng.random(); dat(t + d, (np.sin(2 * np.pi * q * z) + .4 * np.sin(2 * np.pi * q * 2.76 * z)) * np.exp(-z * 9) * .018, g - 5 * d, 1.6 * (rng.random() - .5), "fx", .8)
