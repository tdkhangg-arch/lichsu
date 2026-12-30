# Tiếng cho trận cuối phần 1 (Shadow-Cas1, 76 s) -> out/sfx_cas1.wav. Mốc đòn đọc thẳng từ TranCas1.tsx để luôn khớp hình.
import os, re, json; os.environ["DAI"] = "76.0"
from tiengkit import *
src = open("src/TranCas1.tsx").read(); A1, A2, G = "../../whatif/01-shadow/build/audio/", "../../whatif/01-shadow/build/audio2/", "giong/cas-"
def beats(ten): return [(float(t), a, r, d) for t, a, r, d in re.findall(r'\{ t: ([\d.]+), ai: "(\w)", ra: "(\w+)", do: "(\w+)"', re.search(ten + r"(?:: Beat\[\])? = \[(.*?)\]", src, re.S).group(1))]
def chuong(t, f, g, d=1.4, pan=0, v=.6): n = int(d * SR); x = np.arange(n) / SR; y = sum(a * np.sin(2 * np.pi * f * r * x + r) * np.exp(-x * k / d) for r, a, k in ((1, 1, 4.5), (2.0, .5, 6), (3.01, .3, 8), (5.4, .15, 12))); y *= np.minimum(1, x / .003); dat(t, y * .15, g, pan, "fx", v)
def nang(t0, t1, g, f=220, pan=0):                            # tiếng ngân của ánh sáng: hợp âm lấp lánh
    n = int((t1 - t0) * SR); x = np.arange(n) / SR; y = sum(np.sin(2 * np.pi * f * r * x * (1 + .002 * np.sin(5 * x + i))) * (.5 + .5 * np.sin(2 * np.pi * (3 + i) * x + i)) for i, r in enumerate((1, 1.5, 2, 3, 4.02, 6))); y *= np.minimum(1, x / .25) * np.minimum(1, (n / SR - x) / .2); dat(t0, y * .035, g, pan, "fx", .7)
def thep(t, g=0, pan=0, p=1.0): n = int(1.0 * SR); x = np.arange(n) / SR; y = sum(a * np.sin(2 * np.pi * f * p * x + i) * np.exp(-x * k) for i, (f, a, k) in enumerate(((1780, 1, 6), (2810, .7, 9), (4390, .5, 13), (6900, .3, 20)))); y *= np.minimum(1, x / .001); dat(t, y * .13, g, pan, "fx", .5)
VUNG = {"damF": .95, "damB": 1.0, "moc": .85, "len": .75, "da": .7, "goi": .9, "cui": 1.0, "quet": .65, "xoay": .6, "bo": .6}
def danh(L, kiem=()):
    for i, (t, a, r, d) in enumerate(L):
        p = -.15 if a == "C" else .15; P(t - .06, "vung" + str(1 + i % 4), -5 if d in ("trung", "bung", "do") else -2, p, VUNG[r] * 1.25, .3, dai=.35); a == "C" and chuong(t - .03, 1200 + 90 * (i % 5), -17, .5, p)
        if i in kiem: P(t - .05, "ao3", -4, p, .7); thep(t - .02, -11, p, .7); continue
        if d == "trung": P(t, "dam" + str(1 + i % 4), 1, p, 1.0 + .05 * (i % 3), .4); P(t, "dam3", -4, p, .7, dai=.3); tram(t, -7, 62, .5)
        elif d == "bung": P(t, "dam3", 1, p, .75, .4); P(t, "bung2", -4, p, .8, dai=.4); tram(t, -6, 54, .6)
        elif d == "do": P(t, "namtay" + str(1 + i % 2), 0, p, .85, .35); P(t, "dam" + str(1 + (i + 1) % 4), -8, p, 1.4, dai=.2)
        else: P(t + .03, "ao" + str(1 + i % 3), -6, -p, 1.3, dai=.3)
        r in ("quet", "da", "xoay") and P(t + .22, "buoc1", -11, p, dai=.2)
# --- 1. bậc nắng, vòng phép
nen("damdong1", 0, 9.4, -20, .7, 2000, ra=.4); nang(0, 6.0, -6, 196); nen("hangtinh1", 0, 9.5, -19, .7, vao=.8, ra=.4)
for i in range(9): t = .45 + 5.4 * i / 9; chuong(t + .1, 523 * 2 ** ((0, 2, 4, 7, 9, 12, 14, 16, 19)[8 - i] / 12), -7, 1.6, -.4 + .04 * i)
for i in range(5): t = .95 + .95 * i; P(t, "cay2", -8, -.3, 1.5, .8, dai=.12); P(t, "dam4", -14, -.3, 2.2, .8, dai=.08)
for i in range(12): P(6.0 + .08 * i, "ao" + str(1 + i % 3), -13, -.3 + .05 * i, 1.6, dai=.2); chuong(6.05 + .08 * i, 392 * 2 ** ((i * 5 % 12) / 12), -10, 1.8, -.3 + .05 * i)
nang(6.0, 9.6, -4, 147); day(0, 5.8, (-14, -7, -2), -12, 1, .4); day(5.8, 8.9, (-17, -10, -5, 2), -10, .5, .1); ken(6.0, -17, -6)
# --- 2. ảo ảnh
P(9.0, "batnhay1", -1, .3, .9); P(9.05, "vung1", 0, .2, .7); P(9.1, "gioroi1", -5, .3, 1.4, va=False, dai=.5, vao=.05, ra=.05, pan2=-.2); LANG.append((AO := 9.6, 9.62)) if False else None
P(9.6, "kinh1", -2, -.1, 1.3, .7); [chuong(9.6 + .02 * i, 880 * 2 ** (i * 3 / 12), -6, 1.8, -.2) for i in range(6)]; P(9.65, "ao1", -4, -.1, 1.2); tram(9.6, -10, 70, .5); chuong(11.1, 1568, -7, 1.6, -.5); P(11.05, "vung4", -9, -.5, 1.8, dai=.3)
# --- 3. mười hai đòn
LANG.append((13.0, 13.2)); CD = [13.3 + .24 * i + (.05 if i > 2 else 0) for i in range(12)]
for i, t in enumerate(CD): q = (-.5, .5, -.5, .5, .4, -.5, -.4, .5, -.5, .5, .3, -.5)[i]; P(t - .08, "vung" + str(1 + i % 4), -3, q, 1.7, .4, dai=.2); chuong(t - .04, 1318 * 2 ** ((i % 5) / 12), -10, .5, q); (P(t, "namtay" + str(1 + i % 2), 2, q, .8) if i < 3 else (P(t, "dam" + str(1 + i % 4), 1, q, .95), P(t, "dam3", -5, q, .7, dai=.3))); tram(t, -7, 58, .4)
dap(13.25, 16.1, 172, -2, -7, True); P(16.35, "gioroi1", -7, -.2, .7, va=False, dai=1.0, vao=.8, ra=.03); LANG.append((17.32, 17.395))
lon(17.4, [("dam1", 3, .55), ("no2", 1, .6), ("bung2", 0, .6)], 5, 38, 2.6); P(17.45, "gioroi1", -8, 0, .4, .8, va=False, dai=2.0, vao=.1, ra=.6); nang(17.45, 19.3, -8, 98); day(17.5, 19.6, (-19, -12), -12, .3, .1)
P(19.5, "vung1", 1, 0, .6); P(19.52, "gioroi1", -1, 0, 1.3, tu=.6, dai=.38, vao=.05, ra=.02, va=False, pan2=.5); LANG.append((19.85, 19.895)); lon(19.9, [("tuong1", 3, .7), ("sapnha1", 1, .85), ("no1", 0, .7)], 6, 36, 2.6, .4); ken(19.92, -21, -3)
for i, t in enumerate((21.62, 21.98, 22.34)): lon(t, [("tuong" + str(1 + i), 1, .75), ("sapnha" + str(1 + i % 2), -2, 1.05), ("kinh" + str(1 + i % 2), -7, .9)], 2, 42, 1.4, -.5 + .35 * i)
P(21.4, "gioroi1", -3, -.6, 1.2, va=False, dai=1.2, vao=.05, ra=.1, pan2=.2); lon(22.62, [("dapdat4", 2, .6), ("no3", -1, .7)], 5, 38, 2.0); nen("runso1", 22.65, 23.75, -4, .65, bus="fx", vao=.05, ra=.4); [P(22.65 + .085 * i, "da" + str(1 + i % 3), -5 - .4 * i, .1, .75, dai=.45) for i in range(12)]; P(23.9, "soi1", -12, .1); P(24.2, "soi2", -16, .3)
# --- 4. đứng dậy
nen("gioroi2", 23.8, 30.2, -23, .55, 900); P(25.2, "da2", -14, .2, .8, dai=.4); P(26.1, "da1", -14, .2, .9, dai=.4); P(27.0, "ao2", -13, .2, 1.1, dai=.3); day(24.6, 30.3, (-19, -12, -7), -14, 2, .3); [trong(t, -12 + i, 1) for i, t in enumerate((26.4, 27.2, 28.0, 28.6, 29.2, 29.8, 30.1))]; nang(27.4, 28.7, -8, 294); lon(28.5, [("tiepdat1", -4, .8)], -8, 60, .6, -.2); chuong(28.52, 784, -8, 1.8, -.2); P(29.35, "ao1", -13, -.2, 1.3, dai=.2)
# --- 5. võ đường phố
danh(beats("L1")); dap(30.4, 39.1, 152, 0, -7, True); lon(37.8, [("dam1", 0, .7), ("dapdat2", -4, .8)], 0, 48, 1.2); nen("runso1", 37.9, 38.7, -10, .9, bus="fx", vao=.05, ra=.4)
# --- 6. kiếm nắng
nang(39.7, 42.3, 0, 262); P(39.8, "gioroi1", -6, -.1, .8, va=False, dai=1.9, vao=1.4, ra=.15); [chuong(39.85 + .16 * i, 523 * 2 ** ((0, 4, 7, 11, 12, 16, 19, 23, 24, 28)[i] / 12), -7, 1.5, -.1) for i in range(10)]; thep(41.4, 1, -.1, .9); lon(41.4, [("no2", -4, 1.1)], -2, 56, 1.0); P(41.65, "vung1", -1, -.1, .7); day(39.5, 42.6, (-13, -6, -1), -11, 1.4, .3)
L2 = beats("L2"); danh(L2, kiem=(0, 1, 2, 3, 5, 6)); dap(42.7, 47.9, 160, 2, -8, True); P(44.8, "muc1", -4, .1, 1.0); LANG.append((45.15, 45.195)); thep(45.2, 3, 0, .75); lon(45.2, [("thet2", 0, .8), ("no3", -4, .9)], 1, 48, 1.4); P(45.8, "bongluot2", -5, 0, .9); P(46.05, "keo2", -6, -.1, .6, va=False, dai=.4)
thep(48.1, 2, 0, .85); lon(48.1, [("thet1", -1, .9)], 0, 50, 1.0); nen("runso1", 48.12, 48.73, -10, 1.4, bus="fx", vao=.1, ra=.02); LANG.append((48.7, 48.745)); lon(48.75, [("kinh1", 3, .8), ("kinh2", 1, .95), ("no3", -2, 1.0)], 3, 52, 1.6); [thep(48.76 + .03 * i, -2 - i, -.3 + .12 * i, 1.1 + .12 * i) for i in range(6)]
# --- 7. roi nắng, vật qua vai
nang(49.7, 50.9, -5, 330); [(P(t - .1, "vung4", 0, 0, 1.3), P(t, "cay2", 2, .2, 1.6, .7, dai=.2), P(t, "ao3", -3, .1, .9)) for t in (50.85, 51.9)]; P(50.9, "da1", -4, .3, .9, dai=.5); P(52.05, "keo1", -3, .1, .5, va=False, dai=.5); nen("runso1", 52.2, 53.0, -9, 1.2, bus="fx", vao=.4, ra=.03); P(53.0, "batnhay1", -1, .2, .9); P(53.1, "vung2", 0, .1, .7); P(53.6, "namtay2", 2, -.1, .7); P(53.6, "dam3", -4, -.1, .8, dai=.3); P(54.4, "vung1", 2, 0, .5, .4); P(54.45, "ao3", -2, 0, .6); LANG.append((54.9, 54.945))
lon(54.95, [("dapdat1", 3, .6), ("tuong2", 1, .7), ("no1", 0, .7)], 6, 36, 2.4, .2); P(55.1, "sannut1", -3, .2, .8); P(55.3, "soi3", -9, .3); dap(49.9, 54.8, 144, -2, -9, True); ken(54.97, -14, -4)
# --- 8. võ đường phố lần hai, cú đấm
danh(beats("L4")); dap(57.2, 64.2, 164, 3, -6, True); lon(63.75, [("dam2", 1, .7)], 1, 50, 1.0, .2)
P(64.9, "gioroi1", -8, 0, .5, .6, va=False, dai=2.3, vao=2.0, ra=.05); nen("bongluot1", 65.2, 67.3, -11, .4, bus="fx", vao=1.2, ra=.05); day(64.7, 67.3, (-19, -18, -13), -10, 2.0, .04); [trong(64.9 + .42 * i, -11 + i, 1) for i in range(6)]; LANG.append((67.24, 67.345))
lon(67.35, [("dam1", 4, .7), ("no1", 2, .75), ("thet1", -5, .6)], 6, 36, 2.6); ken(67.37, -9, -2); P(67.8, "gioroi1", -2, .1, 1.2, tu=.7, dai=.65, vao=.05, ra=.04, va=False, pan2=.6); lon(68.42, [("tuong1", 2, .7), ("sapnha1", 2, .8), ("no3", 0, .7)], 5, 36, 2.8, .5); P(69.2, "sapnha2", -7, .5, .8, .6, va=False, dai=2.0, ra=1.2)
# --- 9. hết cười
nen("gioroi2", 69.5, 76, -22, .55, 900, ra=.4); P(70.7, "da3", -14, .1, .8, dai=.4); P(71.4, "da1", -15, .1, .9, dai=.4); nang(73.0, 76.0, -3, 110); nen("runso1", 73.2, 76.0, -13, .6, bus="fx", vao=1.6, ra=.2); day(70.6, 76, (-19, -18, -12), -12, 3, .2); ken(73.3, -21, -8)
F = "691e2d7c9b.wav"
VO = [(A2 + F, 2.5, 0, None), (G + "a1.mp3", 8.35, .18, 1.95), (G + "a1.mp3", 10.55, 2.12, 3.2), (G + "a1.mp3", 12.0, 5.03, 9.35), (G + "a1.mp3", 17.7, 10.42, 12.5), (G + "a1.mp3", 20.4, 12.52, 13.72), (G + "a1.mp3", 23.45, 14.48, None), (G + "a2.mp3", 26.65, .1, 3.1), (G + "a2.mp3", 39.75, 4.6, 7.36), (G + "a2.mp3", 49.1, 7.9, 8.66), (G + "a2.mp3", 50.0, 9.22, 10.5), (G + "a2.mp3", 71.8, 11.08, None)]
for f, t, a, b in VO: d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f])); print(os.path.basename(f), round(t, 2), "->", round(t + (min(b, d) if b else d) - a, 2))
r = tron("out/sfx_cas1.wav", VO, [(0, 20.3, ir(1.7, ((.16, .28), (.3, .16)), 4300), .55), (20.3, 80, ir(1.3, ((.11, .3), (.23, .2)), 4000), .5)], [(12.9, 13.24, .7), (24.0, 25.0, .3), (70.2, 71.6, .4)], (17.4, 19.9, 22.62, 45.2, 48.75, 54.95, 67.35, 68.42))
print({n: (r(t - .06, .05), r(t)) for n, t in (("gối", 17.4), ("tường", 19.9), ("đấm L1", 34.65), ("đỡ kiếm", 45.2), ("gãy", 48.75), ("vật", 54.95), ("đấm cuối", 67.35), ("nhà", 68.42))})
