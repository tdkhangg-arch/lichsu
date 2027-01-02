"""Phối cuối cả phim: lời dẫn + tiếng động (đã vá) + nhạc nền + lớp điện ảnh -> vo/out/phim/tieng-cuoi.wav
Nhạc tự nhường lời dẫn và cú đánh, tắt hẳn ở các khoảng lặng có chủ ý. python3 amnhac/phoi.py"""
import numpy as np, os, sys, wave, subprocess
from concurrent.futures import ThreadPoolExecutor
from scipy.signal import butter, sosfilt, sosfiltfilt
from scipy.ndimage import maximum_filter1d, minimum_filter1d, uniform_filter1d
G0 = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(G0); sys.path.insert(0, "amnhac"); import vaxiu as X
SR = 44100; db = lambda g: 10 ** (g / 20); CUOI = 1574.774
BD = {0: 0, 1: 64.65, 2: 132.255, 3: 194.271, 4: 263.989, 5: 315.594, 6: 368.010, 7: 527.327, 8: 594.143, 9: 669.749, 10: 684.199, 11: 781.882, 12: 787.299, 13: 868.649, 14: 960.271, 15: 963.587, 16: 1037.354, 17: 1114.965, 18: 1191.871, 19: 1282.621, 20: 1399.771, 21: 1496.774}
PHAN = [(0, "modau", 0, None), (1, "c1", 0, None), (2, "c2", 0, None), (3, "c3", 0, None), (4, "c4", 0, None), (5, "c5", 0, None), (6, "c6b", 0, None), (7, "c7", 0, None), (8, "c8", 0, None), (9, "noi", 0, 14.45), (10, "tran4", 0, None), (11, "noi", 14.45, 19.88), (12, "bram2", 0, 81.35), (13, "isolde3", 0, None), (14, "bram2", 81.35, 84.68), (15, "wren2", 0, None), (16, "tatca", 0, None), (17, "cas1", 0, None), (18, "cas2", 0, None), (19, "cas3", 0, None), (20, "c15", 0, None), (21, "c16", 0, None)]
# tiếng động từng phần to nhỏ thêm bớt (dB)
FXDB = {0: 1, 1: 3, 2: 2, 3: 4, 4: 1, 5: 2, 6: 0, 7: 2, 8: 1.5, 9: 0, 10: -2, 11: 0, 12: -2.5, 13: -1, 14: 0, 15: 0, 16: -.5, 17: -4, 18: -2.5, 19: -1, 20: 4, 21: 5}
# (phần, từ giây, bản nhạc, lấy từ giây, dài, dB, vào dần, ra dần)
NHAC = [
 (0, .2, "modau", 0, 63.9, 0, 1.5, 1.0),
 (1, 0, "kydieu", 0, 24.2, 0, .6, 2.5), (1, 23.9, "kydieu", 29.4, 12.6, 1, 1.0, .05), (1, 41.3, "modau", 14, 6.5, -5, 1.0, 1.5), (1, 47.2, "buon", 0, 20.2, 1, .8, 1.5),
 (2, 0, "kydieu", 34.3, 7.4, 1, .05, .6), (2, 7.6, "vanac", 0, 4.75, 1, .2, .08), (2, 16.5, "vanac", 10, 7.0, 1, .3, .6), (2, 23.5, "isolde", 88 - 44, 8.6, -2, .8, .8), (2, 32.0, "wren", 0, 8.6, 1, .3, .4), (2, 40.6, "cassian", 0, 10.0, 0, .6, 1.0), (2, 50.2, "buon", 20, 11.6, 1, .8, 1.2),
 (3, .1, "phanboi", 4, 9.3, 0, .8, .25), (3, 9.5, "runngu", 0, 27.6, 1, 1.2, 1.8), (3, 37.4, "len", 0, 13.0, 0, .5, 1.2), (3, 50.3, "runngu", 41, 3.6, 0, .8, .5), (3, 53.5, "len", 13, 16.0, 0, .3, .8),
 (4, .2, "cassian", 0, 13.5, -1, 1.5, 4), (4, 10.0, "phanboi", 8.15, 22.33, 2, 5, .03), (4, 35.45, "daubong", 0, 6.9, 1, .05, .9), (4, 42.0, "runngu", 41, 8.4, 2, .8, .05),
 (5, .3, "dayvuc", 0, 52.0, 0, 1.5, .8),
 (6, .2, "luyen", 0, 59.4, 0, 1.0, .5), (6, 59.75, "daubong", 0, 47.0, 1, .05, 1.8), (6, 107.3, "runngu", 24, 7.5, 0, 1.2, 1.8), (6, 112.0, "cas3len", 22.3, 14.3, 3, 2.5, .04), (6, 130.9, "nui", 0, 28.3, 5, .8, 1.0),
 (7, .2, "trove", 0, 16.6, 1, .5, 1.2), (7, 16.3, "cassian", 0, 14.4, 0, .8, 1.0), (7, 30.4, "phanboi", 15.9, 14.6, 2, 1.0, .04), (7, 56.6, "trove", 20, 10.1, 2, .05, .8),
 (8, .1, "kydieu", 29.5, 12.4, 0, .5, 1.5), (8, 17.0, "phanboi", 0, 6.0, -3, 1.5, 1.0), (8, 23.6, "trove", 4, 4.0, 1, .3, .05), (8, 31.7, "buon", 6, 3.0, 0, .5, .5), (8, 33.2, "cas3len", 22.7, 13.8, 3, 1.5, .04), (8, 50.9, "phanboi", 0, 16.0, 0, 1.0, .6), (8, 67.1, "trove", 24, 8.45, 2, .3, .2),
 (9, 0, "rook", 0, 14.45 + 63.4, 0, .1, .5), (10, 64.2, "trove", 6, 20.0, -1, 1.0, .3), (10, 84.2, "rook", 78, 8.5, 1, .03, 1.5), (10, 91.5, "modau", 30, 6.1, -2, .8, .6),
 (12, .1, "bram", 0, 80.9, 0, .5, 2.0),
 (13, .1, "isolde", 0, 91.3, 0, .6, 1.5),
 (14, .05, "wren", 0, 73.5, 0, .5, 2.0),
 (16, 0, "tatca", 6, 70.6, 1, .4, 1.5), (16, 71.8, "cas1", 24, 5.75, 0, .1, .5),
 (17, .1, "cas1", 0, 76.5, 0, .3, .5),
 (18, .1, "cas2", 0, 59.6, 0, .1, 1.5), (18, 61.0, "runngu", 41, 9.9, 3, 1.0, .05), (18, 76.3, "buon", 0, 14.3, 1, .8, 1.0),
 (19, .1, "phanboi", 12.3, 18.2, 2, .8, .03), (19, 26.0, "cas3len", 0, 36.8, 3, .1, .04), (19, 62.9, "cas3ket", 0, 27.6, 1, .01, 1.5), (19, 89.0, "cas3ket", 26.1, 12.0, 4, 1.5, 1.2), (19, 100.3, "nui", 0, 16.7, -2, .05, .8),
 (20, .2, "phanboi", 0, 9.8, -1, 1.0, .5), (20, 9.9, "cas2", 0, 9.9, 0, .1, .8), (20, 20.9, "phanboi", 17.4, 13.0, 2, .8, .04), (20, 39.7, "nhanchung", 0, 36.9, 4, 1.0, 1.5), (20, 76.4, "trove", 22, 14.2, 0, .4, 1.0), (20, 90.9, "vanac", 20, 5.9, 0, .3, .6),
 (21, .1, "kydieu", 0, 11.2, 0, .5, 1.5), (21, 11.3, "buon", 0, 15.0, 0, 1.0, 1.5), (21, 31.7, "ket", 0, 18.6, 2, 1.0, 1.5), (21, 49.9, "kydieu", 12, 6.1, 0, .6, .1), (21, 58.0, "runngu", 41, 13.4, 1, 1.0, .6), (21, 71.5, "kydieu", 35.5, 6.4, 2, .15, .5)]
# lớp điện ảnh: (phần, giây, mẫu, số, dB). riser: giây là lúc DỨT, mẫu kết thúc đúng lúc đó
DA = [(0, 42.35, "riser1", 0, -7), (0, 57.8, "riser2", 0, -4), (0, 57.85, "braam", 0, -4), (0, 59.9, "hit1", 0, -5), (0, 61.9, "hit2", 0, -3), (0, 15.2, "braam", 1, -11), (1, 59.7, "hit3", 0, -9), (2, 50.2, "hit1", 0, -14), (3, 5.9, "braam", 2, -8), (4, 32.35, "riser1", 0, -6), (4, 33.0, "hit2", 0, -5), (4, 35.95, "braam", 0, -5), (4, 50.45, "hit1", 0, -5),
 (5, 37.0, "braam", 1, -5), (5, 51.0, "hit3", 0, -7), (6, 25.85, "hit1", 0, -5), (6, 71.7, "hit2", 0, -5), (6, 101.9, "hit3", 0, -4), (6, 105.8, "riser2", 0, -6), (6, 126.3, "riser1", 0, -2), (6, 126.45, "hit1", 0, 0), (6, 129.5, "braam", 0, 0), (6, 129.55, "no", 1, 0),
 (7, 48.3, "riser1", 0, -5), (7, 48.52, "hit2", 0, -3), (7, 50.6, "no", 2, -2), (7, 56.6, "braam", 1, -5), (8, 43.3, "braam", 2, -5), (8, 46.9, "riser2", 0, -4), (8, 47.0, "hit1", 0, -2), (8, 49.5, "no", 3, -5), (8, 73.1, "braam", 0, -5),
 (9, 1.8, "hit3", 0, -6), (9, 5.4, "no", 2, -6), (10, 46.0, "riser1", 0, -8), (10, 62.0, "hit1", 0, -5), (10, 84.5, "braam", 1, -5), (12, .6, "braam", 0, -4), (12, 13.5, "hit1", 0, -4), (12, 28.1, "hit2", 0, -5), (12, 48.4, "riser1", 0, -5), (12, 48.7, "hit3", 0, -4), (12, 53.7, "riser2", 0, -4), (12, 53.8, "braam", 2, -2), (12, 67.3, "hit1", 0, -3),
 (13, 5.8, "braam", 1, -5), (13, 14.5, "hit2", 0, -6), (13, 29.2, "hit3", 0, -5), (13, 75.1, "riser2", 0, -5), (13, 75.2, "hit1", 0, -4), (13, 86.3, "braam", 0, -5), (14, .05, "braam", 2, -9), (15, 19.1, "hit2", 0, -5), (15, 25.4, "hit1", 0, -4), (15, 51.7, "riser1", 0, -5), (15, 51.8, "braam", 1, -4), (15, 56.3, "hit3", 0, -4),
 (16, 10.2, "braam", 0, -6), (16, 49.4, "riser2", 0, -6), (16, 57.9, "riser1", 0, -3), (16, 58.0, "hit1", 0, -1), (16, 58.02, "no", 1, -2), (16, 72.5, "braam", 2, -3), (17, 13.0, "riser2", 0, -5), (17, 17.4, "hit2", 0, -4), (17, 22.6, "hit3", 0, -4), (17, 45.2, "tiasang", 0, -4), (17, 48.6, "hit1", 0, -4), (17, 51.0, "tiasang", 1, -4), (17, 69.3, "braam", 0, -4),
 (18, 3.4, "tiasang", 2, -3), (18, 21.8, "hit2", 0, -4), (18, 29.8, "hit3", 0, -4), (18, 41.1, "riser1", 0, -5), (18, 41.2, "braam", 1, -3), (18, 59.1, "tiasang", 0, -1), (18, 70.7, "riser2", 0, -4), (18, 70.8, "chuong", 0, -1), (18, 74.2, "no", 0, -3),
 (19, 13.1, "braam", 0, -5), (19, 18.35, "riser1", 0, -5), (19, 46.6, "hit2", 0, -5), (19, 53.9, "chuong", 1, -3), (19, 62.75, "riser2", 0, -1), (19, 62.9, "braam", 2, 1), (19, 62.95, "no", 1, 1), (19, 64.3, "set", 0, -3), (19, 66.2, "hit1", 0, 1), (19, 66.25, "chuong", 2, 0), (19, 73.3, "hit3", 0, -3), (19, 100.3, "hit2", 0, -3),
 (20, 22.65, "riser1", 0, -7), (20, 22.7, "hit2", 0, -6), (20, 34.9, "hit3", 0, -8), (20, 56.5, "braam", 2, -8), (20, 69.1, "hit1", 0, -9), (8, 28.1, "cuoiarena", 0, -3), (0, 4.6, "cuoiarena", 0, -11), (2, 11.3, "cuoitruong", 0, -12), (2, 35.9, "votay", 0, -8), (2, 47.2, "cuoitruong", 0, -9), (21, 56.0, "cuoitruong", 0, -7), (10, 63.2, "reo", 0, -11), (12, 75.6, "reo", 0, -8), (13, 86.9, "reo", 0, -8), (16, 61.2, "reo", 0, -6), (19, 102.6, "reo", 0, -7), (19, 109.0, "reo", 0, -9), (8, 42.4, "ongo", 0, -5), (16, 9.0, "ongo", 1, -9),
 (21, 72.0, "hit2", 0, -5), (21, 76.7, "hit3", 0, -5)]
# chỗ muốn nhạc lùi thêm (phần, từ, tới, dB)
LUI = [(18, 44.0, 57.5, -5), (13, 32.5, 45.0, -5), (13, 57.5, 63.5, -5), (15, 41.0, 46.0, -6), (16, 24.0, 30.0, -4), (19, 78.0, 92.0, -2), (17, 65.5, 67.5, -4)]
M = int(CUOI * SR); T = lambda p, s: int((BD[p] + s) * SR)
def doc(n):
    y = np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", f"amnhac/nhac/{n}.mp3", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"]), np.float32).reshape(-1, 2).astype(np.float32)
    w = SR; e = np.sqrt((y[:len(y) // w * w].reshape(-1, w, 2) ** 2).mean((1, 2))); return y / np.percentile(e, 75) * db(-20)       # mọi bản cùng độ to
def chay():
    vo, fx, mu, da = (np.zeros((M, 2), np.float32) for _ in range(4)); lang = np.ones(M, np.float32)
    for p, t, a, b in PHAN:
        z = np.load(f"stem/{t}.npz"); i0 = int(a * SR); i1 = int(b * SR) if b else len(z["vo"]); i = T(p, 0); n = min(i1 - i0, M - i); f = z["fx"][i0:i0 + n].copy()
        if b or t in ("noi",): k = int(.02 * SR); f[-k:] *= np.linspace(1, 0, k)[:, None]
        vo[i:i + n] += z["vo"][i0:i0 + n]; fx[i:i + n] += f * db(FXDB[p]); l = np.interp(np.arange(n) + i0, np.arange(len(z["lang"])) * 441, z["lang"]); lang[i:i + n] = l
    with ThreadPoolExecutor(4) as ex: kho = dict(zip(sorted({c[2] for c in NHAC}), ex.map(doc, sorted({c[2] for c in NHAC}))))
    for p, t, n, a, d, g, vao, ra in NHAC:
        y = kho[n][int(a * SR):int((a + d) * SR)].copy(); L = len(y); k = max(1, int(vao * SR)); y[:k] *= np.sin(np.linspace(0, np.pi / 2, k))[:, None]; k = max(1, int(ra * SR)); y[-k:] *= np.cos(np.linspace(0, np.pi / 2, k))[:, None]; i = T(p, t); L = min(L, M - i); mu[i:i + L] += y[:L] * db(g + (5 if 9 <= p <= 19 and n != 'runngu' else 0))
        if L < d * SR - 2000: print("thiếu nhạc", n, p, t, round(d - L / SR, 2))
    for p, t, n, k, g in DA:
        if n.startswith(("riser", "hit")): y, o = X.mau(n, 0)
        else: y, o = X.mau(n, k, n not in ('reo', 'votay', 'cuoiarena', 'cuoitruong', 'ongo'))
        tl = {'reo': 11, 'votay': 4.6, 'cuoiarena': 3.9, 'cuoitruong': 2.8, 'ongo': 2.6}.get(n, 6); nguoi = n in ('reo', 'votay', 'cuoiarena', 'cuoitruong', 'ongo', 'vonhip'); y = y[:int(tl * SR) + (0 if nguoi else o)].copy(); o = 0 if nguoi else o; q = min(len(y), int(.8 * SR)); y[:2000] *= np.linspace(0, 1, 2000)[:, None] if nguoi else 1; y[-q:] *= (np.linspace(1, 0, q)[:, None] if not n.startswith('riser') else 1)
        i = T(p, t) - (len(y) - 4410 if n.startswith("riser") else o); a = max(0, -i); i += a; y = y[a:]; L = min(len(y), M - i); da[i:i + L] += y[:L] * db(g)
    # nhạc nhường lời dẫn
    w = 441; E = lambda y: np.sqrt((y[:M // w * w].reshape(-1, w, 2) ** 2).mean((1, 2))); noi = (E(vo) > .012).astype(float); noi = maximum_filter1d(noi, 45); noi = uniform_filter1d(noi, 30); fe = E(fx + da); fe = maximum_filter1d(fe, 9); fe = uniform_filter1d(fe, 12)
    gm = db(-7.5 * noi) * db(-4 * np.clip((20 * np.log10(fe + 1e-6) + 17) / 12, 0, 1))
    for p, a, b, g in LUI: i, j = int((BD[p] + a) * 100), int((BD[p] + b) * 100); q = np.ones(len(gm)); q[i:j] = db(g); gm *= uniform_filter1d(q, 120)
    up = lambda z: np.interp(np.arange(M), np.arange(len(z)) * w + w / 2, z).astype(np.float32); G = up(gm) * np.minimum(1, lang * 1.05) ** 1.0
    nd = np.interp(np.arange(M), [int(BD[p] * SR) for p in range(22)], [7. if p == 9 else 4.5 if 10 <= p <= 19 else 1.5 for p in range(22)]); fx *= (10 ** (-nd * up(noi) / 20)).astype(np.float32)[:, None]; del nd
    giua = sosfilt(butter(1, [900 / (SR / 2), 4200 / (SR / 2)], "band", output="sos"), mu, axis=0).astype(np.float32); mu -= giua * (.45 * up(noi))[:, None]; mu *= G[:, None]      # khoét chỗ cho giọng
    mu = sosfilt(butter(2, 28 / (SR / 2), "high", output="sos"), mu, axis=0).astype(np.float32); da *= db(-4 * up(noi))[:, None]
    out = (vo * db(1.0) + fx + mu + da * .9) * db(1.1); out = sosfilt(butter(2, 24 / (SR / 2), "high", output="sos"), out, axis=0)
    # cân cả phim: đoạn rất to kéo xuống nhẹ, giữ nguyên tương phản
    e = np.sqrt(uniform_filter1d((out ** 2).mean(1)[::441], 300)); g = np.clip(db(-9.5) / (e + 1e-6), db(-5), 1.0) ** .75; out *= np.interp(np.arange(M), np.arange(len(g)) * 441, uniform_filter1d(g, 200))[:, None]
    dinh = maximum_filter1d(np.abs(out).max(1), 265); g = np.minimum(1, .80 / (dinh + 1e-9)); g = minimum_filter1d(g, 265); g = uniform_filter1d(g, 265); out *= g[:, None]                  # chặn đỉnh nhìn trước
    for n, y in (("tieng-cuoi", out), ("nhac-rieng", mu)):
        with wave.open(f"vo/out/phim/{n}.wav", "wb") as q: q.setnchannels(2); q.setsampwidth(2); q.setframerate(SR); q.writeframes((np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes())
    r = lambda y, a, b: 20 * np.log10(np.sqrt((y[a:b] ** 2).mean()) + 1e-6)
    for p, t, a, b in PHAN:
        i = T(p, 0); j = T(p + 1, 0) if p < 21 else M; v = up(noi)[i:j] > .9; I = np.arange(i, j)[v]; nn = np.arange(i, j)[up(noi)[i:j] < .1]
        R = lambda y, I: 20 * np.log10(np.sqrt((y[I] ** 2).mean()) + 1e-6) if len(I) else -99
        print(f"{p:2d} {t:8s} ra {r(out, i, j):6.1f} | lúc nói: giọng {R(vo, I):6.1f} nhạc {R(mu, I):6.1f} động {R(fx, I):6.1f} | lúc không nói: nhạc {R(mu, nn):6.1f} động {R(fx, nn):6.1f}")
if __name__ == "__main__": chay()
