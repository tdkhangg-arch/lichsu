"""Vá tiếng: thay và chồng lớp điện ảnh lên bộ tiếng cũ. Được nhét vào tiengkit và sfx_tran4 ngay trước 'def chan('."""
import numpy as np, glob, os
from scipy.signal import butter, sosfilt
D = os.path.dirname(os.path.abspath(__file__)) + "/mau/"; SR = 44100; R = np.random.default_rng(99)
def _l(y, lo=None, hi=None):
    if lo: y = sosfilt(butter(2, lo / (SR / 2), "high", output="sos"), y, axis=0)
    if hi: y = sosfilt(butter(2, hi / (SR / 2), "low", output="sos"), y, axis=0)
    return y
def chuan(y): w = 2205; e = np.sqrt((y[:len(y) // w * w].reshape(-1, w, 2) ** 2).mean((1, 2))) if len(y) > w else np.array([np.sqrt((y ** 2).mean())]); return y / (e.max() + 1e-9) * .25
def sang(y, k=2.2): y = chuan(y); y = np.tanh((y + k * _l(y, 260)) * 2.2) / 2.2; return chuan(y)       # thêm trung và cao để loa điện thoại cũng nghe lực
_K = {}
def mau(t, i=None, s=True):
    F = sorted(glob.glob(D + t + "_*.npy")); F = [f for f in F if np.load(f, mmap_mode="r").shape[0] > 9000] if t != "vut" else F
    f = F[int(R.integers(len(F))) if i is None else i % len(F)]
    if (f, s) not in _K: y = np.load(f).astype(float); _K[f, s] = (lambda z: (z, dinh(z)))(sang(y) if s else chuan(y))
    return _K[f, s]
def dinh(y): e = np.abs(y).max(1); e = np.convolve(e, np.ones(441) / 441, "same"); return int(np.argmax(e > .5 * e.max()))
def dat2(BUS, N, t, y, g, v=.25, pan=0, bus="fx"):
    i = int(t * SR); y = y * 10 ** (g / 20) * np.array([min(1, 1 - pan * .7), min(1, 1 + pan * .7)])
    if i < 0: y = y[-i:]; i = 0
    n = min(len(y), N - i)
    if n > 0: BUS[bus][i:i + n] += y[:n]; BUS["vang"][i:i + n] += y[:n] * v
# tiếng cũ -> (mẫu mới, bớt dB so với tiếng cũ, chỉ chồng khi tiếng cũ to hơn mức này, dài tối đa)
LOP = {"no": ("no", -3, -9, 4.5), "sapnha": ("no", -8, -8, 3), "dam": ("dam", -3, -7, 1.1), "dapdat": ("dam", -4, -7, 1.1), "namtay": ("dam", -6, -5, .9), "vung": ("vut", -5, -12, .5), "bongluot": ("vut", -7, -10, .5), "muc": ("muc", -4, -11, 2.2), "bung": ("chuong", -7, -9, 2.2), "set": ("set", -3, -9, 3)}
DEM = {}
def boc_P(P, BUS, N):
    def P2(t, n, g=0, pan=0, p=1.0, v=.3, lo=None, hi=None, va=True, dai=None, tu=0, vao=.004, ra=.05, bus="fx", pan2=None):
        k = dict(bus=bus, hi=hi, dai=dai); r = P(t, n, g, pan, p, v, lo, hi, va, dai, tu, vao, ra, bus, pan2); c = n.rstrip("0123456789"); q = LOP.get(c)
        if q and g >= q[2] and k.get("bus", "fx") == "fx" and not k.get("hi"):
            y, o = mau(q[0]); d = min(len(y), int(min(q[3], (k.get("dai") or 9) * 1.5 + .3) * SR)); y = y[:d].copy(); f = min(d, int(.25 * SR)); y[-f:] *= np.linspace(1, 0, f)[:, None]; dat2(BUS, N, t - o / SR, y, g + q[1], min(.5, v), pan); DEM[c] = DEM.get(c, 0) + 1
        return r
    return P2
def phale(f, d):
    """chuông phép: mẫu pha lê thật, đổi về đúng nốt f, pha một chút sóng cho rõ cao độ"""
    y, _ = mau("phale", 0, False); z = y.mean(1); r = f / 1029.8; n = int(d * SR); x = np.arange(n) / SR; z = np.interp(np.arange(n) * r, np.arange(len(z)), z, right=0); z = z / (np.abs(z).max() + 1e-9); return (.75 * z + .3 * np.sin(2 * np.pi * f * x)) * np.exp(-x * 4 / d) * np.minimum(1, x / .002) * .12
