# Âm thanh tự tổng hợp cho đoạn mẫu "năm chiêu, một con phố" (Shadow-Hop). python3 sfx_hop.py -> out/sfx_hop.wav
import re
_t = open("src/Hop.tsx").read(); W = eval(re.search(r"WARP.*?= (\[\[.*?\]\]);", _t).group(1)); INS = eval(re.search(r"INS: .*? = (\[\[.*?\]\]\]\]);", _t).group(1)); PC = []; _v = 0
def _add(i, a, b, k):
    global _v
    if b - a > 1e-6: PC.append((i, a, b, k, _v)); _v += (b - a) * k
def _run(i, a, b, w):
    p = a
    for x, y, k in w:
        if y <= a or x >= b: continue
        q = max(x, a); r = min(y, b); _add(i, p, q, 1); _add(i, q, r, k); p = r
    _add(i, p, b, 1)
_s = 0
for _n, (_a, _l, _w) in enumerate(INS): _run(-1, _s, _a, W); _run(_n, 0, _l, _w); _s = _a
_run(-1, _s, 752, W); LEN = round(_v)
exec(re.sub(r"DUR = 44100, 30, [^\n]*", f"DUR = 44100, 30, {LEN} / 30", open("sfx.py").read().split("\nHIT = 260")[0]))
src = open("sfx_bay.py").read(); exec("def hum" + src.split("def hum")[1].split("\nL1, L2")[0])
def tm(s):                                              # thời gian cảnh (hoặc 2000+200*i+t của màn giao đấu i) -> thời gian video
    i, x = (-1, s) if s < 2000 else (int((s - 2000) // 200), (s - 2000) % 200)
    for n, a, b, k, v in PC:
        if n == i and a <= x <= b + 1e-6: return v + (x - a) * k
    return max(v + (b - a) * k for n, a, b, k, v in PC if n == i)
noise = lambda d: rng.standard_normal(int(d * SR))
def D(a, b): return (tm(b) - tm(a)) / FPS
def fade(x, i=0.05, o=0.2): t = np.arange(len(x)) / SR; return x * np.minimum(1, np.minimum(t / i, (len(x) / SR - t) / o))
def fire(d, g=1.0): x = lp(noise(d), 700) * 2.2 + bp(noise(d), 900, 3500) * 0.7; t = np.arange(len(x)) / SR; return fade(x * (0.75 + 0.25 * np.sin(2 * np.pi * 13 * t + 2 * np.sin(2 * np.pi * 3.1 * t)))) * g
def crackle(a, b, n, g=0.5):
    for _ in range(n): put(a + rng.random() * (b - a), bp(noise(0.03), 1200, 6000) * env(int(0.03 * SR), 0.0005, 0.006) * 2, g * (0.4 + rng.random()))
def rubble(a, b, n, g=0.5):
    for _ in range(n): put(a + (b - a) * rng.random() ** 1.5, S(thump(70 + rng.random() * 120, 0.2), bp(noise(0.1), 300, 2500) * env(int(0.1 * SR), 0.001, 0.03)), g * (0.4 + 0.6 * rng.random()))
def glass(a, b, n, g=0.4):
    for _ in range(n): f = 2200 + rng.random() * 5200; d = 0.25; put(a + (b - a) * rng.random() ** 1.4, (np.sin(2 * np.pi * f * t_(d)) + 0.5 * np.sin(2 * np.pi * f * 2.76 * t_(d))) * env(int(d * SR), 0.001, 0.05), g * (0.3 + 0.7 * rng.random()))
def twang(f, d=0.7): return np.sin(2 * np.pi * f * t_(d) + 4 * np.exp(-t_(d) * 9) * np.sin(2 * np.pi * f * 2.01 * t_(d))) * env(int(d * SR), 0.001, 0.16)
def hit(s, g=1.0, big=1.0): put(s, boom(1.2 * big), g); put(s, thump(105, 0.4), 1.2 * g); put(s, crack(), 0.8 * g)
# --- ROOK
put(12, hum(tm(12), tm(33), 70, 190, 0.02, 0.5), 0.6); put(14, fire(D(14, 34), 0.35)); put(33, whoosh(0.5, 200, 3000), 1.2); put(34, bassdrop(0.9), 0.8); put(34, fire(D(34, 74), 1.0)); put(35, boom(0.9), 0.7); put(36, wind(tm(36), tm(76), 0.5))
put(78, whoosh(0.5, 300, 5000), 0.9); hit(86, 1.0); put(88, whoosh(0.5, 2500, 300), 0.7); hit(100, 0.8); put(98, fade(lp(noise(D(98, 128)), 260) * 5, 0.05, 0.4), 0.8); rubble(106, 128, 40, 0.8); crackle(40, 260, 170, 0.35); put(74, fire(D(74, 128), 0.3)); put(128, fade(fire(D(128, 254), 0.14), 0.3, 1.5))
# --- ISOLDE
put(138, whoosh(0.5, 2000, 8000), 0.5); put(154, thump(80, 0.4), 1.2); put(154, crack(), 0.9)
for i in range(26): put(155 + i, bp(noise(0.09), 1800, 9000) * env(int(0.09 * SR), 0.0005, 0.025) * 2, 0.55); put(155 + i, sweep(1400 + i * 90, 2600 + i * 90, 0.08, 0.03), 0.25)
glass(156, 184, 40, 0.25); put(180, crack(), 1.0); put(180, sweep(3200, 5200, 0.3, 0.1), 0.35); put(184, fade((np.sin(2 * np.pi * 1318 * t_(D(184, 206))) + np.sin(2 * np.pi * 1975 * t_(D(184, 206)))) * 0.06, 0.2, 0.3))
for s in (190, 197, 203): put(s, S(sweep(60, 40, 0.3, 0.1), sweep(60, 40, 0.3, 0.1)), 0.9)
for i in range(9): put(199 + i * 1.4, bp(noise(0.05), 2500, 9000) * env(int(0.05 * SR), 0.0005, 0.01) * 2, 0.6 + i * 0.05)
put(212, boom(2.0), 1.4); put(212, ring(3100, 1.6), 0.8); glass(212, 250, 150, 0.6); rubble(222, 252, 26, 0.5); put(214, whoosh(0.4, 400, 7000), 1.0); hit(226, 1.0); put(228, whoosh(0.7, 3000, 300), 0.8)
# --- BRAM
put(262, hum(tm(262), tm(284), 45, 110, 0.05, 0.8, 0.1), 0.9); put(284, boom(3.0), 1.6); put(284, bassdrop(2.4), 1.2); d = D(284, 334); put(284, fade((np.sin(2 * np.pi * 41 * t_(d)) + 0.6 * np.sign(np.sin(2 * np.pi * 27.5 * t_(d)))) * 0.45 + lp(noise(d), 180) * 2.4, 0.05, 0.5), 0.9)
rubble(288, 326, 60, 0.85); put(300, sweep(300, 120, 1.0, 0.8) * 0.3); put(318, hum(tm(318), tm(336), 80, 260, 0.05, 0.7), 0.9); put(336, boom(1.2), 1.0); put(337, whoosh(0.6, 300, 7000), 1.1); hit(348, 1.3, 1.4); put(350, sweep(400, 1500, 0.9, 2.0) * 0.25)
# --- WREN
put(382, boom(0.8), 0.6); put(383, whoosh(0.5, 300, 5000), 0.8)
for i, s in enumerate((392, 394, 396, 399, 401, 404, 407, 410)): put(s, twang([330, 392, 440, 523, 587, 659, 784, 880][i]), 0.4); put(s - 0.5, whoosh(0.1, 3000, 9000), 0.6)
for s in (398, 408): put(s, shing(), 1.3); put(s, whoosh(0.18, 2500, 9000), 1.0); put(s + 1, crack(), 0.5)
d = D(412, 442); put(412, fade(lp(noise(d), 420) * np.linspace(0.4, 3, int(d * SR)) + bp(noise(d), 200, 900) * np.linspace(0.1, 1.2, int(d * SR)), 0.1, 0.05), 0.8); put(434, whoosh(0.5, 300, 6000), 1.0)
hit(442, 1.4, 1.6); rubble(443, 477, 60, 0.7); hit(454, 1.0); put(456, whoosh(0.6, 3000, 300), 0.8)
# --- CASSIAN
d = D(484, 520); put(484, fade(sum(np.sin(2 * np.pi * f * t_(d)) for f in (261.6, 392, 523.3, 784)) * np.linspace(0.01, 0.13, int(d * SR)), 0.2, 0.05)); put(490, hum(tm(490), tm(520), 90, 420, 0.03, 0.5), 0.8)
put(515, boom(0.7), 0.5); put(520, boom(1.4), 1.0); put(520, beam(tm(520), tm(557), 0.6)); put(522, wind(tm(522), tm(566), 0.5))
for i in range(9): put(521 + i * 4.4, boom(0.8), 0.55)
rubble(530, 575, 26, 0.5); put(570, whoosh(0.4, 3000, 500), 0.6); put(579, whoosh(0.5, 300, 7000), 1.0); hit(584, 1.3, 1.3); hit(592, 1.0); put(597, hum(tm(597), tm(609), 60, 240, 0.05, 0.8), 0.9); put(608, whoosh(D(608, 616), 300, 9000), 1.3)
put(616, boom(3.4), 2.0); put(616, bassdrop(2.6), 1.5); put(616, crack(), 1.3); put(616, ring(), 0.5); rubble(618, 660, 60, 0.6); put(634, thump(80, 0.3), 0.7); put(646, fade(bp(noise(D(646, 752)), 250, 900) * 0.35, 1.0, 1.5)); put(690, fade(fire(D(690, 752), 0.4), 1.2, 0.6)); crackle(690, 728, 40, 0.4)
for s in CUT if "CUT" in globals() else (128, 254, 374, 478): put(s - 3, whoosh(0.28, 500, 7000), 0.9)
# --- các màn giao đấu
def M(i, t): return 2000 + 200 * i + t
def punch(i, t, g=1.0): put(M(i, t), thump(120, 0.28), 1.1 * g); put(M(i, t), click(), 1.0 * g); put(M(i, t), crack(), 0.5 * g); put(M(i, t), bassdrop(0.5), 0.5 * g)
def sw(i, t, d=0.25, g=0.8): put(M(i, t), whoosh(d, 400, 6500), g)
sw(0, 1, 0.5); punch(0, 8, 0.8); sw(0, 15.5, 0.35, 1.0); put(M(0, 16), fire(0.5, 0.6)); punch(0, 27, 1.1); put(M(0, 33), hum(tm(M(0, 33)), tm(M(0, 35)), 90, 300, 0.1, 0.6), 0.9); put(M(0, 35), boom(1.8), 1.3); put(M(0, 35), fire(1.4, 0.9))
for t in (45, 49, 53): put(M(0, t), whoosh(0.35, 250, 3500), 1.0); put(M(0, t), fire(0.4, 0.8)); put(M(0, t + 9), boom(0.8), 0.7)
sw(0, 49); sw(0, 53); sw(0, 59, 0.3, 1.0); hit(M(0, 63), 1.2, 1.1); sw(0, 69, 0.5)
for t, a in ((8, 15), (13, 20), (18, 25)): put(M(1, t), whoosh(0.35, 1500, 9000), 0.9); put(M(1, t), sweep(2600, 1500, 0.3, 0.12), 0.35)
glass(M(1, 25), M(1, 36), 40, 0.6); punch(1, 25, 1.0); sw(1, 30, 0.5, 1.0); put(M(1, 40), boom(1.0), 0.8); put(M(1, 40), ring(3400, 1.3), 0.7); glass(M(1, 40), M(1, 60), 110, 0.65); sw(1, 45.5, 0.3, 1.0); hit(M(1, 49), 1.0)
put(M(1, 52), fade(bp(noise(D(M(1, 52), M(1, 68))), 300, 2200) * 0.7, 0.05, 0.3), 0.9); put(M(1, 54), thump(80, 0.3), 0.8)
put(M(2, 6), boom(0.8), 0.7); sw(2, 7, 0.5, 1.0)
for k in range(8): punch(2, 14 + k * 2.6, 0.6 + 0.15 * (k % 2)); sw(2, 13 + k * 2.6, 0.1, 0.5)
sw(2, 38, 0.3, 1.0); hit(M(2, 40.5), 1.3, 1.2); put(M(2, 41), whoosh(0.5, 3000, 300), 0.8); hit(M(2, 49), 0.9); rubble(M(2, 49), M(2, 56), 16, 0.6); put(M(2, 44), hum(tm(M(2, 44)), tm(M(2, 57)), 48, 90, 0.05, 0.5, 0.1), 0.8)
for t in (56, 63, 70): put(M(2, t), whoosh(0.35, 200, 2000), 1.0); hit(M(2, t + 7), 0.9); rubble(M(2, t + 7), M(2, min(84, t + 16)), 18, 0.7)
put(M(3, 2), shing(), 0.9); sw(3, 2, 0.2, 0.9); put(M(3, 5), twang(196, 0.9), 0.6); put(M(3, 7), whoosh(D(M(3, 7), M(3, 23)), 200, 5000), 1.4); put(M(3, 24), boom(1.5), 1.2); put(M(3, 24), crack(), 0.9); rubble(M(3, 24), M(3, 40), 30, 0.7); put(M(3, 36), twang(294, 0.6), 0.7); sw(3, 37, 0.4, 1.1); hit(M(3, 46), 1.2, 1.1); put(M(3, 48), twang(587, 0.5), 0.5)
put(M(4, 5), boom(0.8), 0.7); sw(4, 6, 0.4, 1.1)
for t in (12, 21, 29, 36): hit(M(4, t), 0.9); put(M(4, t), shing(), 0.4); sw(4, t + 2, 0.3, 0.9)
hit(M(4, 41), 1.1)
for k in range(9): punch(4, 43 + k * 1.9, 0.6 + 0.15 * (k % 2))
put(M(4, 58), hum(tm(M(4, 58)), tm(M(4, 63)), 120, 700, 0.05, 0.6), 0.9); put(M(4, 63), boom(2.0), 1.3); put(M(4, 63), ring(2200, 1.8), 0.6); put(M(4, 64), whoosh(0.8, 3500, 300), 0.9); hit(M(4, 74), 0.9); rubble(M(4, 74), M(4, 84), 12, 0.5)
# --- nhạc: trống taiko + dây trầm, im lúc bị đóng băng và lúc trọng lực ép, dâng cao ở trận cuối
music = np.zeros(N); beat = 60 / 150
def add(t0, sig, g):
    i = int(t0 * SR)
    if i < N: j = min(N, i + len(sig)); music[i:j] += sig[: j - i] * g
def tom(f=70, d=0.35): return S(sweep(f, f * 0.55, d, 0.13), lp(noise(0.05), 1200) * env(int(0.05 * SR), 0.001, 0.015))
def run(a, b, root, g=1.0, dense=False):
    t0 = tm(a) / FPS; e = tm(b) / FPS; k = 0
    while t0 < e - 0.05:
        pat = k % 8
        if pat in (0, 3, 6): add(t0, tom(64), 1.1 * g)
        if pat in (2, 4, 7) or dense: add(t0, tom(128, 0.18), 0.45 * g)
        if k % 2 == 0:
            f0 = root * [1, 1, 1.189, 1.122, 1, 1.335, 1.26, 1.122][k // 4 % 8]; n = int(beat * 0.95 * SR); tt = t_(beat * 0.95)[:n]; saw = sum(np.sin(2 * np.pi * f0 * h * tt) / h for h in range(1, 9)) + 0.7 * sum(np.sin(2 * np.pi * f0 * 1.5 * h * tt) / h for h in range(1, 7)); add(t0, saw * env(len(saw), 0.008, 0.22), 0.22 * g)
        if k % 16 == 0: d = beat * 8; ch = [root * 2 * r for r in ((1, 1.189, 1.498) if k // 16 % 2 == 0 else (0.891, 1.122, 1.335))]; add(t0, fade(sum(np.sin(2 * np.pi * f * t_(d)) + 0.4 * np.sin(4 * np.pi * f * t_(d)) for f in ch) / 3, 0.15, 0.4), 0.22 * g)
        k += 1; t0 += beat / 2
run(2, 78, 73.4); run(M(0, 0), M(0, 75), 73.4, 1.1, True); run(M(1, 0), M(1, 66), 82.4, 1.0, True); run(M(2, 0), M(2, 82), 69.3, 1.05, True); run(M(3, 0), M(3, 59), 87.3, 1.05, True); run(M(4, 0), M(4, 72), 98, 1.1, True); run(78, 86, 73.4); run(88, 126, 73.4, 0.8); run(130, 141, 82.4, 0.9); run(141.1, 180, 82.4, 0.9); run(214, 252, 82.4); run(258, 268, 69.3, 0.9); run(268.1, 283, 69.3, 0.9); run(336, 372, 82.4, 1.1, True); run(377, 411, 87.3); run(411.1, 441, 87.3); run(443, 476, 87.3, 1.1, True); run(490.1, 519, 98, 0.8); run(520, 583, 98, 1.1, True); run(585, 607, 110, 1.1, True)
for k, ch in enumerate(((146.8, 185, 220), (196, 246.9, 293.7), (220, 277.2, 329.6), (293.7, 370, 440))): d = 1.5 if k == 3 else 0.95; s0 = tm(672) / FPS + k * 0.8; add(s0, fade(sum(np.sin(2 * np.pi * f * m * t_(d)) / m for f in ch for m in (1, 2, 3)) / 4, 0.04, 0.5), 0.5); add(s0, tom(60), 0.9)
mix = mix + music * 0.62; mix[-int(0.4 * SR):] *= np.linspace(1, 0, int(0.4 * SR)); mix = np.tanh(mix * 0.6); mix /= np.abs(mix).max() / 0.92
with wave.open("out/sfx_hop.wav", "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
print("out/sfx_hop.wav", round(DUR, 2), "s", [round(float(np.sqrt((mix[i:i + SR] ** 2).mean())), 2) for i in range(0, N, SR)])
