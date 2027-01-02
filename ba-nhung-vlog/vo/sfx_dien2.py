# Tiếng cho đoạn diễn thử nhân vật 3D (Shadow-Dien2) -> out/sfx_dien2.wav
s = open("sfx_lua.py").read().split("# mở màn VS")[0].replace("D_ = 72.0;", "D_ = 19.0;"); exec(s); import subprocess
P(0, fade(bp(noise(19), 250, 900) * .25, .5, .8), .5); P(0, fire(19, .26), .55)
for i in range(6): P(.18 + i * .37, thump(130, .09), .5); P(.18 + i * .37, bp(noise(.05), 900, 3200) * env(int(.05 * SR), .001, .012), .3)
P(3.0, hum(0, 30, 60, 260, .05, .5), .8); P(3.3, fire(1.0, .9), 1.0); P(3.32, boom(1.2), .9)
for i in range(6): P(4.2 + i * .125, thump(95, .12), .8)
for a in (5.04, 5.43, 5.88): P(a - .06, whoosh(.2, 700, 7000), 1.1); P(a, fire(.3, .5), .6)
P(5.74, whoosh(.2, 500, 3000), .4); P(6.22, whoosh(.55, 300, 5000), 1.1); P(6.95, thump(80, .3), 1.3); P(6.95, boom(.9), .6); P(7.3, whoosh(.18, 900, 3000), .4); P(7.8, sweep(900, 500, .35, .2), .12)
P(8.0, hum(0, 9, 60, 420, .04, .5), .8); P(8.32, boom(2.4), 2.3); P(8.32, crack(), 1.6); P(8.32, bassdrop(1.8), 1.6); P(8.38, whoosh(1.4, 500, 7000), 1.1)
for a in (8.54, 9.03, 9.52): P(a, boom(1.8), 1.7); P(a, crack(), 1.2); rubble(a * 30, (a + 1.4) * 30, 36, .8); glass(a * 30, (a + .8) * 30, 22, .45)
P(9.95, boom(2.4), 2.0); P(9.95, bassdrop(1.5), 1.4); P(10.07, whoosh(.14, 700, 3000), .5); P(10.19, thump(70, .4), 1.6); P(10.19, fade(lp(noise(1.15), 520) * np.linspace(6, 1.6, int(1.15 * SR)), .02, .3), 1.1); P(10.19, fade(bp(noise(1.05), 900, 4200) * np.linspace(2.2, .4, int(1.05 * SR)), .02, .3), .7); rubble(10.0 * 30, 11.6 * 30, 70, .8)
P(11.45, fade(lp(noise(3.2), 240) * 5, .2, 1.4), .9)
for a in (11.55, 11.85, 12.2): P(a + .35, boom(2.2), 1.5); rubble((a + .1) * 30, (a + 2) * 30, 46, .8)
P(12.24, whoosh(.7, 300, 6000), 1.2); P(12.26, thump(80, .25), 1.2); P(12.98, boom(2.0), 1.9); P(12.98, crack(), 1.1); P(12.98, bassdrop(1.3), 1.2); rubble(13.0 * 30, 14.0 * 30, 26, .6)
for i in range(4): P(14.2 + i * .22, thump(130, .09), .5); P(14.2 + i * .22, bp(noise(.05), 900, 3200) * env(int(.05 * SR), .001, .012), .35)
for i in range(16): P(14.35 + i * .045, bp(noise(.04), 1500, 5000) * env(int(.04 * SR), .001, .01), .2)
m = np.tanh(mix * .7); m /= np.abs(m).max() / .9
v = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', '../../whatif/01-shadow/build/audio/085.wav', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).astype(float); v *= .2 / np.sqrt((v[np.abs(v) > .01] ** 2).mean()); i0 = int(15.12 * SR); m[int(14.9 * SR):] *= .5; m[i0:i0 + len(v)] += v; m /= max(1, np.abs(m).max() / .95); m[-9000:] *= np.linspace(1, 0, 9000)
with wave.open("out/sfx_dien2.wav", "wb") as q: q.setnchannels(1); q.setsampwidth(2); q.setframerate(SR); q.writeframes((m * 32767).astype(np.int16).tobytes())
