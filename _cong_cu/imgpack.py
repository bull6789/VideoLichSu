"""Dung video tu goi anh AI + giong doc. Dung chung cho moi tap.
Du an (PROJ) can: audio.mp3, sents.json (align_v), img/ (anh), plan.py:
  PLAN = [(sent_idx, [shot, ...]), ...]   shot = dict(img=, c=(cx,cy,z), lab='DN'|'ST'|None, cap=, src=, big=, mode=)
  HOOK = ("dong vang", "DONG TRANG TO")
  GFX  = {ten: ham(W,H)->PIL.Image}  (do hoa tu ve, dung nhu anh: img="G:ten")
  KEYS = [...]  tu khoa to vang them
  CLIPS = {1: dict(a=giay, b=giay, head="...\n..."), ...}
  FOCUS = {img: (cx0, cx1)} (cho clip doc)
Chay: python3 imgpack.py PROJ still t1,t2 | PROJ part k/n | PROJ vert 1,2
"""
import os, sys, re, json, subprocess, importlib.util
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

PROJ = sys.argv[1]
spec = importlib.util.spec_from_file_location("plan", f"{PROJ}/plan.py"); P = importlib.util.module_from_spec(spec); spec.loader.exec_module(P)
W, H = 1920, 1080
FPS = getattr(P, "FPS", 24)
import os as _os
FONT = _os.environ.get("HSLS_FONT", _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "font", "Montserrat.ttf"))
SJ = json.load(open(f"{PROJ}/sents.json")); SENTS = SJ["sents"]; AUD_T = SJ["T"]
TOTAL = AUD_T + 2.5
XF = 0.35

_fc = {}
def F(size, w="Bold"):
    k = (size, w)
    if k not in _fc:
        f = ImageFont.truetype(FONT, size); f.set_variation_by_name(w); _fc[k] = f
    return _fc[k]


# ------------------------------------------------------------------ timeline
def build_shots():
    shots = []
    starts = [SENTS[i]["start"] for i, _ in P.PLAN]
    for k, (si, lst) in enumerate(P.PLAN):
        t0 = 0.0 if k == 0 else SENTS[si]["start"]
        t1 = SENTS[P.PLAN[k + 1][0]]["start"] if k + 1 < len(P.PLAN) else TOTAL
        n = len(lst); d = (t1 - t0) / n
        for j, sh in enumerate(lst):
            s = dict(sh); s["t0"] = t0 + j * d; s["t1"] = t0 + (j + 1) * d
            s.setdefault("c", (0.5, 0.5, 1.0))
            shots.append(s)
    modes = ["in", "pan_r", "out", "pan_l", "in", "pan_d"]
    for k, s in enumerate(shots):
        s.setdefault("mode", modes[k % len(modes)])
    return shots


# ------------------------------------------------------------------ subtitles
def wrapn(text, n=46):
    words, lines, cur = text.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 > n and cur: lines.append(cur); cur = w
        else: cur = (cur + " " + w).strip()
    if cur: lines.append(cur)
    return lines


def chunks_for(text):
    if len(wrapn(text)) <= 2: return [text]
    parts = re.split(r"(?<=,)\s+", text); out, cur = [], ""
    for p in parts:
        cand = (cur + " " + p).strip()
        if cur and len(wrapn(cand)) > 2: out.append(cur); cur = p
        else: cur = cand
    if cur: out.append(cur)
    final = []
    for c in out:
        while len(wrapn(c)) > 2:
            ws = c.split(); half = len(ws) // 2; final.append(" ".join(ws[:half])); c = " ".join(ws[half:])
        final.append(c)
    return final


def build_subs():
    subs = []
    for s in SENTS:
        cs = chunks_for(s["text"]); L = [max(1, len(c.split())) for c in cs]
        tot = sum(L); t = s["start"]; dur = s["end"] - s["start"]
        for c, l in zip(cs, L):
            d = dur * l / tot; subs.append((t + 0.05, t + d, c)); t += d
    return subs


SUBS = build_subs()
NUMW = {"một", "hai", "ba", "bốn", "năm", "sáu", "bảy", "tám", "chín", "mười", "trăm", "nghìn", "mươi", "lăm", "tư", "mốt", "vạn", "lẻ"}


def mark(text):
    ws = text.split(); hl = [False] * len(ws)
    low = [re.sub(r"[^\wÀ-ỹ]", "", w).lower() for w in ws]
    for k in P.KEYS:
        kk = k.lower().split()
        for s in range(len(ws) - len(kk) + 1):
            if low[s:s + len(kk)] == kk:
                for j in range(s, s + len(kk)): hl[j] = True
    for j, w in enumerate(ws):
        if re.search(r"\d", w): hl[j] = True
    for j in range(len(ws) - 1):
        if low[j] in NUMW and (low[j + 1] in NUMW or low[j + 1] in ("vạn", "lần", "năm", "tuổi", "ngày", "chiếc")):
            if low[j] == "năm" and low[j + 1] not in NUMW: continue
            hl[j] = True; hl[j + 1] = True
    return list(zip(ws, hl))


def wrap_words(words, f, maxw):
    lines, cur = [], []
    for w in words:
        test = " ".join(x for x, _ in cur + [w])
        if cur and f.getlength(test) > maxw: lines.append(cur); cur = [w]
        else: cur.append(w)
    if cur: lines.append(cur)
    return lines


def to_np(im, y0=0, x0=0):
    a = np.asarray(im)
    ys, xs = np.where(a[:, :, 3] > 0)
    if len(ys) == 0: return None
    yy0, yy1, xx0, xx1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    sub = a[yy0:yy1, xx0:xx1].astype(np.float32)
    return (y0 + yy0, x0 + xx0, sub[:, :, :3], sub[:, :, 3:] / 255.0)


def comp(frame, ov, alpha=1.0, dy=None, dx=None):
    if ov is None or alpha <= 0: return
    y0, x0, rgb, a = ov
    if dy is not None: y0, x0 = dy, dx
    h, w = a.shape[:2]
    reg = frame[y0:y0 + h, x0:x0 + w].astype(np.float32)
    h2, w2 = reg.shape[:2]
    aa = a[:h2, :w2] * alpha
    frame[y0:y0 + h2, x0:x0 + w2] = (reg * (1 - aa) + rgb[:h2, :w2] * aa).astype(np.uint8)


def sub_render(text, width, fs, lh, boxh, top):
    f = F(fs, "Bold"); lines = wrap_words(mark(text), f, width - 150)
    im = Image.new("RGBA", (width, boxh), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    y = boxh - 34 - lh * len(lines) if top is None else boxh / 2 - lh * len(lines) / 2
    sp = f.getlength(" ")
    for ln in lines:
        tw = sum(f.getlength(w) for w, _ in ln) + sp * (len(ln) - 1); x = (width - tw) / 2
        for w, h in ln:
            d.text((x, y), w, font=f, fill=(255, 210, 58) if h else (255, 255, 255), stroke_width=6, stroke_fill=(0, 0, 0))
            x += f.getlength(w) + sp
        y += lh
    return im


_sc = {}
def sub_ov(text):
    if text not in _sc: _sc[text] = to_np(sub_render(text, W, 54, 72, 300, None), H - 300, 0)
    return _sc[text]


# ------------------------------------------------------------------ images
_img = {}
def load(name):
    if name in _img: return _img[name]
    if name.startswith("G:"):
        im = P.GFX[name[2:]](W, H, load)
    else:
        p = [f"{PROJ}/img/{name}{e}" for e in (".jpg", ".png", ".jpeg")]
        im = Image.open(next(x for x in p if os.path.exists(x))).convert("RGB").resize((W, H), Image.LANCZOS)
    a = np.asarray(im.convert("RGB")).copy(); _img[name] = a; return a


def view(a, c, mode, u, ow=W, oh=H, amt=0.05):
    cx, cy, z0 = c
    z = z0 * (1 + amt * (u if mode in ("in", "pan_r", "pan_l", "pan_d") else 1 - u))
    if mode == "pan_r": cx += (u - 0.5) * 0.04
    if mode == "pan_l": cx -= (u - 0.5) * 0.04
    if mode == "pan_d": cy += (u - 0.5) * 0.035
    s = max(ow / W, oh / H) * z
    hw, hh = ow / s / W / 2, oh / s / H / 2
    cx = min(max(cx, hw), 1 - hw); cy = min(max(cy, hh), 1 - hh)
    M = np.float32([[s, 0, ow / 2 - s * cx * W], [0, s, oh / 2 - s * cy * H]])
    return cv2.warpAffine(a, M, (ow, oh), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


# ------------------------------------------------------------------ overlays
def pill(d, x, y, text, fs=34, fg=(255, 246, 225), bg=(20, 14, 10, 205), bar=(200, 50, 43), anchor="l"):
    f = F(fs); w = d.textlength(text, font=f); h = fs + 26
    if anchor == "r": x = x - w - 48
    if anchor == "c": x = x - (w + 48) / 2
    d.rounded_rectangle([x, y, x + w + 48, y + h], 10, fill=bg)
    if bar: d.rectangle([x, y, x + 10, y + h], fill=bar)
    d.text((x + 28, y + 11), text, font=f, fill=fg)
    return h


def big_text(d, text, y, fs=96, col=(255, 255, 255), maxw=W - 160, cx=W / 2):
    for k, ln in enumerate(text.split("\n")):
        f = F(fs, "Black")
        while d.textlength(ln, font=f) > maxw and fs > 30: fs -= 6; f = F(fs, "Black")
        d.text((cx, y + k * fs * 1.18), ln, font=f, fill=col, stroke_width=max(4, fs // 11), stroke_fill=(0, 0, 0), anchor="mm")


LAB = {"DN": ("TIỂU THUYẾT · DIỄN NGHĨA", (150, 70, 170)), "ST": ("SỬ THẬT", (40, 110, 190)),
       "HC": ("HƯ CẤU · VAI CỦA BẠN", (190, 120, 30)), "TT": ("TRUYỀN THUYẾT", (120, 120, 120)),
       "TH": ("TIỂU THUYẾT · THỦY HỬ", (150, 70, 170))}


def shot_ov(sh):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); y = 44; any_ = False
    if sh.get("lab"):
        t, col = LAB[sh["lab"]]; y += pill(d, 50, y, t, 34, bg=col + (235,), bar=(255, 255, 255)) + 14; any_ = True
    if sh.get("cap"): pill(d, 50, y, sh["cap"], 34); any_ = True
    if sh.get("src"): pill(d, W - 50, 120, "Nguồn: " + sh["src"], 26, (246, 231, 176), bar=None, anchor="r"); any_ = True
    if sh.get("big"): big_text(d, sh["big"], sh.get("big_y", 230), sh.get("big_fs", 92)); any_ = True
    return to_np(im) if any_ else None


def hook_ov():
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 330], fill=(0, 0, 0, 110))
    big_text(d, P.HOOK[0], 110, 78, (255, 210, 58)); big_text(d, P.HOOK[1], 235, 120, (255, 255, 255))
    return to_np(im)


def logo_ov():
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((W - 50, 70), "HỒ SƠ LỊCH SỬ", font=F(30, "Black"), fill=(255, 246, 225, 200), anchor="ra", stroke_width=3, stroke_fill=(0, 0, 0, 160))
    return to_np(im)


def wm_ov(w=760, fs=58):
    im = Image.new("RGBA", (w, 90), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((w / 2, 45), "HỒ SƠ LỊCH SỬ", font=F(fs, "Black"), fill=(255, 255, 255, 255), anchor="mm", stroke_width=3, stroke_fill=(0, 0, 0, 255))
    return to_np(im)


def bounce(t, lo, hi, v):
    span = hi - lo; p = (t * v) % (2 * span); return lo + (p if p < span else 2 * span - p)


GRAD = np.linspace(0, 0.6, 320, dtype=np.float32)[:, None, None]


def frame_at(shots, k, tg, ovc, HOOK, LOGO, WM):
    sh = shots[k]; u = (tg - sh["t0"]) / max(0.01, sh["t1"] - sh["t0"])
    fr = view(load(sh["img"]), sh["c"], sh["mode"], u, amt=0.04 if sh["img"].startswith("G:") else 0.07)
    if k + 1 < len(shots) and tg > sh["t1"] - XF:
        nx = shots[k + 1]; w = (tg - (sh["t1"] - XF)) / XF
        fr = cv2.addWeighted(fr, 1 - w, view(load(nx["img"]), nx["c"], nx["mode"], 0), w, 0)
    if k not in ovc: ovc[k] = shot_ov(sh)
    comp(fr, ovc[k], min(1, (tg - sh["t0"]) / 0.3))
    cur = next((t for (a, b, t) in SUBS if a <= tg < b), None)
    if cur and not sh.get("nosub"):
        fr[H - 320:] = (fr[H - 320:].astype(np.float32) * (1 - GRAD)).astype(np.uint8); comp(fr, sub_ov(cur))
    if tg < 4.2: comp(fr, HOOK, 1.0 if tg < 3.6 else (4.2 - tg) / 0.6)
    elif not sh.get("end"):
        comp(fr, LOGO, 0.8)
        comp(fr, WM, 0.22, int(bounce(tg + 7, 150, H - 430, 38)), int(bounce(tg, 40, W - 800, 70)))
    fade = 1.0
    if tg < 0.5: fade = tg / 0.5
    if tg > TOTAL - 1.5: fade = max(0, (TOTAL - tg) / 1.5)
    if fade < 1: fr = (fr * fade).astype(np.uint8)
    return fr


def ffw(path, w, h):
    return subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-r", str(FPS), "-i", "-",
                             "-c:v", "libx264", "-preset", "veryfast", "-crf", "23", "-pix_fmt", "yuv420p", path], stdin=subprocess.PIPE)


# ------------------------------------------------------------------ vertical clips
VW, VH = 1080, 1920


def vtext(spec):
    im = Image.new("RGBA", (VW, VH), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for (txt, y, fs, col) in spec: big_text(d, txt, y, fs, col, maxw=VW - 90, cx=VW / 2)
    return to_np(im)


_vs = {}
def vsub(text):
    if text not in _vs: _vs[text] = to_np(sub_render(text, VW, 62, 84, 500, True), 1180, 0)
    return _vs[text]


_vg = {}
def vview(name, c, mode, u, amt=0.06):
    """Khung doc: anh thuong thi cat doc; do hoa (G:) thi giu nguyen ca bang, dat giua tren nen mo."""
    if not name.startswith("G:"):
        return view(load(name), c, mode, u, VW, VH, amt)
    if name not in _vg:
        a = load(name)
        bg = cv2.resize(a, (VW * 1920 // 1080 // 4, VH // 4)); bg = cv2.GaussianBlur(bg, (0, 0), 8)
        bg = cv2.resize(bg, (VW * 1920 // 1080, VH))[:, (VW * 1920 // 1080 - VW) // 2:][:, :VW]
        bg = (bg * 0.45).astype(np.uint8)
        fg = cv2.resize(a, (VW, VW * 1080 // 1920), interpolation=cv2.INTER_AREA)
        y0 = 560; bg[y0:y0 + fg.shape[0]] = fg
        _vg[name] = np.ascontiguousarray(bg)
    return _vg[name].copy()


def make_vert(cid, shots):
    c = P.CLIPS[cid]; a0, b0 = c["a"], c["b"]; hl = c["head"].split("\n")
    HEAD = vtext([(hl[0], 250, 78, (255, 210, 58))] + ([(hl[1], 345, 78, (255, 255, 255))] if len(hl) > 1 else []))
    CTA = vtext([("XEM BẢN ĐẦY ĐỦ", 800, 86, (255, 255, 255)), ("▶ HỒ SƠ LỊCH SỬ", 910, 86, (255, 210, 58))])
    WM = wm_ov(560, 46)
    topg = np.linspace(0.75, 0, 520, dtype=np.float32)[:, None, None]; botg = np.linspace(0, 0.7, 700, dtype=np.float32)[:, None, None]
    dur = b0 - a0 + (1.2 if c.get("cta", True) else 0); out = f"{PROJ}/clip{cid}_na.mp4"; ff = ffw(out, VW, VH)
    for n in range(int(dur * FPS)):
        tg = a0 + n / FPS; tq = min(tg, b0 - 0.01)
        k = next(i for i, s in enumerate(shots) if s["t0"] <= tq < s["t1"]); sh = shots[k]
        u = (tq - sh["t0"]) / (sh["t1"] - sh["t0"])
        cc = list(sh["c"]); f0 = P.FOCUS.get(sh["img"])
        if f0:  # lia cham: giu chu the trong khoang FOCUS, moi shot chi troi toi da 5% be ngang
            base = min(max(sh["c"][0], f0[0]), f0[1]); cc[0] = base + (u - 0.5) * 0.05
        fr = vview(sh["img"], (cc[0], cc[1], 1.0), "in", u)
        if k + 1 < len(shots) and tq > sh["t1"] - XF and tg < b0 - 0.3:
            nx = shots[k + 1]; w = (tq - (sh["t1"] - XF)) / XF; f1 = P.FOCUS.get(nx["img"])
            fr = cv2.addWeighted(fr, 1 - w, vview(nx["img"], (((min(max(nx["c"][0], f1[0]), f1[1]) - 0.025) if f1 else nx["c"][0]), nx["c"][1], 1.0), "in", 0), w, 0)
        fr[:520] = (fr[:520].astype(np.float32) * (1 - topg)).astype(np.uint8)
        fr[VH - 700:] = (fr[VH - 700:].astype(np.float32) * (1 - botg)).astype(np.uint8)
        comp(fr, HEAD)
        cur = next((t for (s0, s1, t) in SUBS if s0 <= tg < s1), None)
        if cur and tg < b0: comp(fr, vsub(cur))
        comp(fr, WM, 0.22, int(bounce(tg + 3, 520, 1100, 40)), int(bounce(tg, 20, VW - 580, 60)))
        if c.get("cta", True) and tg > b0 - 0.2:
            al = min(1, (tg - b0 + 0.2) / 0.4); fr = (fr * (1 - 0.55 * al)).astype(np.uint8); comp(fr, CTA, al)
        ff.stdin.write(np.ascontiguousarray(fr).tobytes())
    ff.stdin.close(); ff.wait()
    final = f"{PROJ}/{P.NAME}_" + c.get("suffix", f"doc_{cid}") + ".mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", out, "-ss", f"{a0}", "-t", f"{dur}", "-i", f"{PROJ}/audio.mp3",
                    "-filter_complex", f"[1:a]afade=t=in:d=0.15,afade=t=out:st={b0-a0-0.4}:d=0.6,apad[a]", "-map", "0:v", "-map", "[a]",
                    "-c:v", "libx264", "-preset", "medium", "-b:v", (f"{min(2000, int(85e6 * 8 / dur / 1000 - 128))}k" if c.get("vb") == "auto" else c.get("vb", "2M")), "-maxrate", "2.5M", "-bufsize", "4M", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", "-shortest", final], check=True)
    print("done", final, flush=True)


if __name__ == "__main__":
    shots = build_shots(); mode = sys.argv[2]
    HOOK, LOGO, WM = hook_ov(), logo_ov(), wm_ov()
    if mode == "list":
        for k, s in enumerate(shots): print(k, s["img"], round(s["t0"], 1), round(s["t1"] - s["t0"], 1), s.get("lab"), s.get("cap"))
    elif mode == "sheet":
        os.makedirs(f"{PROJ}/prev", exist_ok=True); ovc = {}; ims = []
        for k, s in enumerate(shots):
            tg = (s["t0"] + s["t1"]) / 2
            ims.append(Image.fromarray(frame_at(shots, k, tg, ovc, HOOK, LOGO, WM)).resize((384, 216)))
        for p in range(0, len(ims), 30):
            sh = Image.new("RGB", (5 * 384, 6 * 216))
            for i, im in enumerate(ims[p:p + 30]): sh.paste(im, ((i % 5) * 384, (i // 5) * 216))
            sh.save(f"{PROJ}/prev/sheet_{p//30}.jpg", quality=80)
        print(len(ims), "shots")
    elif mode == "part":
        part, n = [int(x) for x in sys.argv[3].split("/")]
        n0, n1 = int(len(shots) * part / n), int(len(shots) * (part + 1) / n)
        f0, f1 = round(shots[n0]["t0"] * FPS), round((shots[n1 - 1]["t1"] if n1 < len(shots) else TOTAL) * FPS)
        ff = ffw(f"{PROJ}/part{part}.mp4", W, H); ovc = {}; k = n0
        for fn in range(f0, f1):
            tg = fn / FPS
            while k + 1 < len(shots) and tg >= shots[k]["t1"]: k += 1
            ff.stdin.write(np.ascontiguousarray(frame_at(shots, k, tg, ovc, HOOK, LOGO, WM)).tobytes())
        ff.stdin.close(); ff.wait(); print("done part", part, flush=True)
    elif mode == "vert":
        for c in sys.argv[3].split(","): make_vert(int(c), shots)
