# Thu và cắt các câu mới của kịch bản bản 2. python3 thu2.py loi -> in lời từng lô để đưa vào ElevenLabs (eleven_v4, 1 bản). python3 -I thu2.py cat <file kết quả…> -> build/audio2/<mã>.wav + timing2.json
import hashlib, json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); ma = lambda s: hashlib.sha1(s.encode()).hexdigest()[:10]
TAG = {(0,1):"[storytelling, dry]",(0,5):"[intrigued, low]",(1,0):"[warm]",(1,1):"[amused]",(1,3):"[dry]",(1,4):"[hushed]",(1,6):"[softly, sad]",(2,1):"[slower, darker]",(2,3):"[cold]",(2,5):"[smooth, bitter]",(2,8):"[tense, low]",
 (3,0):"[tender]",(3,2):"[hushed]",(3,3):"[building, awed]",(4,0):"[wary]",(4,3):"[tense]",(4,6):"[slow, soft]",(4,8):"[playful, then low]",(5,1):"[amused]",(5,2):"[light]",(5,4):"[quiet, ashamed]",(6,3):"[steady, determined]",(6,6):"[light]",(6,11):"[tense, low]",
 (7,0):"[conversational]",(7,1):"[deadpan]",(7,2):"[dry, bitter]",(7,3):"[dry]",(7,4):"[hushed, eerie]",(8,1):"[calm]",(8,3):"[deadpan]",(8,4):"[building]",(8,5):"[sharp]",(8,6):"[excited, building]",(8,8):"[slow, satisfied]",(8,10):"[dry, calm]",(9,0):"[deadpan]",(9,1):"[amused]",(9,3):"[deadpan]",
 (10,3):"[conversational]",(10,7):"[flat]",(11,1):"[tense]",(11,6):"[quiet, cold]",(11,7):"[quiet]",(12,4):"[deadpan]",(12,7):"[dry]",(13,1):"[grave, building]",(13,2):"[calm]",(13,3):"[deadpan]",(13,4):"[gentle, awed]",(13,7):"[satisfied]",
 (14,3):"[quiet, sad]",(14,5):"[ominous, slow]",(14,9):"[calm, low]",(14,11):"[slow, awed]",(14,16):"[dry]",(14,17):"[building, moved]",(15,2):"[firm, gentle]",(15,6):"[heavy]",(15,8):"[calm]",(15,10):"[smiling]",(16,0):"[warm, amused]",(16,2):"[voice breaking, soft]",(16,5):"[curious, soft]",(16,9):"[warm]",
 (8,0):"[booming, bored]",(8,9):"[whispers, shaken]",(14,0):"[mocking]",(16,7):"[very tender]"}
from script2 import CH2
A = {(c, j): r for c, x in enumerate(CH2) for j, r in enumerate(x[2]) if r["cu"] is None}; NHOM = {"N1": (0, 2), "N2": (3, 6), "N3": (7, 9), "N4": (10, 13), "N5": (14, 16)}
LO = {k: [q for q, r in A.items() if r["ai"] == "N" and a <= q[0] <= b] for k, (a, b) in NHOM.items()} | {k: [q for q, r in A.items() if r["ai"] == k] for k in "CSH"}
loi = lambda k: "\n\n[pause] ".join(((TAG[q] + " ") if q in TAG else "") + A[q]["en"] for q in LO[k])
if __name__ == "__main__" and sys.argv[1:] == ["loi"]:
    assert sum(map(len, LO.values())) == len(A)
    for k in LO: print(f"=== {k} ({len(LO[k])} câu, {len(loi(k))} ký tự)\n{loi(k)}\n")
if __name__ == "__main__" and sys.argv[1:2] == ["cat"]:
    import numpy as np, cut_voices as V; OUT = HERE + "/build/audio2/"; RAW = HERE + "/build/raw2/"; TJ = HERE + "/timing2.json"; os.makedirs(OUT, exist_ok=True); os.makedirs(RAW, exist_ok=True); med = {}
    for f in sys.argv[2:]:
        for x in json.load(open(f)):
            for k in LO:
                if V.clean(x["prompt"]) == V.clean(loi(k)): med[k] = x
    assert set(med) == set(LO), set(LO) - set(med); T = {}
    for k, x in med.items():
        f = RAW + k + ".mp3"; subprocess.run(["curl", "-sSf", "--retry", "3", "-o", f, x["url"]], check=True); txt = V.clean(loi(k)); a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", "48000", "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32); w = [q for q in x.get("words") or [] if not re.match(r"\[|.*\]$", q["text"])] or V.align(f, txt)
        ns = [len(A[q]["en"].split()) for q in LO[k]]; assert len(w) == sum(ns), (k, len(w), sum(ns)); e = np.array([np.sqrt((a[i:i + 480] ** 2).mean()) for i in range(0, len(a) - 480, 480)]); n = 0; cat = [0.0]; hep = []
        for c in ns[:-1]:                                                       # chỗ cắt: khoảng lặng dài nhất quanh ranh giới hai câu
            n += c; lo, hi = int((w[n - 1]["end"] - .35) * 100), int((w[n]["start"] + .35) * 100); best = (0, (lo + hi) // 2); s = None
            for i in range(max(0, lo), min(len(e), hi) + 1):
                im = i < min(len(e), hi) and e[i] < .006
                if im and s is None: s = i
                if not im and s is not None: best = max(best, (i - s, (i + s) // 2)); s = None
            cat.append(best[1] / 100); hep.append(best[0] * 10)
        cat.append(len(a) / 48000); n = 0
        for i, q in enumerate(LO[k]):
            y = a[int(cat[i] * 48000): int(cat[i + 1] * 48000)].copy(); on = np.where([np.abs(y[j:j + 480]).max() > .012 for j in range(0, len(y) - 480, 480)])[0]; s0 = max(0, on[0] * 480 - 2400); y = y[s0: min(len(y), on[-1] * 480 + 5760)]; y[:240] *= np.linspace(0, 1, 240); m = min(1440, len(y)); y[-m:] *= np.linspace(1, 0, m); g = w[n: n + ns[i]]; n += ns[i]; t0 = cat[i] + s0 / 48000; en = A[q]["en"]; d = len(y) / 48000
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", "48000", "-ac", "1", "-i", "-", "-c:a", "pcm_s16le", OUT + ma(en) + ".wav"], input=y.tobytes(), check=True); T[ma(en)] = {"ai": A[q]["ai"], "en": en, "dur": round(d, 3), "words": [[z["text"], round(max(0, z["start"] - t0), 3), round(min(d, z["end"] - t0), 3)] for z in g]}; toc = ns[i] / d
            if (ns[i] > 3 and not 1.2 < toc < 4.6) or (i and hep[i - 1] < 120): print("XEM LẠI", q, f"{toc:.1f} từ/s", f"lặng trước {hep[i - 1] if i else '-'} ms", en[:50])
        print(k, len(ns), "câu", round(len(a) / 48000, 1), "s | lặng ngắn nhất", min(hep or [0]), "ms")
    json.dump(T, open(TJ, "w"), ensure_ascii=False, separators=(",", ":")); print("tổng", len(T), "câu", round(sum(v["dur"] for v in T.values())), "s")
