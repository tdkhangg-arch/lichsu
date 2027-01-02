# Tiếng cho đoạn thử chuyển động (Shadow-Thu) -> out/sfx_thu.wav
s = open("sfx_lua.py").read().split("# mở màn VS")[0].replace("D_ = 67.6;", "D_ = 14.0;").replace("D_ = 72.0;", "D_ = 14.0;"); exec(s)
P(0, fade(bp(noise(14), 250, 900) * .25, .5, .8), .5); P(0, fire(14, .28), .6); P(2.65, hum(0, 14, 60, 200, .05, .5), .8); P(3.12, whoosh(.3, 400, 8000), 1.2); P(3.3, thump(120, .3), 1.2)
for i in range(20): P(3.42 + i * .082, S(thump(110 + 40 * (i % 3), .16), click()), .9); P(3.4 + i * .082, whoosh(.09, 900, 6000), .45)
P(5.15, whoosh(.35, 2500, 300), .6); P(5.55, boom(2.0), 1.8); P(5.55, crack(), 1.3); P(5.55, bassdrop(1.4), 1.2); P(5.6, whoosh(.8, 600, 7000), 1.0); P(5.98, thump(80, .3), 1.0); P(6.0, whoosh(.4, 300, 5000), .9)
P(6.6, whoosh(.3, 3000, 400), .6); P(6.95, boom(2.0), 1.8); P(6.95, crack(), 1.3); P(7.12, boom(2.2), 1.6); rubble(7.12 * 30, 8.2 * 30, 20, .6); P(7.62, thump(75, .5), 1.6); P(7.62, boom(1.0), .7); P(8.7, whoosh(.5, 800, 300), .3)
m = np.tanh(mix * .7); m /= np.abs(m).max() / .9; import subprocess
v = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', '../../whatif/01-shadow/build/audio/085.wav', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).astype(float); v *= .2 / np.sqrt((v[np.abs(v) > .01] ** 2).mean()); i0 = int(10.35 * SR); m[int(9.6 * SR):] *= .5; m[i0:i0 + len(v)] += v; m /= max(1, np.abs(m).max() / .95); m[-9000:] *= np.linspace(1, 0, 9000)
with wave.open("out/sfx_thu.wav", "wb") as q: q.setnchannels(1); q.setsampwidth(2); q.setframerate(SR); q.writeframes((m * 32767).astype(np.int16).tobytes())
