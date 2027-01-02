# Tiếng cho đoạn diễn thử nhân vật 3D (Shadow-Dien) -> out/sfx_dien.wav
s = open("sfx_lua.py").read().split("# mở màn VS")[0].replace("D_ = 72.0;", "D_ = 15.0;"); exec(s); import subprocess
P(0, fade(bp(noise(15), 250, 900) * .25, .5, .8), .5); P(0, fire(15, .26), .55)
for i in range(6): P(.18 + i * .37, thump(130, .09), .5); P(.18 + i * .37, bp(noise(.05), 900, 3200) * env(int(.05 * SR), .001, .012), .3)
P(3.0, hum(0, 30, 60, 260, .05, .5), .8); P(3.3, fire(1.0, .9), 1.0); P(3.32, boom(1.2), .9)
for i in range(6): P(4.2 + i * .125, thump(95, .12), .8)
for a in (5.04, 5.43, 5.88): P(a - .06, whoosh(.2, 700, 7000), 1.1); P(a, fire(.3, .5), .6)
P(5.74, whoosh(.2, 500, 3000), .4); P(6.22, whoosh(.55, 300, 5000), 1.1); P(6.95, thump(80, .3), 1.3); P(6.95, boom(.9), .6); P(7.3, whoosh(.18, 900, 3000), .4); P(7.8, sweep(900, 500, .35, .2), .12)
P(8.05, hum(0, 9, 60, 420, .04, .5), .8); P(8.32, boom(2.2), 2.1); P(8.32, crack(), 1.5); P(8.32, bassdrop(1.6), 1.4); P(8.4, whoosh(.6, 600, 7000), 1.0); P(8.86, thump(75, .4), 1.6); P(8.86, boom(1.0), .8); P(8.9, bp(noise(.5), 400, 3000) * env(int(.5 * SR), .01, .18), .7)
for i in range(4): P(10.05 + i * .24, thump(130, .09), .45)
for i in range(16): P(10.3 + i * .05, bp(noise(.04), 1500, 5000) * env(int(.04 * SR), .001, .01), .18)
m = np.tanh(mix * .7); m /= np.abs(m).max() / .9
v = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', '../../whatif/01-shadow/build/audio/085.wav', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).astype(float); v *= .2 / np.sqrt((v[np.abs(v) > .01] ** 2).mean()); i0 = int(11.15 * SR); m[int(10.6 * SR):] *= .45; m[i0:i0 + len(v)] += v; m /= max(1, np.abs(m).max() / .95); m[-9000:] *= np.linspace(1, 0, 9000)
with wave.open("out/sfx_dien.wav", "wb") as q: q.setnchannels(1); q.setsampwidth(2); q.setframerate(SR); q.writeframes((m * 32767).astype(np.int16).tobytes())
