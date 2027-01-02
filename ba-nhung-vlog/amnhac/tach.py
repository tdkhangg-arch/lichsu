"""Tách lại lớp tiếng của từng phần phim: python3 amnhac/tach.py TEN -> stem/TEN.npz (vo: lời dẫn, fx: tiếng động + nền, KHÔNG có lớp nhạc cũ; nhan: giờ các cú lớn)
Chạy đúng kịch bản tiếng cũ sfx_TEN.py, chỉ đổi hàm trộn cuối."""
import sys, os, re, builtins, json, numpy as np
ten = sys.argv[1]; GOC = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); RA = f"{GOC}/stem/{ten}.npz"
os.chdir(GOC + ("/vo" if ten in ("noi", "tran4") else "/lam")); sys.path.insert(0, os.getcwd()); sys.dont_write_bytecode = True
# giai điệu chuông nhỏ cũ bỏ đi (nhạc nền mới thay), nhưng vẫn gọi rng như cũ vì ding không dùng rng
THAY = {"damdong1": ("reo", .8, 21.5), "damdong2": ("reo", 3, 21), "cuoidam1": ("cuoiarena", .2, 16.5), "cuoidam2": ("cuoiarena", 2.0, 16.5), "cuoi1": ("cuoiarena", 1.5, 14), "cuoi2": ("cuoiarena", 3, 14), "cuoi3": ("cuoiarena", 4, 14), "cuoinhom1": ("cuoitruong", .2, 15), "cuoinhom2": ("cuoitruong", 4, 15), "vohoan1": ("votay", .3, 15.8), "ongo1": ("ongo", 1.0, 4.7), "ongo2": ("ongo", 6.9, 11.5)}
GIAI = re.compile(r"^for i in range\(\d+\): ding\((?=[^\n]*(?:M1\[|880 \* 2|523 \* 2))", re.M)
CHUONG = re.compile(r"^def (ding|chuong)\(t, f, g(, d=[\d.]+), pan=0(?:, v=[\d.]+)?\):[^\n]*(?:\n[ ]{4}[^\n]*)*", re.M)
def loc_nguon(s):
    s = CHUONG.sub(lambda m: f'def {m.group(1)}(t, f, g{m.group(2)}, pan=0, v=.6): dat(t, _VX.phale(f, d), g, pan, "fx", v)', s)                      # chuông sóng máy -> pha lê thật
    s = re.sub(r"^def vo\(t, g, n=14, r=.05\):[^\n]*\n[^\n]*", "def vo(t, g, n=14, r=.05):\n    for i in range(6): P(t + r * (rng.random() - .35), 'vomot' + str(1 + i % 3), g - 5 - 4 * rng.random(), 1.6 * (rng.random() - .5), 1, .5, dai=.3)", s, flags=re.M)   # vỗ tay nhiễu -> tay thật
    return _goc(s)
def _goc(s): return GIAI.sub(lambda m: m.group(0).replace("ding(", "_khong("), s).replace("[ding(33.3 + 1.2 * i, 1046", "[_khong(33.3 + 1.2 * i, 1046")
mo = builtins.open
class T:
    def __init__(s, x): s.x = x
    def read(s): return s.x
    def __enter__(s): return s
    def __exit__(s, *a): pass
def mo2(f, *a, **k):
    if isinstance(f, str) and re.fullmatch(r"sfx_\w+\.py", f) and not a: return T(loc_nguon(mo(f).read()))
    return mo(f, *a, **k)
import importlib.util; _sp = importlib.util.spec_from_file_location("vaxiu", GOC + "/amnhac/vaxiu.py"); builtins._VX = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(builtins._VX)
builtins.open = mo2; builtins._khong = lambda *a, **k: None
LUU = """
    global _XUAT
    _XUAT = dict(vo=(vv[:, None] * 1.25 + vr).astype(np.float32), fx=((BUS["fx"] * (1 - .7 * noi)[:, None] + wet * (1 - .72 * noi)[:, None] + BUS["nen"] * (1 - .5 * noi)[:, None]) * lang[:, None]).astype(np.float32), lang=lang[::441].astype(np.float32), noi=noi[::441].astype(np.float32))
    M = int(DAI * SR); _XUAT = {k: (v[:M] if k in ("vo", "fx") else v[:M // 441]) for k, v in _XUAT.items()}; np.savez(_RA, nhan=np.array(list(nhan), float), voi=np.array([t for _, t, _, _ in VO], float), **_XUAT)
"""
def va(s):
    """mẫu người thật dài, trong; đám đông dựng hai lượt lệch nhau cho rộng; chồng lớp lên đòn đánh"""
    MOI = """
_THAY = %r
_laycu, _nencu = lay, nen
def lay(n):
    if n in _THAY and n not in kho:
        f, a, b = _THAY[n]; y = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", "%s/amnhac/fx/" + f + ".mp3", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).astype(float)[int(a * SR):int(b * SR)]; y = loc(y, 110) + .8 * loc(y, 2200); w = 2205; e = np.sqrt((y[:len(y) // w * w].reshape(-1, w) ** 2).mean(1)); kho[n] = (y / e.max() * .25, 0)
    return _laycu(n)
def nen(n, t0, t1, g, p=1.0, hi=None, lo=None, vao=.6, ra=.6, bus="nen", v=.1):
    if not n.startswith("damdong"): return _nencu(n, t0, t1, g, p, hi, lo, vao, ra, bus, v)
    for m, pan in (("damdong1", -.75), ("damdong2", .75)):
        y, _ = lay(m); c = int(1.0 * SR); y0 = y[:-c].copy(); r = np.linspace(0, 1, c); y0[:c] = y0[:c] * np.sqrt(r) + y[-c:] * np.sqrt(1 - r); L = int((t1 - t0) * SR); y = loc(np.tile(y0, L // len(y0) + 1)[:L], lo, max(hi or 9000, 2600)); a = max(1, min(L, int(vao * SR))); y[:a] *= np.linspace(0, 1, a); a = max(1, min(L, int(ra * SR))); y[-a:] *= np.linspace(1, 0, a); dat(t0, y, g - 1, pan, bus, v)
P = _VX.boc_P(P, BUS, N)
""" % (THAY, GOC)
    return s.replace("def buoc_le(n):", MOI + "def buoc_le(n):", 1)
def sua_bo(s):
    s = s.replace('BUS["vang"][i:i + n] += s * v', 'BUS["vang"][i:i + n] += s * (0 if bus == "nhac" else v)')
    s = va(s); k = s.index("    out = out[:int(DAI * SR)]"); return s[:k] + LUU.strip("\n") + "\n" + s[k:]
import types
src = mo("tiengkit.py").read()
class Nap:
    def find_spec(s, n, p=None, t=None):
        if n != "tiengkit": return None
        import importlib.machinery as mc; return mc.ModuleSpec(n, s)
    def create_module(s, sp): return None
    def exec_module(s, m): m.__dict__["_RA"] = RA; exec(compile(sua_bo(src), "tiengkit.py", "exec"), m.__dict__)
sys.meta_path.insert(0, Nap())
code = loc_nguon(mo(f"sfx_{ten}.py").read())
if ten == "tran4":                                             # trận Rook: bộ trộn nằm ngay trong tệp
    code = va(code).replace('BUS["vang"][i:i + n] += s * v', 'BUS["vang"][i:i + n] += s * (0 if bus == "nhac" else v)'); k = code.index("out = out[:int(DAI * SR)]")
    code = code[:k] + 'print(_VX.DEM); M = int(DAI * SR); np.savez(%r, nhan=np.array([]), voi=np.array([]), vo=(vv[:, None] * 1.25 + vr)[:M].astype(np.float32), fx=((BUS["fx"] * (1 - .7 * noi)[:, None] + wet * (1 - .72 * noi)[:, None] + BUS["nen"] * (1 - .5 * noi)[:, None]) * lang[:, None])[:M].astype(np.float32), lang=lang[:M:441], noi=noi[:M:441]); raise SystemExit\n' % RA + code[k:]
else: code = re.sub(r'tron\("out/[^"]*"', f'tron("{GOC}/stem/{ten}-cu.wav"', code)
exec(compile(code, f"sfx_{ten}.py", "exec"), {"__name__": "__main__"})
print("lop", builtins._VX.DEM)
