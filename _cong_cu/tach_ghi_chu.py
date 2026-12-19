"""Tach ghi chu am thanh trong ngoac vuong khoi ban doc (cung quy uoc voi kenh truyen ma).
Dung: python3 tach_ghi_chu.py 01_BAN_DOC.txt script.txt ghi_chu.json
- [Im lặng 1 giây] / [Ngừng 1,5 giây] -> khoang lang truoc cau dung ngay sau ghi chu.
- [Tiếng trống trận], [Tiếng sấm], [Tiếng tim đập], [Tiếng búa chém], [Tiếng chuông chùa], [Tiếng gió rít]...
  -> hieu ung dat dung luc cau ngay sau ghi chu bat dau.
Muse KHONG doc ghi chu trong ngoac vuong; may can phu de theo script.txt da bo ghi chu.
"""
import re, json, sys, unicodedata
src, out_txt, out_json = sys.argv[1:4]
raw = open(src, encoding="utf-8").read()
MAP = [("trống trận", "trong_tran"), ("trống", "trong"), ("tim", "tim"), ("sấm", "sam"), ("sét", "sam"),
       ("chuông", "chuong"), ("búa", "kim_loai"), ("đao", "kim_loai"), ("kiếm", "kim_loai"), ("gươm", "kim_loai"),
       ("binh khí", "kim_loai"), ("ầm", "impact"), ("va", "impact"), ("đổ", "impact"), ("nổ", "impact"),
       ("gió", "whoosh"), ("vút", "whoosh"), ("chuyển", "whoosh"), ("sóng", "whoosh")]
def sfx_name(t):
    t = t.lower()
    for k, v in MAP:
        if k in t: return v
    return None
paras = [p for p in raw.strip().split("\n\n") if p.strip()]
notes, clean_paras, si = [], [], 0
for p in paras:
    toks = re.split(r"(\[[^\]]*\])", p)
    text = ""; pending = []
    for tk in toks:
        if tk.startswith("["):
            pending.append(tk[1:-1].strip()); continue
        text += tk
    # gan ghi chu vao cau: tach lai tung phan de biet ghi chu dung truoc cau nao
    cur = ""; sent_before = si
    for tk in toks:
        if tk.startswith("["):
            n_before = len([s for s in re.split(r"(?<=[\.\?\!:])\s+", re.sub(r"\s+", " ", cur).strip()) if s.strip()]) if cur.strip() else 0
            # neu ghi chu nam giua cau thi gan vao cau ke tiep
            notes.append(dict(sent=si + n_before, text=tk[1:-1].strip()))
        else:
            cur += tk
    c = re.sub(r"[ \t]+", " ", text).strip(); c = re.sub(r"\s+([,\.\?\!:…])", r"\1", c)
    if c:
        clean_paras.append(c)
        si += len([s for s in re.split(r"(?<=[\.\?\!:])\s+", re.sub(r"\s+", " ", c)) if s.strip()])
ev = []
for n in notes:
    t = n["text"]; m = re.search(r"(im lặng|ngừng|nghỉ)\s*([\d,\.]+)?\s*giây", t.lower())
    if m:
        sec = float((m.group(2) or "1").replace(",", ".")); ev.append(dict(sent=n["sent"], pause=sec, note=t))
    else:
        nm = sfx_name(t); ev.append(dict(sent=n["sent"], sfx=nm, note=t))
open(out_txt, "w", encoding="utf-8").write("\n\n".join(clean_paras) + "\n")
json.dump(ev, open(out_json, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"ghi chu: {len(ev)} ({sum('pause' in e for e in ev)} khoang lang, {sum(bool(e.get('sfx')) for e in ev)} hieu ung, "
      f"{sum(('sfx' in e) and not e['sfx'] for e in ev)} khong nhan ra)")
