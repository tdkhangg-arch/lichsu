# Tải các đoạn đã thu ở ElevenLabs và cắt thành từng câu: build/audio/NNN.wav + timing.json (mốc từng chữ, dùng cho khẩu hình/phụ đề).
# Dùng: python3 -I cut_voices.py <file kết quả creative_get_flow_run_status> …
import re, subprocess, sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np
from script import CH
from voices import AUDITION, PICK
RAW = HERE + "/build/raw/"; OUT = HERE + "/build/audio/"; TJ = HERE + "/timing.json"
rows = [r for c in CH for r in c[2]]; BATCH = {}; i = 0
for k, c in enumerate(CH):
    BATCH[f"N{k}"] = [j for j in range(i, i + len(c[2])) if rows[j][0] == "N"]; i += len(c[2])
BATCH |= {"Ya": [43, 47, 49, 63], "Yb": [78, 85, 94, 99, 103, 112, 118, 128], "Yc": [144, 156, 169, 172, 176],
          "Sa": [44, 48, 50, 51, 52], "Sb": [64, 66, 139, 171, 173, 174], "Ca": [37, 40, 84, 86, 125], "Cb": [135, 142, 155, 157],
          "P": [12, 33, 163], "H": [75, 77], "B": [97], "W": [115], "K": [122]}
EXTRA = {"B": "Kneel. I said... kneel.", "K": "Hm? Who... who signed all of these?"}             # bản thu thử dùng lại, lời hơi khác
clean = lambda t: re.sub(r"\s+", " ", re.sub(r"\[[^\]]*\]", " ", t)).strip()
TEXT = {b: EXTRA.get(b) or clean(" ".join(rows[j][1] for j in v)) for b, v in BATCH.items()}
PH = {"tun": "T AH N", "vesper": "V EH S P ER", "cassian": "K AE S IY AH N", "cassian's": "K AE S IY AH N Z", "bram": "B R AE M", "isolde": "IH Z OW L D AH", "isoldes": "IH Z OW L D AH Z", "wren": "R EH N",
      "ashdown": "AE SH D AW N", "storeys": "S T AO R IY Z", "tonnes": "T AH N Z", "practise": "P R AE K T AH S", "practising": "P R AE K T AH S IH NG", "harbour": "HH AA R B ER",
      "kneels": "N IY L Z", "mage": "M EY JH", "rook's": "R UH K S", "scruff": "S K R AH F", "shadow's": "SH AE D OW Z"}
def align(f, text):                                                                             # đoạn dài: ElevenLabs không trả mốc chữ -> căn bằng pocketsphinx
    from pocketsphinx import Decoder, Config
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True, check=True).stdout
    tok = text.split(); ws = [re.sub(r"[^a-z' ]", " ", t.lower().replace("-", " ")).split() for t in tok]; flat = sum(ws, [])
    d = Decoder(Config(loglevel="FATAL", samprate=16000, beam=1e-90, wbeam=1e-70, pbeam=1e-90))
    for w in set(flat):
        if d.lookup_word(w) is None: d.add_word(w, PH[w], True)
    d.set_align_text(" ".join(flat)); d.start_utt(); d.process_raw(pcm, full_utt=True); d.end_utt()
    g = [(q.start_frame / 100, q.end_frame / 100) for q in d.seg() if re.sub(r"\(\d+\)", "", q.word) in PH or re.match(r"[a-z']", q.word)]
    assert len(g) == len(flat), ("align", len(g), len(flat)); n = 0; out = []
    for t, w in zip(tok, ws): out.append({"text": t, "type": "word", "start": g[n][0], "end": g[n + len(w) - 1][1]}); n += len(w)
    return out
def cut(b, m):
    f = RAW + b + ".mp3"; subprocess.run(["curl", "-sSf", "--retry", "3", "-o", f, m["url"]], check=True)
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", "48000", "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
    if not m.get("words"): m = {**m, "words": align(f, TEXT[b])}
    w = []; tag = False                                                                         # bỏ các chữ nằm trong [thẻ]
    for q in m["words"]:
        if q["type"] != "word": continue
        if q["text"].startswith("["): tag = True
        if not tag: w.append(q)
        if q["text"].endswith("]"): tag = False
    ids = BATCH[b]; ns = [len(clean(rows[j][1]).split()) for j in ids]
    if b == "B": w = w[:1]
    if b == "K": w = w[2:]; ns = [len(w)]
    assert len(w) == sum(ns), (b, len(w), sum(ns))
    e = np.array([np.sqrt((x[k:k + 480] ** 2).mean()) for k in range(0, len(x) - 480, 480)]); res = {}; flag = []; n = 0
    def edge(a, z, first):                                                                      # điểm cắt: giữa khoảng lặng dài nhất trong [a,z]
        lo, hi = max(0, int((a - .1) * 100)), min(len(e), int((z + .1) * 100)); q = list(e[lo:hi] < .006) + [False]; s = None; best = (0, 0, 0)
        for k, v in enumerate(q):
            if v and s is None: s = k
            if not v and s is not None: best = max(best, (k - s, lo + s, lo + k)); s = None
        return best
    ed = [None]
    for c in ns[:-1]: n += c; ed.append(edge(w[n - 1]["end"], w[n]["start"], 0))
    n = 0
    for k, (j, c) in enumerate(zip(ids, ns)):
        g = w[n:n + c]; n += c
        a = 0 if k == 0 else ed[k][2] / 100 - .06; z = len(x) / 48000 if k == len(ids) - 1 else ed[k + 1][1] / 100 + .10
        if b == "B": z = m["words"] and next(q["start"] for q in m["words"] if q["text"] == "[slow,") - .02
        if b == "K": a = g[0]["start"] - .05
        if k and ed[k][0] < 8: flag.append((j, ed[k][0] * 10))
        y = x[max(0, int(a * 48000)):int(z * 48000)].copy(); a = max(a, 0); on = np.where(np.array([abs(y[q:q + 480]).max() for q in range(0, len(y) - 480, 480)]) > .012)[0]
        s0 = max(0, on[0] * 480 - 2880); y = y[s0:min(len(y), on[-1] * 480 + 5760)]; a += s0 / 48000
        y[:240] *= np.linspace(0, 1, 240); y[-1440:] *= np.linspace(1, 0, 1440)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", "48000", "-ac", "1", "-i", "-", "-c:a", "pcm_s16le", OUT + f"{j:03}.wav"], input=y.tobytes(), check=True)
        d = len(y) / 48000; r = c / d; res[j] = {"dur": round(d, 3), "words": [[q["text"], round(max(0, q["start"] - a), 3), round(min(d, q["end"] - a), 3)] for q in g]}
        if (c > 3 and not 1.2 < r < 4.6) or g[0]["start"] - a > .6: flag.append((j, f"{r:.1f} từ/s, vào chữ {g[0]['start'] - a:.2f}s"))
    return res, f"{b}: {len(ids)} câu, {len(x) / 48000:.1f}s", flag
if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True); os.makedirs(RAW, exist_ok=True); assert sorted(sum(BATCH.values(), [])) == list(range(len(rows)))
    T = json.load(open(TJ)) if os.path.exists(TJ) else {}; med = {}
    for f in sys.argv[1:]:
        for m in json.load(open(f)).get("media", []):
            for b, t in TEXT.items():
                if clean(m["prompt"]) == t and m["voice"]["voice_id"] == AUDITION[PICK[b[0]]][1]: med[b] = m
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(4) as p:
        for r, s, fl in p.map(lambda b: cut(b, med[b]), med): T |= {str(k): v for k, v in r.items()}; print(s, "| XEM LẠI" if fl else "", fl or "")
    json.dump(dict(sorted(T.items(), key=lambda q: int(q[0]))), open(TJ, "w"), ensure_ascii=False, separators=(",", ":"))
    print("có", len(T), "/", len(rows), "câu; tổng", round(sum(v["dur"] for v in T.values()) / 60, 2), "phút lời; thiếu đoạn:", [b for b in BATCH if any(str(j) not in T for j in BATCH[b])])
