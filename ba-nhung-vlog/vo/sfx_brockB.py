# Tiếng trận Brock, đoạn cao trào 4:04-4:40 (BL-BrockB, 36 giây) -> out/sfx_brockB.wav. Mốc khớp MB trong src/BrockB.tsx, bản một cú máy
import os; os.environ["DAI"] = "36"
from tiengkit import *; import tiengkit as K; import numpy as np
def nap(t):                                                   # mẫu thu trong amnhac/mau (tạo lại bằng amnhac/tachchuoi.py)
    y = np.load(f"../amnhac/mau/{t}.npy").astype(float).mean(1); w = 2205; e = np.sqrt((y[:len(y) // w * w].reshape(-1, w) ** 2).mean(1)); e1 = np.sqrt((y[:len(y) // 220 * 220].reshape(-1, 220) ** 2).mean(1)); kho[t] = (y / e.max() * .25, np.argmax(e1 > .5 * e1.max()) * 220); return t
def M(t, n, g=0, pan=0, p=1.0, **k): nap(n); P(t, n, g, pan, p, **k)
def nhac(t0, tep, tu, dai, g, vao=.1, ra=.3):
    y = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(tu), "-t", str(dai), "-i", f"../amnhac/nhac/{tep}.mp3", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).astype(float).copy(); y *= .11 / np.sqrt((y ** 2).mean()) * db(g + 5); n = len(y); k = int(vao * SR); y[:k] *= np.linspace(0, 1, k)[:, None]; k = int(ra * SR); y[-k:] *= np.linspace(1, 0, k)[:, None]; i = int(t0 * SR); BUS["nhac"][i:i + n] += y
def vut(t, g=0, p=1.0, pan=0): M(t, f"vut_{rng.integers(0, 5)}", g - 3, pan, p); P(t, f"bongluot{rng.integers(1, 4)}", g - 5, pan, p)
def no_lon(t, g=0, nut=True): g -= 7; M(t, "no_1", g, 0, .9); M(t, "hit1_0", g + 2, 0, .9); noTo(t, g - 3, hut=0); M(t, "dam_6", g + 1, 0, .8); tram(t, g + 1, 44, 1.8); nut and P(t + .05, "sannut1", g - 1)
def nap_luc(t0, t1, g=0): x = np.arange(int((t1 - t0) * SR)) / SR; u = x / (t1 - t0); dat(t0, np.sin(2 * np.pi * np.cumsum(70 + 260 * u ** 2) / SR) * u ** 1.5 * .1 + loc(rng.standard_normal(len(x)), 300, 5200) * u ** 3 * .11, g, 0, "fx", .4); nap("riser1_0"); P(t1, "riser1_0", g - 8, va=False, dai=.01)
# nền phòng lab, đám đông
nen("damdong1", 0, 8, -24, 1, 2600); nen("cuoidam1", .0, 2.2, -26); nen("gioroi1", 21.1, 23.3, -12, 1.2, vao=.1, ra=.1); nen("gioroi2", 0, 36, -27, .6, 900)
# 1-3 bước chân, đấm hai nắm thép, lao tới
for b in (.45, 1.0, 1.55): P(b, "dapdat2", -5, .2, .8); tram(b, -7, 58, .6)
M(1.5, "dam_0", -3, 0, 1.3); P(1.5, "kentram2", -12, 0, 1.6)
M(1.78, "phale_0", -12); nap_luc(1.75, 2.5, -6)
for i, b in enumerate((2.8, 2.98, 3.14, 3.28)): P(b, "buoc1", -4 + i, 0, .8); tram(b, -9, 62, .4)
nap_luc(2.7, 3.4, 2); vut(3.36, 3, .8)
# 4 né quay chậm: tiếng bị nén trầm
P(3.75, "gioroi2", -4, 0, .45, hi=900, va=False, dai=1.1); vut(4.15, 1, .45, -.3); tram(4.1, -3, 40, 1.4); M(4.2, "tiasang_0", -12, 0, .5)
for b in (3.95, 4.5): tram(b, -8, 48, .3); tram(b + .16, -11, 44, .3)
vut(4.95, 0, 1.2)
# 5 bốn đòn
for i, b in enumerate((5.3, 5.72, 6.12, 6.62)): vut(b - .05, 3, 1.1 + .08 * i, (-1) ** i * .3); P(b + .02, f"bung{1 + i % 3}", -7, 0, .9); M(b + .03, f"dam_{1 + i}", -8, 0, 1.25); P(b + .1, "choren1", -14, 0, 1.3)
# 6-7 nện vỡ sàn, lộn người, tiếp đất
nap_luc(7.35, 8.0, 1); vut(7.98, 3, .75); no_lon(8.05, 3); nen("ongo1", 8.3, 9.6, -12); vut(8.5, -3, 1.3, -.4); vut(9.25, -2, 1.5, -.4); P(10.05, "tiepdat2", 2, -.3); tram(10.05, -3); P(10.12, "cay1", -3, -.3, 1.1)
# 8-9 dồn lực rồi nện tấm chắn
nap_luc(10.8, 11.58, 5); M(11.1, "set_1", -7); nen("chay1", 10.8, 11.6, -10, vao=.3, ra=.03); K.LANG.append((11.63, 11.72)); vut(11.7, 4, .8); no_lon(11.75, 5); P(11.76, "kinh1", 0, -.3); P(11.78, "kentram1", -2, 0, .7); P(11.95, "cay2", 1, -.5, .8); M(11.9, "set_0", -7, 0, 1.1)
nen("bungchay1", 12.0, 14.2, -14); P(13.9, "ao1", -8); P(14.3, "thoi1", -8, -.3); P(14.62, "keo3", -12, -.4); P(15.45, "dapdat1", -5, -.4, .9); P(15.47, "kinh1", -9, -.4, .8); P(15.46, "kentram2", -10, -.4, 1.2)
# 11 cười chế nhạo
nen("cuoidam2", 15.15, 17.9, -5, vao=.2); nen("cuoikhay1", 15.3, 16.9, -5, .8)
for i, b in enumerate((16.35, 17.0, 17.65, 18.2)): P(b, "dapdat2", -8, -.1 + .1 * i, .85); tram(b, -11, 58, .5)
for i in range(5): P(16.0 + .36 * i, f"buoc{1 + i % 2}", -14, -.5)
# 12-13 nhổ bàn thép, nạp 7,6
P(18.66, "kentram3", -4, .3, .7); P(18.95, "kentram2", -4, .3, .6); P(19.0, "sannut2", -9, .3); P(20.8, "ao3", -6, .2); tram(19.0, -4, 46, 1.2); M(20.25, "phale_0", -6); M(20.25, "chuong_0", -3); nap_luc(20.25, 20.95, 0)
# 14-16 ném, trượt, vỡ
vut(20.98, 6, .6, .4); vut(21.15, 3, .8, .2); tram(21.1, 0, 50, 1); P(21.6, "cay1", -2, -.3, 1.3); vut(21.85, 1, 1.0); vut(22.55, 3, .5, 0); tram(22.5, -4, 42, 1.0); no_lon(23.35, 1, False); P(23.36, "kinh2", 2, -.5); P(23.4, "tuong2", 0, -.5); P(23.6, "choxong1", -5, -.5); P(24.05, "kentram1", -5, -.5, 1.1); P(24.3, "kentram3", -12, -.5, 1.4); P(24.55, "kentram2", -17, -.5, 1.6)
# 17-19 hai lòng bàn tay
nap_luc(24.72, 25.6, 6); M(24.9, "tiasang_1", -8); nen("hangtinh1", 24.3, 25.62, -10, ra=.03); K.LANG.append((25.64, 25.73)); M(25.75, "chuong_0", -1, 0, .9); no_lon(25.75, 6, False); M(25.8, "braam_0", -3); M(25.9, "set_0", -5); M(25.85, "phale_0", -4); nen("gioroi2", 25.9, 27.4, -8, 1.0, vao=.05, ra=.8)
for i in range(4): P(26.35 + .17 * i, "cay2", -4 - 2 * i, -.3, .8)
P(27.1, "dapdat3", 2, -.3); P(27.12, "sannut1", -2, -.3); P(27.1, "kentram1", -5, -.3, .8); nen("ongo2", 26.6, 28.6, -14)
# 20-21 lặng, rồi Brock đứng dậy
P(30.3, "ao2", -8); M(30.4, "phale_0", -18, 0, .8); tram(32.9, -6, 50, .8); nap_luc(33.5, 34.28, 1); P(34.3, "gamgu1", 0, -.3, .8); tram(34.3, 1, 44, 1.6); M(34.3, "no_2", -6, 0, 1.0, dai=1.6, ra=.9); M(34.32, "braam_2", -4, dai=1.7, ra=.9); nen("bungchay2", 34.3, 36, -12, vao=.05); M(34.7, "phale_0", -10)
# nhạc tạm (lấy của phim 1, nhạc riêng của BACKLASH làm sau khi duyệt)
nhac(.05, "tatca", 5.9, 11.5, 0, .05, .05); nhac(11.75, "tatca", 20, 3.6, 1, .05, .9); nhac(18.5, "tatca", 26, 7.13, 2, .8, .04); nhac(25.75, "tatca", 40, 3.9, 3, .03, 1.2); nhac(29.6, "buon", 6, 3.6, -3, .6, .6); nhac(33.4, "tatca", 46, 2.55, 2, .6, .1)
G = "../../whatif/02-backlash/giong/"; KG = [(0, 36, ir(1.1, ((.021, .3), (.037, .2)), 5200), .22)]
do = tron("out/sfx_brockB.wav", [(G + "G02-brock.mp3", .1, 0, None), (G + "G02-minku.mp3", 2.58, 0, None), (G + "G03-brock.mp3", 17.95, 0, None)], KG, vat=[(3.55, 4.95, .45), (11.55, 11.74, .5), (25.55, 25.74, .5)], nhan=(3.36, 20.25))
print({t: do(t) for t in (.5, 4.0, 5.3, 8.06, 11.66, 11.78, 14, 16, 20.3, 23.4, 25.68, 25.8, 28.8, 31, 34.35)})
