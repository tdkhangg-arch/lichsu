"""Tách chuỗi tiếng thành từng tiếng riêng: in vị trí và độ to, lưu amnhac/mau/TEN_k.npy (44,1 kHz, stereo)"""
import numpy as np, subprocess, sys, os
os.chdir(os.path.dirname(os.path.abspath(__file__))); os.makedirs("mau", exist_ok=True); SR = 44100
def doc(f): return np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", f, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"]), np.float32).reshape(-1, 2).copy()
for t in sys.argv[1:]:
    y = doc(f"fx/{t}.mp3"); w = 441; e = np.sqrt((y[:len(y) // w * w].reshape(-1, w, 2) ** 2).mean((1, 2))); d = 20 * np.log10(e + 1e-6); dinh = d.max(); L = []; i = 0; on = d > dinh - 26; k = 0
    while i < len(d):
        if on[i]:
            j = i; hut = 0
            while j < len(d) and hut < 18: hut = 0 if on[j] else hut + 1; j += 1
            if j - i > 12: L.append((i, j))
            i = j
        else: i += 1
    F = np.abs(np.fft.rfft(y.mean(1))) ** 2; q = np.fft.rfftfreq(len(y), 1 / SR); c = np.cumsum(F) / F.sum()
    print(t, "%.1fs bw95 %d:" % (len(y) / SR, q[np.searchsorted(c, .95)]), " ".join("%.2f-%.2f(%d)" % (a / 100, b / 100, d[a:b].max() - dinh) for a, b in L))
    for k, (a, b) in enumerate(L): z = y[max(0, a * w - 441):min(len(y), b * w + 4410)].copy(); n = min(4000, len(z)); z[-n:] *= np.linspace(1, 0, n)[:, None]; np.save(f"mau/{t}_{k}.npy", z / np.abs(z).max())
