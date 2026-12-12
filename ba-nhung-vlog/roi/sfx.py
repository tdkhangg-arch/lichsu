# Hiệu ứng âm thanh tự tổng hợp cho demo con rối (không tải âm thanh nào về) + nhạc nền vui nhẹ.
# python3 sfx.py → out/sfx.wav (độ dài bằng demo, 30 fps)
import numpy as np, wave

SR = 44100
FPS, TOTAL = 30, 880
N = int(TOTAL / FPS * SR)
mix = np.zeros(N)
rng = np.random.default_rng(3)

def env(n, a=0.005, d=0.2):
    t = np.arange(n) / SR
    return np.minimum(1, t / a) * np.exp(-t / d)

def tone(freq, dur, d=0.2, kind="sin"):
    n = int(dur * SR); t = np.arange(n) / SR
    ph = 2 * np.pi * np.cumsum(np.broadcast_to(freq, n)) / SR if np.ndim(freq) else 2 * np.pi * freq * t
    w = np.sin(ph) if kind == "sin" else np.sign(np.sin(ph)) * 0.5
    return w * env(n, d=d)

def put(frame, sig, gain=0.5):
    i = int(frame / FPS * SR)
    j = min(N, i + len(sig))
    mix[i:j] += sig[: j - i] * gain

def sweep(f0, f1, dur, d=0.3):
    n = int(dur * SR)
    return tone(np.geomspace(f0, f1, n), dur, d)

ding = lambda: tone(1568, 0.8, 0.25) + 0.5 * tone(2349, 0.8, 0.18)
boing = lambda: sweep(180, 520, 0.35, 0.25) * (1 + 0.4 * np.sin(2 * np.pi * 18 * np.arange(int(0.35 * SR)) / SR))
def wood():  # tiếng cốc gỗ
    n = int(0.12 * SR); return (tone(820, 0.12, 0.03) + 0.6 * tone(1340, 0.12, 0.02) + 0.3 * rng.standard_normal(n) * env(n, d=0.01))
def drum():
    n = int(0.5 * SR); return sweep(140, 55, 0.5, 0.18) + 0.2 * rng.standard_normal(n) * env(n, d=0.03)
def whoosh():
    n = int(0.45 * SR); x = rng.standard_normal(n); t = np.arange(n) / n
    from scipy.signal import lfilter
    y = lfilter([0.08], [1, -0.92], x)
    return y * np.sin(np.pi * t) ** 2 * 3
def blip(): return sweep(900, 600, 0.12, 0.06)
def wah(): return sweep(520, 260, 0.9, 0.6) * 0.8
def tada():
    return sum(tone(f, 1.4, 0.6) for f in (523, 659, 784, 1047)) / 2

# đi vào: tiếng bước nhún
for fr in range(4, 75, 8): put(fr, wood(), 0.12)
put(100, ding(), 0.25)          # tự hào lấp lánh
put(210, drum(), 0.45)          # giận
put(252, blip(), 0.3); put(262, blip(), 0.25)  # giọt mồ hôi
put(328, whoosh(), 0.5); put(332, boing(), 0.35)  # sốc
put(400, ding(), 0.15)          # dấu hỏi
put(520, blip(), 0.3); put(535, blip(), 0.25)
put(642, boing(), 0.25)         # cười lớn
put(660, wah(), 0.3)            # khóc
put(724, wood(), 0.5); put(734, wood(), 0.5)  # Bà Nhung gõ muôi cốc cốc
put(790, tada(), 0.35)          # cả xóm vui

# nhạc nền vui nhẹ: hợp âm C–Am–F–G kiểu đàn gảy, 120 bpm
beat = 0.5
prog = [(261.6, 329.6, 392.0), (220.0, 261.6, 329.6), (174.6, 220.0, 261.6), (196.0, 246.9, 293.7)]
music = np.zeros(N)
nb = int(N / SR / beat)
for b in range(nb):
    ch = prog[(b // 4) % 4]
    i = int(b * beat * SR)
    bass = tone(ch[0] / 2, 0.45, 0.25)
    pl = tone(ch[(b * 2) % 3] * 2, 0.3, 0.12) + 0.6 * tone(ch[(b * 2 + 1) % 3] * 2, 0.3, 0.1)
    for sig, off, g in ((bass, 0, 0.5), (pl, 0, 0.3), (pl, 0.25, 0.2)):
        k = i + int(off * SR); j = min(N, k + len(sig)); music[k:j] += sig[: j - k] * g
fade = np.ones(N); fade[-SR * 2:] = np.linspace(1, 0, SR * 2)
mix += music * 0.18 * fade

mix /= max(1e-9, np.abs(mix).max()) / 0.8
with wave.open("out/sfx.wav", "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix * 32767).astype(np.int16).tobytes())
print("out/sfx.wav", round(N / SR, 2), "s")
