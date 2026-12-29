# Tiếng cho trận 1 "ZERO vs ROOK" (Shadow-Lua): tiếng động + nhạc tự tổng hợp + giọng đọc đã thu (whatif/01-shadow/build/audio). -> out/sfx_lua.wav
import re, subprocess
D_ = 67.6; src0 = open("sfx.py").read().split("\nHIT = 260")[0]; exec(re.sub(r"DUR = 44100, 30, [^\n]*", f"DUR = 44100, 30, {D_}", src0))
src = open("sfx_bay.py").read(); exec("def hum" + src.split("def hum")[1].split("\nL1, L2")[0]); exec(open("sfx_hop.py").read().split("noise = lambda")[1].join(["noise = lambda", ""]).split("# --- ROOK")[0].replace("def D(a, b): return (tm(b) - tm(a)) / FPS", ""))
tm = lambda s: s; P = lambda t, x, g=1.0: put(t * 30, x, g)
B0 = 57.54; H0 = round((B0 + .13) * 30) / 30; HT = [H0, H0 + .5, H0 + 29 / 30]; WL = H0 + 44 / 30; SP = [WL + 1.25 + .42 * i for i in range(3)]
howl = lambda f, d: fade(sum(np.sin(2 * np.pi * np.cumsum(f * h * (1 + .35 * np.sin(np.pi * np.minimum(1, t_(d) / d * 1.3)) + .012 * np.sin(2 * np.pi * 5.5 * t_(d)))) / SR) / h ** 1.4 for h in (1, 2, 3, 4)), .12, .35)
bark = lambda f: S(sweep(f, f * .55, .13, .05), bp(noise(.13), 500, 2600) * env(int(.13 * SR), .002, .04) * 1.4)
def snapf(): return S(bp(noise(.05), 1800, 6500) * env(int(.05 * SR), .0004, .006) * 3, sweep(2400, 900, .05, .008))
# mở màn VS
P(.0, whoosh(.35, 300, 6000), 1.0); P(.27, boom(1.2), 1.1); P(.27, shing(), .8); P(1.2, whoosh(.3, 5000, 400), .8)
# bầy chó lửa
P(1.75, hum(0, 24, 60, 200, .03, .5), .7)
for i in range(26): P(2.0 + i * .05, fire(.5, .5), .5); P(2.0 + i * .05, thump(90, .25), .35)
P(2.0, boom(1.6), .9); P(2.3, howl(330, 1.5), .16); P(2.7, howl(262, 1.6), .14); P(3.9, fire(1.6, .6), .8); P(4.2, howl(392, 1.2), .13)
P(5.45, whoosh(.6, 200, 4000), 1.0); P(5.5, fire(4.6, .55), .8)
for i in range(60): P(5.5 + 4.0 * rng.random(), thump(70 + 50 * rng.random(), .16), .35)
for i in range(20): P(5.4 + 2.2 * rng.random(), bark(330 + 200 * rng.random()), .3)
# thời gian chậm: tim đập, tiếng lửa trầm xuống
for t in (7.75, 8.75, 9.75, 10.75, 11.75): P(t, S(sweep(62, 38, .3, .1), sweep(62, 38, .3, .1)), 1.0); P(t + .24, sweep(55, 36, .25, .09), .7)
P(7.6, fade(lp(noise(9.6), 240) * 3.2, .3, .6), .55); P(7.6, sweep(500, 60, .8, .4), .4)
for i in range(50): P(12.62 + 2.4 * i / 50, sweep(160 + 7 * i, 90, .12, .04), .5); P(12.62 + 2.4 * i / 50, bp(noise(.06), 300, 1800) * env(int(.06 * SR), .001, .015), .5)
for i in range(8): P(15.35 + .1 * i, np.sin(2 * np.pi * (880 + 60 * i) * t_(.25)) * env(int(.25 * SR), .002, .06), .16)
for i in range(7): P(16.4 + .08 * i, bp(noise(.22), 900, 3200) * env(int(.22 * SR), .01, .08), .5)
P(17.35, whoosh(.45, 200, 8000), 1.1); P(17.8, boom(2.8), 1.7); P(17.8, bassdrop(2.0), 1.4); P(17.8, crack(), .9); rubble(17.9 * 30, 19 * 30, 18, .5)
for i in range(9): P(18.4 + .13 * i, sweep(900 + 120 * (i % 4), 1400 + 120 * (i % 4), .16, .06), .12)
# cún con
for i in range(16): P(20.15 + .03 * i, whoosh(.12, 600, 4000), .35)
for i in range(12): f = 900 + 500 * rng.random(); P(20.7 + 2.3 * rng.random(), fade(np.sin(2 * np.pi * np.cumsum(f * (1 + .35 * np.sin(np.pi * t_(.22) / .22))) / SR), .02, .08), .17)
for i in range(50): P(23.25 + .55 * i / 50, bp(noise(.12), 400, 5000) * env(int(.12 * SR), .001, .03), .45)
# phượng hoàng
P(24.4, hum(0, 32, 50, 260, .04, .7), 1.0); P(25.45, boom(3.0), 1.6); P(25.45, bassdrop(2.4), 1.2); P(25.5, fire(12.4, .95), 1.0)
sc = lambda d, f: fade(np.tanh(3 * sum(np.sin(2 * np.pi * np.cumsum(f * r * (1 + .5 * np.sin(np.pi * np.minimum(1, t_(d) / d)) + .03 * np.sin(2 * np.pi * 23 * t_(d)))) / SR) for r in (1, 1.51, 2.02))) + .4 * bp(noise(d), 1500, 6000), .06, .5)
P(28.95, sc(1.5, 620), .34); P(28.95, boom(2.4), 1.2); P(31.1, sc(1.1, 760), .26)
for i in range(9): P(25.9 + i * 1.43 / 1.0 * .98, whoosh(.55, 120, 1100), 1.1)
rubble(26 * 30, 34 * 30, 30, .4); crackle(25.6 * 30, 37 * 30, 170, .5); P(30.2, whoosh(.6, 200, 6000), 1.1)
P(32.4, fade(lp(noise(.8), 300) * 4, .05, .2), .9); P(33.02, boom(2.0), 1.4); P(33.3, fade(sum(np.sin(2 * np.pi * f * t_(.8) + 3 * np.sin(2 * np.pi * 7 * t_(.8))) for f in (71, 107)) * .5, .1, .2), .5); P(34.0, boom(1.2), .8)
P(34.9, fade(bp(noise(3.1), 200, 1400) * np.linspace(.4, 2.6, int(3.1 * SR)), .3, .03), 1.0); P(35.0, sweep(180, 900, 3.0, 9) * np.linspace(0, .3, int(3.0 * SR)), .7); P(36.5, fire(.9, .9), .8)
P(38.03, boom(2.8), 2.0); P(38.03, thump(60, .6), 1.6); P(38.03, crack(), 1.2); P(38.03, ring(), .3); P(38.85, thump(90, .35), 1.0)
# im lặng: gió lạnh, tiếng búng tay
P(38.6, fade(bp(noise(18.6), 250, 900) * (.2 + .1 * np.sin(2 * np.pi * .23 * t_(18.6))), 1.5, .4), .55)
P(43.85, snapf(), 1.0); P(46.3, snapf(), 1.0)
for i in range(6): P(44.2 + i * .52, thump(120, .1), .35); P(44.2 + i * .52, bp(noise(.05), 800, 3000) * env(int(.05 * SR), .001, .012), .3)
P(47.15, bp(noise(.25), 500, 3500) * env(int(.25 * SR), .01, .08), .5); P(47.3, fire(2.8, .12), .5); P(50.0, fade(bp(noise(.45), 700, 5200), .06, .25), .9)
P(54.9, hum(0, 72, 50, 170, .05, .8), 1.0); P(56.6, sweep(200, 900, .7, 2) * np.linspace(0, .35, int(.7 * SR)), .6)
# một ngón tay
P(57.3, snapf(), 1.5); P(57.3, boom(2.2), 1.8); P(57.3, crack(), 1.3); P(57.3, bassdrop(1.8), 1.4); P(57.54, whoosh(1.5, 6000, 500), 1.2)
for h in HT: P(h + .05, boom(1.8), 1.5); P(h + .05, crack(), 1.0); rubble((h + .1) * 30, (h + 1.3) * 30, 22, .7); glass((h + .05) * 30, (h + .8) * 30, 24, .45)
P(WL, boom(2.6), 1.9); P(WL, crack(), 1.3); P(WL, bassdrop(1.6), 1.2)
for h in SP: P(h, fade(lp(noise(1.7), 260) * 5, .1, .8), .9); P(h + .42, boom(1.8), 1.1); rubble((h + .2) * 30, (h + 1.8) * 30, 34, .7)
P(63.0, thump(110, .2), .5); P(66.9, boom(1.6), .9)
# --- nhạc
music = np.zeros(N); beat = 60 / 150; bs = open("sfx_hop.py").read(); exec("def add" + bs.split("def add")[1].split("def run")[0])
def run(a, b, root, g=1.0, dense=False):
    exec_ = 0; t0 = a; k = 0
    while t0 < b - .05:
        pat = k % 8
        if pat in (0, 3, 6): add(t0, tom(64), 1.1 * g)
        if pat in (2, 4, 7) or dense: add(t0, tom(128, .18), .45 * g)
        if k % 2 == 0:
            f0 = root * [1, 1, 1.189, 1.122, 1, 1.335, 1.26, 1.122][k // 4 % 8]; n = int(beat * .95 * SR); tt = t_(beat * .95)[:n]; saw = sum(np.sin(2 * np.pi * f0 * h * tt) / h for h in range(1, 9)) + .7 * sum(np.sin(2 * np.pi * f0 * 1.5 * h * tt) / h for h in range(1, 7)); add(t0, saw * env(len(saw), .008, .22), .22 * g)
        if k % 16 == 0: d = beat * 8; ch = [root * 2 * r for r in ((1, 1.189, 1.498) if k // 16 % 2 == 0 else (.891, 1.122, 1.335))]; add(t0, fade(sum(np.sin(2 * np.pi * f * t_(d)) + .4 * np.sin(4 * np.pi * f * t_(d)) for f in ch) / 3, .15, .4), .22 * g)
        k += 1; t0 += beat / 2
def pad(a, b, fs, g): d = b - a; add(a, fade(sum(np.sin(2 * np.pi * f * m * t_(d) + .6 * np.sin(2 * np.pi * .3 * t_(d) + f)) / m ** 1.6 for f in fs for m in (1, 2, 3)) / len(fs), min(1.2, d / 4), min(1.2, d / 4)), g)
run(1.3, 7.4, 73.4, .9); pad(7.6, 17.6, (73.4, 110, 146.8, 174.6), .3); run(17.8, 23.2, 73.4, 1.1, True); run(25.45, 34.9, 69.3, 1.15, True); pad(34.9, 38.0, (69.3, 103.8, 138.6, 164.8), .5); pad(39.4, 47, (73.4, 110, 174.6), .16); pad(52.5, 57.2, (73.4, 77.8, 110), .26); run(57.6, 62.6, 82.4, 1.15, True)
for k, ch in enumerate(((146.8, 185, 220), (196, 246.9, 293.7), (293.7, 370, 440))): add(64.3 + k * .85, fade(sum(np.sin(2 * np.pi * f * m * t_(1.5 if k == 2 else 1)) / m for f in ch for m in (1, 2, 3)) / 4, .04, .5), .5); add(64.3 + k * .85, tom(60), .9)
fx = mix + music * .62; fx = np.tanh(fx * .6); fx /= np.abs(fx).max() / .9
# --- giọng: (câu, bắt đầu trong phim, cắt từ, tới)
VO = [(87, 1.7, 0, 3.05), (88, 7.6, 0, None), (89, 15.2, 0, None), (90, 20.2, 0, None), (91, 24.5, 0, None), (92, 32.6, 0, None), (93, 39.4, 0, None), (94, 52.7, 0, None), (95, 54.9, 0, 2.1), (95, 63.05, 6.5, 7.5), (95, 64.35, 7.52, None)]
vo = np.zeros(N)
for n, t0, a, z in VO:
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"../../whatif/01-shadow/build/audio/{n:03d}.wav", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32); x = x[int(a * SR): int(z * SR) if z else None].astype(float).copy(); k = int(.02 * SR); x[:k] *= np.linspace(0, 1, k); x[-k:] *= np.linspace(1, 0, k); i = int(t0 * SR); m = min(len(x), N - i); vo[i:i + m] += x[:m]
e = np.sqrt(np.convolve(vo ** 2, np.ones(int(.12 * SR)) / int(.12 * SR), "same")) if False else None
w = int(.05 * SR); en = np.sqrt(np.add.reduceat(vo ** 2, np.arange(0, N, w)) / w); sp = np.convolve((en > .01).astype(float), np.ones(7) / 7, "same"); duck = np.interp(np.arange(N), np.arange(len(sp)) * w, 1 - .8 * np.minimum(1, sp * 1.4)); vr = np.sqrt((vo[np.abs(vo) > .01] ** 2).mean()); vo *= .17 / vr
out = fx * .62 * duck + vo; out[-int(.5 * SR):] *= np.linspace(1, 0, int(.5 * SR)); out = np.tanh(out * 1.05); out /= np.abs(out).max() / .93
with wave.open("out/sfx_lua.wav", "wb") as q: q.setnchannels(1); q.setsampwidth(2); q.setframerate(SR); q.writeframes((out * 32767).astype(np.int16).tobytes())
sn = [round(20 * np.log10(np.sqrt((vo[int(t0 * SR):int((t0 + 1.5) * SR)] ** 2).mean()) / (np.sqrt(((fx * .62 * duck)[int(t0 * SR):int((t0 + 1.5) * SR)] ** 2).mean()) + 1e-9)), 1) for _, t0, _, _ in VO]; print("giọng trên nền (dB):", sn)
