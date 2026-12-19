"""Tron hieu ung am thanh (nen + diem nhan) vao giong doc, ket qua ghi de audio.mp3.
Dung: python3 tron_am.py <thu_muc_lam_viec>   (chay SAU ngat_nghi.py)
plan.py (tuy chon):
  NEN = "nen_toi" | "gio" | "chien" | "song" | None ; NEN_DB = -27 (nen rat nho, tu ha them khi dang doc)
  SFX = [(chi_so_cau, lech_giay, "ten", db), ...]  ten trong _cong_cu/sfx: whoosh impact trong trong_tran tim sam kim_loai chuong
        (lech_giay am = truoc khi cau bat dau). Mac dinh co them "impact" -12 dB o giay 0 cho hook.
  SFX_HOOK = False de tat impact mo dau.
Hieu ung de nho, duoi giong doc (diem nhan thuong -14 den -20 dB).
"""
import json, os, shutil, subprocess, sys, importlib.util
import numpy as np
from scipy.io import wavfile
W = sys.argv[1]; T0 = os.path.dirname(os.path.abspath(__file__)); SR = 44100
if not os.path.isdir(f"{T0}/sfx"): subprocess.run([sys.executable, f"{T0}/tao_sfx.py"], check=True)
spec = importlib.util.spec_from_file_location("p", f"{W}/plan.py"); P = importlib.util.module_from_spec(spec); spec.loader.exec_module(P)
src = f"{W}/audio_giong.mp3"
shutil.copy(f"{W}/audio.mp3", src)  # audio.mp3 luc nay la giong doc da ngat nghi
raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", src, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True, check=True).stdout
v = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
S = json.load(open(f"{W}/sents.json"))["sents"]
n = len(v) + int(2.6 * SR); mix = np.zeros(n, np.float32); mix[:len(v)] += v
def load(name):
    sr, x = wavfile.read(f"{T0}/sfx/{name}.wav"); return x.astype(np.float32) / 32768
db = lambda g: 10 ** (g / 20)
nen = getattr(P, "NEN", "nen_toi")
if nen:
    b = load(nen); reps = int(np.ceil(n / len(b))); bed = np.tile(b, reps)[:n] * db(getattr(P, "NEN_DB", -27))
    w = int(0.05 * SR); e = np.sqrt(np.convolve(np.pad(v, (0, n - len(v))) ** 2, np.ones(w) / w, "same"))
    duck = np.where(e > 0.02, db(-5), 1.0).astype(np.float32)
    k = int(0.3 * SR); duck = np.convolve(duck, np.ones(k) / k, "same")
    f = int(2 * SR); bed[:f] *= np.linspace(0, 1, f); bed[-f:] *= np.linspace(1, 0, f)
    mix += bed * duck
ev = list(getattr(P, "SFX", []))
if os.path.exists(f"{W}/ghi_chu.json") and getattr(P, "DUNG_GHI_CHU", True):  # [Tiếng ...] trong ban doc
    for e in json.load(open(f"{W}/ghi_chu.json")):
        if e.get("sfx"):
            g = -14 if e["sfx"] in ("trong_tran", "impact") else -17
            if e["sent"] < len(S): ev.append((e["sent"], -0.15, e["sfx"], g))
            else: ev.append((len(S) - 1, S[-1]["end"] - S[-1]["start"] + 0.2, e["sfx"], g))
if getattr(P, "SFX_HOOK", True): ev.append((None, 0.0, "impact", -12))
for idx, off, name, g in ev:
    t = (S[idx]["start"] if idx is not None else 0.0) + off
    x = load(name) * db(g); i = max(0, int(t * SR)); m = min(len(x), n - i)
    if m > 0: mix[i:i + m] += x[:m]
pk = np.max(np.abs(mix))
if pk > 0.97: mix *= 0.97 / pk
wavfile.write(f"{W}/mix.wav", SR, (mix * 32767).astype(np.int16))
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{W}/mix.wav", "-c:a", "libmp3lame", "-b:a", "192k", f"{W}/audio.mp3"], check=True)
print(f"tron am: nen={nen}, {len(ev)} hieu ung")
