# Âm thanh tự tổng hợp cho demo đánh đấm (không tải âm thanh nào về): tiếng gió vung đòn, đấm, chặn đòn,
# bass drop + crack ở cú móc, đổ thùng, chim kêu khi choáng, nhạc trống dồn dập, nhạc thắng.
# python3 sfx.py -> out/sfx.wav (30 fps; mốc thời gian là thời gian cảnh, tm() đổi sang thời gian video có slow-motion)
import numpy as np, wave
from scipy.signal import lfilter, butter

SR, FPS, DUR = 44100, 30, 466 / 30
N = int(DUR * SR)
mix = np.zeros(N)
rng = np.random.default_rng(7)
t_ = lambda d: np.arange(int(d * SR)) / SR

def env(n, a=0.003, d=0.2):
    t = np.arange(n) / SR
    return np.minimum(1, t / a) * np.exp(-t / d)
S0, S1, SLOW = 250, 258, 3           # giống DemoVo.tsx
def tm(f): return f if f < S0 else S0 + (f - S0) * SLOW if f < S1 else f + (S1 - S0) * (SLOW - 1)
def put(frame, sig, g=1.0):
    i = int(tm(frame) / FPS * SR); j = min(N, i + len(sig)); mix[i:j] += sig[: j - i] * g
def bp(x, lo, hi):
    b, a = butter(2, [lo / (SR / 2), hi / (SR / 2)], "band"); return lfilter(b, a, x)
def lp(x, hi):
    b, a = butter(2, hi / (SR / 2)); return lfilter(b, a, x)
def sweep(f0, f1, d, dec=0.3):
    n = int(d * SR); fr = np.geomspace(f0, f1, n); return np.sin(2 * np.pi * np.cumsum(fr) / SR) * env(n, d=dec)

def S(*xs):
    n = max(len(x) for x in xs); return sum(np.pad(x, (0, n - len(x))) for x in xs)

def whoosh(d=0.35, lo=300, hi=3000, g=1.0):
    n = int(d * SR); x = rng.standard_normal(n); t = np.arange(n) / n
    y = np.zeros(n); k = 8
    for i in range(k):                      # dải lọc trượt từ thấp lên cao
        s, e = i * n // k, (i + 1) * n // k
        f = lo + (hi - lo) * (i / k)
        y[s:e] = bp(x, max(80, f * 0.6), min(SR / 2 - 100, f * 1.4))[s:e]
    return y * np.sin(np.pi * t) ** 1.5 * 2.2 * g
def thump(f0=110, d=0.25):  return sweep(f0, 40, d, 0.09) * 1.4 + 0.3 * lp(rng.standard_normal(int(d * SR)), 900) * env(int(d * SR), d=0.03)
def click(d=0.05):          n = int(d * SR); return bp(rng.standard_normal(n), 1500, 7000) * env(n, 0.0005, 0.008) * 2
def clack():                return S(click(0.08) * 1.2, sweep(900, 600, 0.12, 0.03) * 0.6, thump(160, 0.15) * 0.6)
def crack():                n = int(0.5 * SR); return bp(rng.standard_normal(n), 800, 9000) * env(n, 0.0005, 0.06) * 2.5
def bassdrop(d=1.6):        return sweep(90, 30, d, 0.7) * 1.6
def ring(f=2600, d=1.4):    return (np.sin(2 * np.pi * f * t_(d)) + 0.5 * np.sin(2 * np.pi * f * 1.5 * t_(d))) * env(int(d * SR), 0.01, 0.5) * 0.25
def shing():                return (sum(np.sin(2 * np.pi * f * t_(0.9)) for f in (2800, 4200, 5600)) / 3) * env(int(0.9 * SR), 0.002, 0.25) * 0.6
def step():                 return S(thump(130, 0.08) * 0.5, click(0.03) * 0.3)
def wood():                 return S(sweep(700 + rng.random() * 500, 400, 0.12, 0.03) * 0.8, click(0.04) * 0.5)
def tweet():
    n = int(0.12 * SR); fr = 2600 + 900 * np.sin(np.linspace(0, 3 * np.pi, n)); return np.sin(2 * np.pi * np.cumsum(fr) / SR) * env(n, 0.005, 0.06) * 0.35
def cymbal(d=1.8):          n = int(d * SR); return bp(rng.standard_normal(n), 3000, 12000) * env(n, 0.002, 0.5) * 0.9
def pop():                  return sweep(500, 1200, 0.1, 0.04) * 0.8

HIT = 260
put(10, bassdrop(0.8), 0.7); put(8, whoosh(0.3, 400, 5000), 0.7); put(10, crack(), 0.4)        # chữ đập vào
put(45, shing(), 0.7)                                                                             # cận mắt
for k in range(5): put(78 + 6.5 * k, step(), 0.9); put(80.8 + 6.5 * k, step(), 0.7)                       # chạy
put(78, whoosh(1.0, 200, 1800), 0.5)
put(114, whoosh(0.2, 500, 4000), 0.6); put(118, clack(), 1.0); put(118, thump(), 0.6)              # chặn đòn
put(126, whoosh(0.18, 700, 5000), 0.8); put(129, thump(140, 0.2), 0.8); put(129, click(), 0.8)      # đấm 1
put(130, whoosh(0.5, 300, 2000), 0.5)                                                              # né ngửa
put(138, whoosh(0.18, 700, 5000), 0.8); put(141, thump(140, 0.2), 0.9); put(141, click(), 0.9)      # đấm 2
put(166, whoosh(0.4, 250, 4000), 1.0)                                                              # đá vòng cầu
put(176, thump(90, 0.3), 0.6)
# gồng lực: tiếng ù dâng cao dần
n = int((tm(S0) - 200) / FPS * SR); tt = np.arange(n) / SR
fr = np.linspace(55, 140, n); hum = (np.sin(2 * np.pi * np.cumsum(fr) / SR) + 0.4 * np.sin(4 * np.pi * np.cumsum(fr) / SR)) * np.linspace(0.05, 0.6, n)
hum += bp(rng.standard_normal(n), 2000, 8000) * np.linspace(0, 0.25, n)
put(200, hum, 0.8)
# slow-motion: tụt hẳn còn tiếng tim đập và hơi gió kéo dài, rồi mới nổ
for k in (250.3, 252.8, 255.3): put(k, sweep(62, 38, 0.3, 0.1), 1.3)
put(251, whoosh(0.85, 150, 900), 0.45)
put(HIT - 2, whoosh(0.16, 800, 8000), 1.0)
for k in range(9): put(214 + k * 4 + rng.random() * 2, bp(rng.standard_normal(1800), 2500, 9000) * env(1800, 0.0005, 0.01), 0.7)   # tia điện
put(45, whoosh(0.25, 500, 6000), 0.8); put(52, thump(90, 0.3), 0.7)                               # chia đôi màn hình
for k in range(9): put(HIT + 10 + k * 3 + rng.random() * 2, thump(150 + rng.random() * 120, 0.12), 0.35)   # đá rơi
put(HIT, bassdrop(1.8), 1.3); put(HIT, crack(), 1.2); put(HIT, thump(120, 0.4), 1.2); put(HIT, ring(), 0.8)   # CÚ MÓC
put(HIT + 3, whoosh(1.2, 2500, 300), 0.9)                                                        # văng đi
put(300, bassdrop(0.9), 0.9); put(300, thump(80, 0.4), 1.0); put(300, crack(), 0.6)               # đâm vào thùng
for k in range(10): put(302 + k * 2.4 + rng.random() * 2, wood(), 0.7)
for k in range(8): put(306 + k * 8, tweet(), 0.9); put(309 + k * 8, tweet(), 0.7)                 # chim kêu choáng
put(332, bassdrop(0.7), 0.8); put(332, cymbal(), 0.6)                                             # K.O.
for fr in range(382, 401, 6): put(fr, step(), 0.6); put(fr + 3, step(), 0.5)
put(410, pop(), 0.9); put(410, clack(), 0.5)                                                      # đập tay

# ---- nhạc: trống dồn dập (0–200), ù khi gồng lực, nhạc thắng (330–450) ----
music = np.zeros(N); bpm = 150; beat = 60 / bpm
def tom(f=90, d=0.3): return sweep(f, f * 0.6, d, 0.12)
def hat(): n = int(0.05 * SR); return bp(rng.standard_normal(n), 6000, 12000) * env(n, 0.001, 0.015) * 0.5
for b in range(int(200 / FPS / beat * 2)):
    tt0 = b * beat / 2; i = int(tt0 * SR)
    pat = b % 8
    sig = (tom(70, 0.35) * 1.2 if pat in (0, 3, 6) else 0) if pat in (0, 3, 6) else None
    for s_, g in ((tom(70, 0.35), 1.0) if pat in (0, 3, 6) else (None, 0), (tom(140, 0.2), 0.6) if pat in (2, 5) else (None, 0), (hat(), 0.6)):
        if s_ is None: continue
        j = min(N, i + len(s_)); music[i:j] += s_[: j - i] * g
# dàn dây ngắn căng thẳng (nốt thấp lặp)
for b in range(int(200 / FPS / beat)):
    i = int(b * beat * SR); f0 = [110, 110, 116.5, 103.8][b // 4 % 4]
    s_ = lp(np.sign(np.sin(2 * np.pi * f0 * t_(beat * 0.9))), 1200) * env(int(beat * 0.9 * SR), 0.01, 0.25) * 0.35
    j = min(N, i + len(s_)); music[i:j] += s_[: j - i]
# nhạc thắng: hợp âm trưởng
for k, (start, chord) in enumerate([(332, (261.6, 329.6, 392)), (362, (293.7, 370, 440)), (392, (329.6, 415.3, 493.9)), (418, (349.2, 440, 523.3))]):
    d = 1.1 if k < 3 else 1.3; i = int(tm(start) / FPS * SR)
    s_ = sum(np.sin(2 * np.pi * f * t_(d)) + 0.3 * np.sin(4 * np.pi * f * t_(d)) for f in chord) / 3 * env(int(d * SR), 0.02, 0.6) * 0.5
    j = min(N, i + len(s_)); music[i:j] += s_[: j - i]
fade = np.ones(N); fade[-int(0.8 * SR):] = np.linspace(1, 0, int(0.8 * SR))
mix += music * 0.55 * fade

mix = np.tanh(mix * 0.9)                    # nén mềm để cú đánh có lực mà không vỡ tiếng
mix /= np.abs(mix).max() / 0.9
with wave.open("out/sfx.wav", "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
print("out/sfx.wav", DUR, "s")
