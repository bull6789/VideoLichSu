"""Chen khoang lang (ngat nghi) vao giong doc theo doan van va theo PAUSE trong plan.py.
Dung: python3 ngat_nghi.py <thu_muc_lam_viec>
- Lan dau: luu ban goc thanh sents_goc.json + audio_goc.mp3; cac lan sau luon tinh tu ban goc.
- plan.py (tuy chon): PAUSE_PARA (giay, mac dinh 0.7) = nghi giua 2 doan van;
  PAUSE = {chi_so_cau: giay} = nghi them TRUOC cau do (cu lat, cau gay soc). 0 de bo.
"""
import json, os, shutil, subprocess, sys, importlib.util
import numpy as np
W = sys.argv[1]; SR = 44100
spec = importlib.util.spec_from_file_location("p", f"{W}/plan.py"); P = importlib.util.module_from_spec(spec); spec.loader.exec_module(P)
if not os.path.exists(f"{W}/sents_goc.json"):
    shutil.copy(f"{W}/sents.json", f"{W}/sents_goc.json"); shutil.copy(f"{W}/audio.mp3", f"{W}/audio_goc.mp3")
d = json.load(open(f"{W}/sents_goc.json")); S = d["sents"]
para = getattr(P, "PAUSE_PARA", 0.7); extra = getattr(P, "PAUSE", {})
raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", f"{W}/audio_goc.mp3", "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"],
                     capture_output=True, check=True).stdout
a = np.frombuffer(raw, np.int16)
parts, shift, last, total = [], 0.0, 0, 0.0
for i, s in enumerate(S):
    pz = 0.0
    if i > 0:
        if s["p"] != S[i - 1]["p"]: pz = para
        if i in extra: pz = extra[i] if s["p"] == S[i - 1]["p"] else max(extra[i], para)
    if pz > 0:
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
