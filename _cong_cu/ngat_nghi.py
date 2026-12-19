"""Chen khoang lang (ngat nghi) vao giong doc theo doan van va theo PAUSE trong plan.py.
Dung: python3 ngat_nghi.py <thu_muc_lam_viec>
- Lan dau: luu ban goc thanh sents_goc.json + audio_goc.mp3; cac lan sau luon tinh tu ban goc.
- Muse da tu ngung theo 03_HUONG_DAN_GIONG_DOC.txt, nen cong cu chi BU cho du (khong cong don):
  khoang lang thuc te truoc cau = max(khoang lang san co, muc tieu).
- plan.py (tuy chon): PAUSE_PARA (giay, mac dinh 0.9) = muc tieu khoang lang khi chuyen doan;
  PAUSE = {chi_so_cau: giay} = muc tieu khoang lang TRUOC cau do, chi cho 2-3 cho gay can nhat neu Muse ngung chua du.
"""
import json, os, shutil, subprocess, sys, importlib.util
import numpy as np
W = sys.argv[1]; SR = 44100
spec = importlib.util.spec_from_file_location("p", f"{W}/plan.py"); P = importlib.util.module_from_spec(spec); spec.loader.exec_module(P)
if not os.path.exists(f"{W}/sents_goc.json"):
    shutil.copy(f"{W}/sents.json", f"{W}/sents_goc.json"); shutil.copy(f"{W}/audio.mp3", f"{W}/audio_goc.mp3")
d = json.load(open(f"{W}/sents_goc.json")); S = d["sents"]
para = getattr(P, "PAUSE_PARA", 0.9); extra = getattr(P, "PAUSE", {})
extra = dict(extra)
if os.path.exists(f"{W}/ghi_chu.json"):  # [Im lặng N giây] trong ban doc
    for e in json.load(open(f"{W}/ghi_chu.json")):
        if "pause" in e and 0 < e["sent"] < len(json.load(open(f"{W}/sents_goc.json"))["sents"]):
            extra[e["sent"]] = max(extra.get(e["sent"], 0), e["pause"])
raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", f"{W}/audio_goc.mp3", "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"],
                     capture_output=True, check=True).stdout
a = np.frombuffer(raw, np.int16)
parts, shift, last, total = [], 0.0, 0, 0.0
for i, s in enumerate(S):
    pz = 0.0
    if i > 0:
        target = 0.0
        if s["p"] != S[i - 1]["p"]: target = para
        if i in extra: target = max(target, extra[i])
        gap = max(0.0, s["start"] - S[i - 1]["end"])
        pz = max(0.0, target - gap)
    if pz > 0.05:
        cut = (S[i - 1]["end"] + s["start"]) / 2 if s["start"] > S[i - 1]["end"] else s["start"] - 0.03
        ci = int(cut * SR); parts.append(a[last:ci]); parts.append(np.zeros(int(pz * SR), np.int16)); last = ci
        shift += pz; total += pz
    s["start"] += shift; s["end"] += shift
parts.append(a[last:]); out = np.concatenate(parts)
d["T"] = d["T"] + total
json.dump(d, open(f"{W}/sents.json", "w"), ensure_ascii=False)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-", "-c:a", "libmp3lame", "-b:a", "192k",
                f"{W}/audio.mp3"], input=out.tobytes(), check=True)
print(f"ngat nghi: them {total:.1f}s, T moi = {d['T']:.1f}s")
