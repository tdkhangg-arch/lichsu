# Âm thanh tự tổng hợp cho demo "Đại chiến trên không" (dùng lại bộ tiếng của sfx.py). python3 sfx_bay.py -> out/sfx_bay.wav
import re
exec(re.sub(r"DUR = 44100, 30, [^\n]*", "DUR = 44100, 30, 550 / 30", open("sfx.py").read().split("\nHIT = 260")[0]))
def tm(f): return f                                    # cảnh này không có slow-motion
def hum(a, b, f0, f1, g0, g1, noise=0.25):
    n = int((b - a) / FPS * SR); fr = np.linspace(f0, f1, n)
    return (np.sin(2 * np.pi * np.cumsum(fr) / SR) + 0.4 * np.sin(4 * np.pi * np.cumsum(fr) / SR)) * np.linspace(g0, g1, n) + bp(rng.standard_normal(n), 1500, 8000) * np.linspace(0, noise, n)
def wind(a, b, g, lo=250, hi=1600):
    n = int((b - a) / FPS * SR); t = np.arange(n) / SR; return bp(rng.standard_normal(n), lo, hi) * (0.7 + 0.3 * np.sin(2 * np.pi * 1.7 * t)) * g * np.minimum(1, np.minimum(t / 0.15, (n / SR - t) / 0.2))
def boom(d=2.6): n = int(d * SR); return S(bassdrop(d) * 1.2, lp(rng.standard_normal(n), 500) * env(n, 0.004, 0.8) * 3, crack())
def beam(a, b, g):
    n = int((b - a) / FPS * SR); t = np.arange(n) / SR; q = np.sign(np.sin(2 * np.pi * 82 * t + 3 * np.sin(2 * np.pi * 9 * t))) * 0.4 + np.sin(2 * np.pi * 330 * t + 5 * np.sin(2 * np.pi * 23 * t)) * 0.3 + bp(rng.standard_normal(n), 600, 5000) * 0.6
    return lp(q, 4200) * g * np.minimum(1, t / 0.05) * np.linspace(0.8, 1.25, n)
L1, L2, CH, CL, FL, TP, HAM, CG, BM, BOOM, FALL, LAND, TD = 48, 57, 80, 150, 215, 281, 293, 314, 345, 405, 440, 472, 514
CK = [158, 170, 181, 191, 200, 208]
put(4, bassdrop(0.7), 0.6); put(2, whoosh(0.3, 400, 5000), 0.6)
put(10, hum(10, L1, 55, 150, 0.05, 0.6), 0.7)
for k in range(9): put(16 + k * 3.4, bp(rng.standard_normal(1800), 2500, 9000) * env(1800, 0.0005, 0.01), 0.7)
for a in (L1, L2): put(a, boom(1.2), 0.8 if a == L1 else 0.6); put(a, whoosh(0.9, 300, 6000), 1.1)
put(CH, wind(CH, CL, 1.0)); put(CH + 14, whoosh(0.6, 300, 3000), 0.8); put(CH + 36, whoosh(0.6, 300, 3500), 0.8); put(CH + 54, whoosh(0.5, 400, 6000), 0.9)
put(CL, wind(CL, FL, 0.45))
for i, a in enumerate(CK): put(a - 6, whoosh(0.2, 700, 7000), 1.0); put(a, crack(), 0.9); put(a, thump(105 + 8 * i, 0.35), 1.2); put(a, bassdrop(0.5), 0.6)
for k in range(20): put(FL + 2 + k * 3, thump(130 + rng.random() * 60, 0.13), 0.7 + 0.2 * (k % 4 == 0)); put(FL + 2 + k * 3, click(), 0.6); put(FL + 0.6 + k * 3, whoosh(0.08, 900, 5000), 0.4)
put(276, whoosh(0.3, 300, 5000), 1.0); put(TP, shing(), 0.8); put(TP, whoosh(0.12, 3000, 9000), 0.9)
put(HAM - 3, whoosh(0.14, 900, 8000), 1.0); put(HAM, boom(1.0), 1.0); put(HAM, thump(110, 0.4), 1.2); put(HAM + 2, whoosh(0.7, 3000, 300), 0.8)
put(CG, hum(CG, BM, 70, 230, 0.08, 0.6), 0.8)
for k in range(9): put(CG + 3 + k * 3, bp(rng.standard_normal(1800), 2500, 9000) * env(1800, 0.0005, 0.01), 0.7)
put(BM, crack(), 0.9); put(BM, bassdrop(1.2), 0.9); put(BM, beam(BM, BOOM, 0.62)); put(BM + 30, hum(BM + 30, BOOM, 60, 190, 0.05, 0.7, 0.4), 0.8)
put(BOOM, boom(3.0), 1.7); put(BOOM, ring(), 0.6)
put(FALL, sweep(1500, 260, 1.05, 5.0) * 0.35); put(FALL, wind(FALL, LAND, 0.9, 400, 2600))
put(LAND, boom(2.0), 1.4); put(LAND, thump(80, 0.4), 1.2)
for k in range(12): put(LAND + 10 + k * 2.6 + rng.random() * 2, thump(150 + rng.random() * 120, 0.12), 0.35)
for k in range(8): put(LAND + 16 + k * 7, tweet(), 0.8); put(LAND + 19 + k * 7, tweet(), 0.6)
put(LAND + 14, whoosh(1.0, 900, 250), 0.35); put(TD, thump(120, 0.2), 0.8); put(TD, step(), 0.8); put(TD + 9, bassdrop(0.7), 0.8); put(TD + 9, cymbal(), 0.6)
# nhạc: trống dồn + dây trầm, ngắt trước lúc nổ, hợp âm thắng ở cuối
music = np.zeros(N); beat = 60 / 160
def tom(f=90, d=0.3): return sweep(f, f * 0.6, d, 0.12)
def add(t0, sig, g):
    i = int(t0 * SR); j = min(N, i + len(sig)); music[i:j] += sig[: j - i] * g
def run(a, b, root, g=1.0):
    t0 = a / FPS; k = 0
    while t0 < b / FPS - 0.05:
        pat = k % 8
        if pat in (0, 3, 6): add(t0, tom(68, 0.35), 1.0 * g)
        if pat in (2, 5, 7): add(t0, tom(150, 0.18), 0.5 * g)
        n = int(0.05 * SR); add(t0, bp(rng.standard_normal(n), 6000, 12000) * env(n, 0.001, 0.015), 0.3 * g)
        if k % 2 == 0:
            f0 = root * [1, 1, 1.189, 1.122, 1, 1, 1.335, 1.26][k // 4 % 8]; add(t0, lp(np.sign(np.sin(2 * np.pi * f0 * t_(beat * 0.9))) + 0.6 * np.sign(np.sin(2 * np.pi * f0 * 1.5 * t_(beat * 0.9))), 1400) * env(int(beat * 0.9 * SR), 0.01, 0.25), 0.28 * g)
        k += 1; t0 += beat / 2
run(L1, CG, 110); run(BM, BOOM, 123.5, 0.9)
for start, ch in ((TD + 9, (261.6, 329.6, 392)), (TD + 21, (349.2, 440, 523.3))):
    d = 0.9; add(start / FPS, sum(np.sin(2 * np.pi * f * t_(d)) + 0.3 * np.sin(4 * np.pi * f * t_(d)) for f in ch) / 3 * env(int(d * SR), 0.02, 0.6), 0.6)
fade = np.ones(N); fade[-int(0.4 * SR):] = np.linspace(1, 0, int(0.4 * SR)); mix = np.tanh((mix + music * 0.5) * fade * 0.8); mix /= np.abs(mix).max() / 0.9
with wave.open("out/sfx_bay.wav", "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
print("out/sfx_bay.wav", round(DUR, 2), "s")
