# nghe.py: đo từng tiếng trong tieng/: dài, đỉnh, chỗ va mạnh nhất, sáng/tối, tần số nền -> bảng để chọn và canh khớp hình
import glob, subprocess, numpy as np
from concurrent.futures import ThreadPoolExecutor
SR = 44100
def do(f):
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, np.float32); w = 441; e = np.sqrt((x[:len(x) // w * w].reshape(-1, w) ** 2).mean(1)); X = np.abs(np.fft.rfft(x * np.hanning(len(x)))) ** 2; fr = np.fft.rfftfreq(len(x), 1 / SR); b = lambda a, c: 10 * np.log10(X[(fr >= a) & (fr < c)].sum() / X.sum() + 1e-9); lo = (fr > 40) & (fr < 500); on = np.argmax(e > .35 * e.max()) * .01
    return f"{f[6:-4]:12s} dài {len(x)/SR:4.1f} đỉnh {np.abs(x).max():.2f} vào {on:.2f} mạnh nhất {e.argmax()*.01:.2f} đuôi {np.sqrt((e[-20:]**2).mean())/e.max():.2f} | <120 {b(20,120):4.0f} 120-800 {b(120,800):4.0f} 0.8-4k {b(800,4000):4.0f} >4k {b(4000,20000):4.0f} | f0 {fr[lo][X[lo].argmax()]:.0f}"
with ThreadPoolExecutor(4) as ex: print("\n".join(ex.map(do, sorted(glob.glob("tieng/*.mp3")))))
