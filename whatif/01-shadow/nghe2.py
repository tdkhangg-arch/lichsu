# nghe2.py: ghép giọng cả phim bản 2 theo đúng mốc -> out/MINKU-The-Shadow-giong-doc-ban-2.mp3 (trận Rook dùng tiếng phim đã trộn)
import subprocess, numpy as np, os
from script2 import timed2, fmt
from thu2 import ma
SR = 44100; O, T = timed2(); x = np.zeros((int((T + 2) * SR), 2), np.float32); V = "../../ba-nhung-vlog/vo/out/sfx_tran4.wav"; thieu = []
def doc(f, ch): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", str(ch), "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
for c in O:
    for t, d, r in c[4]:
        i = int((t + .12) * SR)
        if r["ai"] == "*": y = doc(V, 2).reshape(-1, 2) * .8
        else:
            f = f"build/audio2/{ma(r['en'])}.wav" if r["cu"] is None else f"build/audio/{r['cu']:03d}.wav"
            if not os.path.exists(f): thieu.append(r["en"]); continue
            y = doc(f, 1); y = y * (.13 / np.sqrt((y[np.abs(y) > .04 * np.abs(y).max()] ** 2).mean())); y = np.stack([y, y], 1)
        n = min(len(y), len(x) - i); x[i:i + n] += y[:n]
x /= max(1, np.abs(x).max() / .97); os.makedirs("out", exist_ok=True); subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-b:a", "128k", "out/MINKU-The-Shadow-giong-doc-ban-2.mp3"], input=x.tobytes(), check=True); print("dài", fmt(T), "| thiếu", thieu)
