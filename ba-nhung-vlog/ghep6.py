# chương 6 bản D: xuất các đoạn mới (4 tiến trình) rồi ghép; python3 ghep6.py TÊN_RA. Mỗi mục: (nguồn, khung đầu, khung cuối)
import os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "xd13")); C, D, N, T, L = "Shadow-C6", "Shadow-C6D", "Shadow-C6N", "Shadow-C6T", "Shadow-C6L"
MOI = [(C, 0, 341), (C, 633, 863), (C, 1641, 2132), (C, 2385, 2546), (D, 0, 1079), (T, 0, 935), (L, 0, 719), (N, 0, 143)]                       # xuất lại
DAY = [(C, 0, 341), (C, 342, 632), (C, 633, 863), (C, 864, 1640), (C, 1641, 2132), (T, 0, 935), (N, 0, 143), (C, 2385, 2546), (C, 2547, 2753), (D, 0, 1079), (C, 2754, 2858), (D, 1080, 1229), (L, 0, 719), (D, 1452, 2963), (N, 144, 1103), (C, 3087, 4535)]
def manh(m):
    c, a, b = m; k = max(1, round((b - a + 1) / 240)); return [(c, a + (b - a + 1) * i // k, a + (b - a + 1) * (i + 1) // k - 1) for i in range(k)]
def xuat(m):
    c, a, b = m; f = f"out/v4-{c}-{a}-{b}.mp4"
    for _ in range(3):
        if os.path.exists(f): return
        e = dict(os.environ, COMP=c, CC="1", FROM=str(a), TO=str(b), OUT=f.replace("v4-", "tam-"))
        if subprocess.run(["node", "render.mjs", "video"], env=e, stdout=open(f.replace(".mp4", ".log"), "w"), stderr=subprocess.STDOUT).returncode == 0: os.rename(e["OUT"], f)
with ThreadPoolExecutor(4) as x: list(x.map(xuat, [q for m in MOI for q in manh(m)]))
os.chdir("out"); cu = {C: sorted((f for f in os.listdir(".") if f.startswith("Shadow-C6-") and f.endswith(".mp4")), key=lambda f: int(f[:-4].split("-")[-1])), D: [f"Shadow-C6D-{i}.mp4" for i in range(12)], N: [f"c6-N{i}.mp4" for i in range(5)]}
I, F = [], []
def them(L):
    n = f"g{len(I)}.txt"; open(n, "w").write("".join(f"file '{f}'\n" for f in L)); I.append(n); return len(I) - 1
goc = {k: them(v) for k, v in cu.items()}; dung = {k: 0 for k in goc}; loc = []
for m in DAY:
    if m in MOI: i = them([f"v4-{c}-{a}-{b}.mp4" for c, a, b in manh(m)]); loc.append(f"[{i}:v]setpts=PTS-STARTPTS[v{len(loc)}]")
    else: k = goc[m[0]]; loc.append(f"[{k}s{dung[m[0]]}]trim=start_frame={m[1]}:end_frame={m[2] + 1},setpts=PTS-STARTPTS[v{len(loc)}]"); dung[m[0]] += 1
tach = [f"[{goc[k]}:v]split={n}" + "".join(f"[{goc[k]}s{j}]" for j in range(n)) for k, n in dung.items() if n]
fc = ";".join(tach + loc) + ";" + "".join(f"[v{i}]" for i in range(len(loc))) + f"concat=n={len(loc)}:v=1[v]"
cmd = ["ffmpeg", "-y", "-v", "error"]; [cmd.extend(["-f", "concat", "-safe", "0", "-i", n]) for n in I]
subprocess.run(cmd + ["-i", "sfx_c6b.wav", "-filter_complex", fc, "-map", "[v]", "-map", f"{len(I)}:a", *"-c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -r 60 -c:a aac -b:a 320k -af loudnorm=I=-14:TP=-1.2:LRA=14,aresample=192000,alimiter=limit=0.68:level=0:attack=2:release=60 -ar 48000 -shortest -movflags +faststart".split(), sys.argv[1] + ".mp4"], check=True); print(sum(b - a + 1 for _, a, b in DAY) / 60, "giây")
