# Tiếng cho trận 1 "ZERO vs ROOK" bản vẽ tay nhân vật 3D (Shadow-Tran3): tiếng động + nhạc tự tổng hợp + giọng đọc đã thu (whatif/01-shadow/build/audio). -> out/sfx_tran3.wav
import re, subprocess
D_ = 72.0; src0 = open("sfx.py").read().split("\nHIT = 260")[0]; exec(re.sub(r"DUR = 44100, 30, [^\n]*", f"DUR = 44100, 30, {D_}", src0))
src = open("sfx_bay.py").read(); exec("def hum" + src.split("def hum")[1].split("\nL1, L2")[0]); exec(open("sfx_hop.py").read().split("noise = lambda")[1].join(["noise = lambda", ""]).split("# --- ROOK")[0].replace("def D(a, b): return (tm(b) - tm(a)) / FPS", ""))
tm = lambda s: s; P = lambda t, x, g=1.0: put(t * 30, x, g)
B0 = 57.54; H0 = round((B0 + .13) * 30) / 30; HT = [57.8, 58.25, 58.7]; WL = 59.2; SP = [58.35, 58.8, 59.25]
howl = lambda f, d: fade(sum(np.sin(2 * np.pi * np.cumsum(f * h * (1 + .35 * np.sin(np.pi * np.minimum(1, t_(d) / d * 1.3)) + .012 * np.sin(2 * np.pi * 5.5 * t_(d)))) / SR) / h ** 1.4 for h in (1, 2, 3, 4)), .12, .35)
bark = lambda f: S(sweep(f, f * .55, .13, .05), bp(noise(.13), 500, 2600) * env(int(.13 * SR), .002, .04) * 1.4)
def snapf(): return S(bp(noise(.05), 1800, 6500) * env(int(.05 * SR), .0004, .006) * 3, sweep(2400, 900, .05, .008))
# mở màn VS
P(.0, whoosh(.35, 300, 6000), 1.0); P(.27, boom(1.2), 1.1); P(.27, shing(), .8); P(1.2, whoosh(.3, 5000, 400), .8)
# bầy chó lửa
P(1.75, hum(0, 24, 60, 200, .03, .5), .7)
for i in range(26): P(2.0 + i * .05, fire(.5, .5), .5); P(2.0 + i * .05, thump(90, .25), .35)
P(2.0, boom(1.6), .9); P(2.3, howl(330, 1.5), .16); P(2.7, howl(262, 1.6), .14); P(3.9, fire(1.6, .6), .8); P(4.2, howl(392, 1.2), .13)
# chạm tay xuống đất, mực bóng, bóng trồi lên
P(5.5, whoosh(.5, 3000, 300), .7); P(6.9, fade(lp(noise(1.5), 300) * 3, .2, .3), .5)
P(8.42, S(sweep(62, 38, .3, .1), sweep(62, 38, .3, .1)), .9); P(8.58, boom(2.4), 1.6); P(8.58, bassdrop(2.2), 1.5); P(8.58, thump(90, .4), 1.2)
P(8.62, fade(lp(noise(5.0), 420) * (1.6 + .8 * np.sin(2 * np.pi * 3.1 * t_(5.0))), .1, 1.0), .7); P(8.6, sweep(420, 46, 2.2, .9), .5)
bub = lambda: sweep(180 + 260 * rng.random(), 420 + 500 * rng.random(), .09, .04)
for i in range(70): P(8.7 + 5.2 * rng.random(), bub(), .16)
def rise(t, g): P(t, S(sweep(70, 190, .5, .3), fade(lp(noise(.5), 700) * 2.2, .05, .2)), .7 * g); P(t + .42, np.sin(2 * np.pi * 1180 * t_(.3)) * env(int(.3 * SR), .003, .07), .16 * g)
rise(10.95, 1.5); 
for i in range(26): rise(12.0 + 1.65 * i / 26, .55)
P(13.9, boom(2.0), 1.3); P(13.9, bassdrop(1.4), 1.0); P(14.5, fade(np.tanh(2 * lp(noise(1.2), 160) * 6 * (1 + np.sin(2 * np.pi * 27 * t_(1.2)))), .1, .3), .55)
for i in range(8): P(14.5 + 1.1 * rng.random(), bark(200 + 90 * rng.random()), .3)
# xông vào, bóng tan, chó treo giữa trời
P(17.2, whoosh(.45, 300, 6000), 1.0); P(17.5, fire(2.6, .6), .8)
for i in range(46): P(17.5 + 2.4 * rng.random(), thump(70 + 50 * rng.random(), .16), .4)
for i in range(12): P(17.5 + 2.2 * rng.random(), bark(330 + 200 * rng.random()), .32)
for i in range(22): P(17.72 + .4 * i / 22, S(bp(noise(.2), 500, 4200) * env(int(.2 * SR), .004, .05), sweep(500, 120, .18, .06)), .5)
P(18.86, boom(1.0), 1.2); P(18.88, whoosh(.6, 250, 5000), 1.3); P(19.64, thump(85, .3), 1.3); P(19.64, boom(1.0), .8); P(19.95, whoosh(.7, 5000, 180), 1.2); P(20.0, fade(lp(noise(2.3), 200) * 3.4, .2, .1), .6)
for t in (20.2, 21.65): P(t, S(sweep(62, 38, .3, .1), sweep(62, 38, .3, .1)), 1.0); P(t + .22, sweep(55, 36, .25, .09), .7)
def tom_(t, g=1.0): P(t - .06, whoosh(.14, 900, 7000), .8 * g); P(t, thump(150, .16), 1.0 * g); P(t, click(), .7 * g); P(t + .05, bark(560), .3 * g)
tom_(22.2, 1.5); P(22.2, boom(1.6), 1.2); P(22.2, bassdrop(1.0), .9)
for t in (22.95, 23.55, 24.15): tom_(t, 1.3); P(t, boom(1.0), .8)
for i in range(34): tom_(22.85 + 1.75 * i / 34, .45)
for i in range(14): f = 900 + 500 * rng.random(); P(22.6 + 3.0 * rng.random(), fade(np.sin(2 * np.pi * np.cumsum(f * (1 + .35 * np.sin(np.pi * t_(.22) / .22))) / SR), .02, .08), .15)
for i in range(50): P(25.75 + .5 * i / 50, bp(noise(.12), 400, 5000) * env(int(.12 * SR), .001, .03), .45)
# phượng hoàng
P(26.5, hum(0, 24, 50, 260, .04, .7), 1.0); P(27.4, boom(3.0), 1.6); P(27.4, bassdrop(2.4), 1.2); P(27.4, fade(bp(noise(2.4), 150, 900) * np.linspace(.6, 2.6, int(2.4 * SR)), .2, .3), .9); P(27.5, fire(10.2, .95), 1.0)
sc = lambda d, f: fade(np.tanh(3 * sum(np.sin(2 * np.pi * np.cumsum(f * r * (1 + .5 * np.sin(np.pi * np.minimum(1, t_(d) / d)) + .03 * np.sin(2 * np.pi * 23 * t_(d)))) / SR) for r in (1, 1.51, 2.02))) + .4 * bp(noise(d), 1500, 6000), .06, .5)
P(31.0, sc(1.4, 620), .34); P(31.0, boom(2.4), 1.2)
for i in range(4): P(28.6 + i * 1.43, whoosh(.55, 120, 1100), 1.1)
crackle(27.6 * 30, 37.3 * 30, 150, .5); P(33.3, whoosh(1.0, 200, 5000), 1.2); P(33.4, sweep(1500, 260, 3.9, 5.0) * np.linspace(.05, .4, int(3.9 * SR)), .7); P(33.6, fade(bp(noise(3.75), 200, 1600) * np.linspace(.3, 2.8, int(3.75 * SR)), .3, .02), 1.0); P(35.6, sc(1.5, 700), .3)
P(33.36, boom(3.0), 2.2); P(33.36, crack(), 1.5); P(33.36, bassdrop(2.0), 1.4); P(33.4, fire(1.0, 1.0), 1.1); rubble(33.4 * 30, 35.0 * 30, 60, .8); glass(33.5 * 30, 34.6 * 30, 40, .4); P(34.05, thump(80, .4), 1.6); P(34.05, boom(1.4), 1.1); P(34.9, thump(80, .4), .4); P(34.9, boom(1.2), .3); P(34.95, hum(0, 73, 60, 420, .04, .9), .9); P(35.0, sweep(120, 1100, 2.35, 9) * np.linspace(0, .32, int(2.35 * SR)), .7)
for a in (17.96, 18.24, 18.5): P(a - .1, whoosh(.24, 500, 5000), 1.0); P(a - .05, fire(.3, .4), .5)
P(19.3, whoosh(.34, 400, 4000), .8); P(33.45, whoosh(.5, 400, 4500), .8); P(40.5, whoosh(.45, 400, 4500), .8)
for i in range(7): P(36.24 + i * .118, thump(95, .12), .9); P(36.24 + i * .118, bp(noise(.05), 900, 3500) * env(int(.05 * SR), .001, .012), .4)
P(37.1, whoosh(.3, 500, 6500), 1.1)
# một đấm: lặng 0,3 giây rồi nổ
P(37.4, crack(), 1.6); P(37.4, thump(130, .25), 1.5); P(37.55, boom(3.4), 2.3); P(37.55, bassdrop(2.8), 1.8); P(37.55, crack(), 1.4); P(37.55, ring(), .4); P(37.57, fire(1.6, 1.3), 1.2); P(37.60, whoosh(1.4, 7000, 200), 1.3); P(37.65, fade(lp(noise(2.6), 220) * 5, .05, 1.6), .9)
for i in range(44): t = 38.45 + 1.4 * rng.random(); P(t, thump(80 + 60 * rng.random(), .22), .5); P(t, fire(.6, .35), .5)
for t in (38.7, 39.1, 39.5): P(t, bp(noise(.3), 500, 3600) * env(int(.3 * SR), .004, .08), .7)
P(39.5, fire(3.0, .28), .8); crackle(38.5 * 30, 42.6 * 30, 90, .4)
# sàn sập, rơi xuống hang
rubble(39.2 * 30, 41.6 * 30, 90, .9); P(39.3, crack(), .8); P(39.6, crack(), .9); P(39.9, boom(3.0), 2.0); P(39.9, bassdrop(2.4), 1.5); P(40.0, whoosh(1.1, 4000, 200), 1.2); P(41.0, thump(85, .35), 1.6); P(41.0, boom(1.6), 1.2); P(41.0, fade(lp(noise(20.6), 130) * (2.2 + .6 * np.sin(2 * np.pi * .21 * t_(20.6))), 1.0, .3), .5)
OFF = 4.4; P0 = P; P = lambda t, x, g=1.0: P0(t + OFF, x, g); P(38.85, thump(90, .35), 1.0)
# im lặng: gió lạnh, tiếng búng tay
P(38.6, fade(bp(noise(18.6), 250, 900) * (.2 + .1 * np.sin(2 * np.pi * .23 * t_(18.6))), 1.5, .4), .55)
P(43.85, snapf(), 1.0); P(46.3, snapf(), 1.0)
for i in range(6): P(44.2 + i * .52, thump(120, .1), .35); P(44.2 + i * .52, bp(noise(.05), 800, 3000) * env(int(.05 * SR), .001, .012), .3)
P(47.15, bp(noise(.25), 500, 3500) * env(int(.25 * SR), .01, .08), .5); P(47.3, fire(2.8, .12), .5); P(50.0, fade(bp(noise(.45), 700, 5200), .06, .25), .9)
P(54.9, hum(0, 72, 50, 170, .05, .8), 1.0); P(56.6, sweep(200, 900, .7, 2) * np.linspace(0, .35, int(.7 * SR)), .6)
# một ngón tay
P(57.3, snapf(), 1.5); P(57.3, boom(2.2), 1.8); P(57.3, crack(), 1.3); P(57.3, bassdrop(1.8), 1.4); P(57.54, whoosh(1.5, 6000, 500), 1.2)
for h in HT: P(h + .05, boom(1.8), 1.5); P(h + .05, crack(), 1.0); rubble((OFF + h + .1) * 30, (OFF + h + 1.3) * 30, 22, .7); P(h + .05, thump(70, .35), 1.2)
P(WL, boom(2.6), 1.9); P(WL, crack(), 1.3); P(WL, bassdrop(1.6), 1.2)
for h in SP: P(h, fade(lp(noise(1.7), 260) * 5, .1, .8), .9); P(h + .42, boom(1.8), 1.1); rubble((OFF + h + .2) * 30, (OFF + h + 1.8) * 30, 34, .7)
P(WL + .05, fade(lp(noise(.9), 900) * 2.4, .01, .6), 1.0); P(61.0, S(sweep(70, 190, .6, .3), fade(lp(noise(.6), 700) * 2.2, .05, .2)), .9); [P(64.35 + .7 * i / 16, S(sweep(70, 190, .5, .3), fade(lp(noise(.5), 700) * 2.2, .05, .2)), .45) for i in range(16)]; P(63.0, thump(110, .2), .5); P(66.9, boom(1.6), .9)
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
run(1.3, 5.4, 73.4, .9); pad(5.6, 13.8, (73.4, 110, 146.8, 174.6), .3); run(13.9, 19.0, 73.4, 1.05, True); pad(19.6, 22.2, (73.4, 77.8, 110), .34); run(22.2, 26.3, 73.4, 1.0, True); run(27.4, 34.2, 69.3, 1.15, True); pad(34.3, 37.3, (69.3, 103.8, 138.6, 164.8), .5); pad(43.8, 51.4, (73.4, 110, 174.6), .16); pad(56.9, 61.6, (73.4, 77.8, 110), .26); run(62.0, 67.0, 82.4, 1.15, True)
for k, ch in enumerate(((146.8, 185, 220), (196, 246.9, 293.7), (293.7, 370, 440))): add(68.7 + k * .85, fade(sum(np.sin(2 * np.pi * f * m * t_(1.5 if k == 2 else 1)) / m for f in ch for m in (1, 2, 3)) / 4, .04, .5), .5); add(68.7 + k * .85, tom(60), .9)
fx = mix + music * .62; fx = np.tanh(fx * .6); fx /= np.abs(fx).max() / .9
# --- giọng: (câu, bắt đầu trong phim, cắt từ, tới)
VO = [(87, 1.7, 0, 3.05), (88, 5.7, 0, 1.12), (88, 7.0, 1.2, 2.55), (88, 9.0, 2.88, 4.98), (88, 11.05, 5.28, None), (89, 13.3, 0, None), ("x", 20.35, .5, 1.75), (90, 22.35, 0, None), (91, 26.6, 0, None), ("x", 32.45, 1.99, 4.85), ("x", 34.8, 5.03, 6.35), ("x", 36.4, 6.55, 7.65), ("x", 38.5, 7.82, 10.35), ("x", 41.25, 10.55, 12.08), (93, 43.8, 0, None), (94, 57.1, 0, None), (95, 59.3, 0, 6.15), (95, 67.45, 6.5, 7.5), (95, 68.75, 7.52, None)]
vo = np.zeros(N)
for n, t0, a, z in VO:
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", "out/vo_rook2.mp3" if n == "x" else f"../../whatif/01-shadow/build/audio/{n:03d}.wav", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32); x = x * (1 if n != "x" else 1.0); x = x[int(a * SR): int(z * SR) if z else None].astype(float).copy(); x *= .1 / np.sqrt((x[np.abs(x) > .01 * np.abs(x).max() * 4] ** 2).mean()); k = int(.02 * SR); x[:k] *= np.linspace(0, 1, k); x[-k:] *= np.linspace(1, 0, k); i = int(t0 * SR); m = min(len(x), N - i); vo[i:i + m] += x[:m]
e = np.sqrt(np.convolve(vo ** 2, np.ones(int(.12 * SR)) / int(.12 * SR), "same")) if False else None
w = int(.05 * SR); en = np.sqrt(np.add.reduceat(vo ** 2, np.arange(0, N, w)) / w); sp = np.convolve((en > .008).astype(float), np.ones(7) / 7, "same"); duck = np.interp(np.arange(N), np.arange(len(sp)) * w, 1 - .91 * np.minimum(1, sp * 1.4)); T_ = np.arange(N) / SR; duck = duck * np.interp(T_, [20.2, 20.4, 21.5, 21.8, 34.6, 34.8, 36.1, 36.3, 36.4, 37.3, 37.38], [1, .5, .5, 1, 1, .45, .45, 1, .5, .5, 1]); vr = np.sqrt((vo[np.abs(vo) > .01] ** 2).mean()); vo *= .17 / vr
out = fx * .62 * duck + vo; out[-int(.5 * SR):] *= np.linspace(1, 0, int(.5 * SR)); out = np.tanh(out * 1.05); out /= np.abs(out).max() / .93
with wave.open("out/sfx_tran3.wav", "wb") as q: q.setnchannels(1); q.setsampwidth(2); q.setframerate(SR); q.writeframes((out * 32767).astype(np.int16).tobytes())
sn = [round(20 * np.log10(np.sqrt((vo[int(t0 * SR):int((t0 + 1.5) * SR)] ** 2).mean()) / (np.sqrt(((fx * .62 * duck)[int(t0 * SR):int((t0 + 1.5) * SR)] ** 2).mean()) + 1e-9)), 1) for _, t0, _, _ in VO]; print("giọng trên nền (dB):", sn)
