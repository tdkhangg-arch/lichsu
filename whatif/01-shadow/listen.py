# Bản nghe thử cả phim: ghép build/audio theo thứ tự, cân âm lượng theo từng đoạn thu, hiện tên vai + phụ đề Việt.
import os, sys, subprocess, textwrap, re, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from cut_voices import rows, CH, BATCH, OUT
from voices import CAST
from concurrent.futures import ThreadPoolExecutor
F = lambda s, b=1: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf" % ("-Bold" if b else ""), s)
COL = dict(N="#ffffff", Y="#5fb0ff", S="#4af5a0", C="#ffd24a", B="#c39bff", W="#ff6b8a", P="#a8d08d", H="#ffb37a", K="#ffe9a8")
def pcm(j): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", OUT + f"{j:03}.wav", "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
def lufs(x): return float(re.findall(r"I:\s+(\S+) LUFS", subprocess.run(["ffmpeg", "-f", "f32le", "-ar", "48000", "-ac", "1", "-i", "-", "-af", "ebur128", "-f", "null", "-"], input=np.concatenate([x, x, x]).tobytes(), capture_output=True).stderr.decode())[-1])
with ThreadPoolExecutor(4) as p: A = list(p.map(pcm, range(len(rows))))
G = {}
with ThreadPoolExecutor(4) as p:
    for (b, v), l in zip(BATCH.items(), p.map(lambda q: lufs(np.concatenate([A[j] for j in q[1]])), BATCH.items())):
        for j in v: G[j] = 10 ** ((-18 - l) / 20)
T = HERE + "/build/listen/"; os.makedirs(T, exist_ok=True); mix = []; lst = []; t = 0; i = 0; chap = []
for k, c in enumerate(CH):
    chap.append((t, c[0]))
    for n, r in enumerate(c[2]):
        a = np.tanh(A[i] * G[i] * .9) / .95; gap = 1.4 if n == len(c[2]) - 1 else .55 if rows[i][0] != rows[min(i + 1, len(rows) - 1)][0] else .4
        d = round((len(a) / 48000 + gap) * 10) / 10; a = np.concatenate([a, np.zeros(max(0, int(d * 48000) - len(a)), np.float32)])[:int(d * 48000)]; mix.append(a)
        im = Image.new("RGB", (1280, 720), "#141626"); q = ImageDraw.Draw(im); q.text((60, 40), f"{k}. {c[0]}"[:70], font=F(24, 0), fill="#8088b0"); q.text((1220, 40), f"câu {i + 1}/{len(rows)}", font=F(24, 0), fill="#8088b0", anchor="ra")
        q.text((60, 120), CAST[r[0]][0].upper(), font=F(44), fill=COL[r[0]]); y = 215; s = 32 if len(r[1]) < 210 else 27
        for txt, f, col, w in ((r[1], F(s), "white", 1900 // s), (r[2], F(s - 3, 0), "#ffd66e", 2020 // s)):
            for l in textwrap.wrap(txt, w): q.text((60, y), l, font=f, fill=col); y += int(s * 1.42)
            y += 24
        assert y < 720, (i, y); im.save(T + f"{i:03}.png"); lst.append(f"file '{T}{i:03}.png'\nduration {d}"); t += d; i += 1
open(T + "l.txt", "w").write("\n".join(lst + [lst[-1].split("\n")[0]])); o = HERE + "/build/THE-SHADOW-giong-doc-ca-phim.mp4"
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", T + "l.txt", "-f", "f32le", "-ar", "48000", "-ac", "1", "-i", "-", "-vf", "fps=10", "-c:v", "libx264", "-preset", "veryfast", "-tune", "stillimage", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-t", str(round(t, 1)), "-movflags", "+faststart", o], input=np.concatenate(mix).astype(np.float32).tobytes(), check=True)
print(f"{int(t // 60)}:{t % 60:04.1f}", os.path.getsize(o) // 1024, "KB"); print([f"{int(a // 60)}:{int(a % 60):02} {b}" for a, b in chap])
