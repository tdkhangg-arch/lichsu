# Phân vai giọng đọc. voice_id để trống tới khi chủ kênh nghe thử và chọn. Model eleven_v4, 1 take mỗi câu.
# TAG: chỉ dẫn diễn xuất đặt trước câu (chỉ số dòng như trong expr.py). Thử thẻ ở câu nghe thử trước khi thu cả phim.
from script import CH
CAST = {
 "N": ("Người kể", "Nam 30-40, ấm, hóm hỉnh, nói như kể chuyện cho bạn thân; biết hạ giọng ở đoạn buồn", "The people are laughing. Their shadows aren't."),
 "Y": ("Tun / Zero", "Nam trẻ. Lúc 16 tuổi: rụt rè, nói nhỏ, hơi thở lẫn vào lời. Lúc 23: cùng giọng đó nhưng trầm, chậm, bình thản", "I did. It's a long way back up."),
 "S": ("Cái Bóng", "Nam trẻ trầm và khàn hơn Tun, thân mật, có duyên, như người anh sinh đôi", "You never asked. You only ever said goodnight."),
 "C": ("Cassian", "Nam, giọng Anh quý phái, mượt, ấm giả tạo; về cuối vỡ giọng", "Don't take it badly. Every light needs something to stand above."),
 "B": ("Bram", "Nam rất trầm, nặng, nói cực ít", "Kneel."),
 "W": ("Wren", "Nữ trẻ, tinh quái, kéo dài chữ như đang trêu mèo", "There you are. Now dance."),
 "P": ("Giáo sư", "Nam 70, khô khan, hơi lẩm cẩm, tốt bụng", "Zero. Four hundred years of students, and I have never had to write that down."),
 "H": ("Người xướng lễ", "Nam trung niên, sang sảng, trịnh trọng rồi lúng túng", "By the old law, any soul may challenge for it. Is there anyone?"),
 "K": ("Nhà vua", "Nam lớn tuổi, ngơ ngác như vừa ngủ dậy", "Who signed all of these?"),
}
# Ứng viên đã thu thử 29/12/2026 (mã -> tên, voice_id); chủ kênh đã duyệt bộ PICK.
AUDITION = {"N1":("Jon","Cp4ilDy8q36L6pszGCNr"),"N2":("Joe","5Xx8kcjjamcaKohQT5wv"),"N3":("Nik","BK54EYgZPb4sYkI91RFj"),
 "Y1":("Lip","DGqQmo441r9TwJq0migX"),"Y2":("Alex","idnnmCAmMKGKDzOULbzQ"),"Y3":("Archie","kmSVBPu7loj4ayNinwWM"),
 "S1":("Leo","xnU1wcYgM5PoDa3ASLsH"),"S2":("Locke","oaLGpwm7fYWDEFmlRuQk"),"S3":("Titan","f5KRUAmxOzuhrrp8V3zv"),
 "C1":("Josh","NXaTw4ifg0LAguvKuIwZ"),"C2":("William","NmpxQl3ZUbfh8HgoNCGM"),"B1":("Carter","qNkzaJoHLLdpvgh5tISm"),"B2":("Bjorn","ljo9gAlSqKOvF6D8sOsX"),
 "W1":("Brittney","esy0r39YPLQjOczyOib8"),"W2":("Veronica","ejl43bbp2vjkAFGSmAMa"),"P1":("Beezle","BBfN7Spa3cqLPH1xAS22"),"P2":("Alistair","8JCUMl9Ev0c6NwL19LvI"),
 "H1":("James","TyV764UpbFWIbpktlOOT"),"H2":("Elliott","642gSURPsKb4OdCDpkPc"),"K1":("Grampa","MKlLqCItoCkvdhrxgtLv"),"K2":("Older Joe","qxePw1S1QmBgjlU3GIy5")}
AUDITION["R1"] = ("Seth (Rook, 30/12/2026)", "cYFZSlrM2dt21SlCIokN")
PICK = {"N": "N1", "Y": "Y1", "S": "S1", "C": "C1", "B": "B1", "W": "W1", "P": "P2", "H": "H1", "K": "K1"}
TAG = {12:"[puzzled, gently]",33:"[suspicious]",37:"[warm, apologetic]",40:"[softly, almost kind]",43:"[whispers, tearful]",44:"[low, fierce]",47:"[breathless, scared]",48:"[a little hurt, then tender]",49:"[quietly, ashamed]",50:"[like sharing a secret]",51:"[proud, deep]",52:"[serious]",63:"[panting]",64:"[amused]",66:"[hesitant]",
 75:"[booming, bored]",77:"[flustered]",78:"[calm]",84:"[whispers, shaken]",85:"[dry, calm]",86:"[through gritted teeth]",94:"[quiet, cold]",97:"[deep, commanding]",99:"[conversational]",103:"[flat]",112:"[quiet]",115:"[playful, purring]",118:"[deadpan]",122:"[confused, panicking]",125:"[furious, cold]",128:"[polite]",
 135:"[mocking]",139:"[weak, smiling]",142:"[triumphant, laughing softly]",144:"[calm, echoing]",155:"[terrified, whispers]",156:"[firm, gentle]",157:"[desperate, shouting]",163:"[dry, satisfied]",169:"[voice breaking, whispers]",171:"[tired, warm]",172:"[curious, soft]",173:"[smug, playful]",174:"[very tender]",176:"[warm]",
 4:"[lowers voice, intrigued]",6:"[amused]",21:"[slower, sad]",27:"[hushed]",30:"[hushed, intrigued]",41:"[flat, quiet]",42:"[slow, soft]",67:"[softly]",82:"[deadpan]",89:"[grinning]",117:"[delighted]",141:"[hushed]",147:"[slow, awed]",149:"[very quiet]",152:"[building]",161:"[heavy]",164:"[smiling]",168:"[soft]",177:"[smiling, slow]"}
if __name__ == "__main__":
    rows = [r for c in CH for r in c[2]]; n = {}; k = {}
    for i, r in enumerate(rows): n[r[0]] = n.get(r[0], 0) + len(r[1]); k[r[0]] = k.get(r[0], 0) + 1
    assert all(i in TAG for i, r in enumerate(rows) if r[0] != "N"), [i for i, r in enumerate(rows) if r[0] != "N" and i not in TAG]
    assert set(n) == set(CAST)
    for s in CAST: print(f"{CAST[s][0]:16} {k[s]:4} câu {n[s]:6} ký tự | nghe thử {len(CAST[s][2])}")
    print("tổng", sum(n.values()), "| nghe thử 1 lượt", sum(len(v[2]) for v in CAST.values()))
