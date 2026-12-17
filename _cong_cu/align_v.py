"""Can thoi gian ban doc vao file am thanh. python3 align_v.py script.txt audio.mp3 out.json"""
import re, json, sys, numpy as np, librosa, scipy.signal as sg
script, audio, out = sys.argv[1:4]
paras = [p.strip() for p in open(script).read().strip().split('\n\n') if p.strip()]
def num_syl(tok):
    d = tok.replace('.', '')
    if not d.isdigit(): return 1
    n = int(d)
    if n < 10: return 1
    if n < 20: return 2
    if n < 100: return 3 if n % 10 else 2
    if n < 1000: return 5
    if n < 10000: return 8
    return 6
def syl(s):
    return sum(num_syl(t) if re.match(r'^\d', t) else 1 for t in re.findall(r"[\w\.]+", s))
sents = []
for pi, p in enumerate(paras):
    for s in re.split(r'(?<=[\.\?\!:])\s+', p):
        s = s.strip()
        if s: sents.append(dict(p=pi, text=s, syl=syl(s)))
y, sr = librosa.load(audio, sr=16000)
T = len(y) / sr
rms = librosa.feature.rms(y=y, frame_length=400, hop_length=160)[0]
db = 20 * np.log10(rms + 1e-9); thr = np.percentile(db, 95) - 32; sp = db > thr
first = int(np.argmax(sp)) / 100
P = []; i = 0; n = len(sp)
while i < n:
    if not sp[i]:
        j = i
        while j < n and not sp[j]: j += 1
        if (j - i) >= 12 and i > 0 and j < n: P.append((i / 100, (j - i) / 100))
        i = j
    else: i += 1
env = sg.savgol_filter(rms, 9, 2)
pk, _ = sg.find_peaks(env, distance=8, prominence=np.percentile(env, 90) * 0.08)
pk = pk[db[pk] > thr]; pkt = pk / 100
k = sum(s['syl'] for s in sents) / len(pkt)
cand = [first] + [a + d / 2 for a, d in P] + [T]
plen = [2.0] + [d for a, d in P] + [2.0]
cum = np.searchsorted(pkt, cand)
N = len(sents); M = len(cand)
best = np.full((N + 1, M), 1e18); bk = np.full((N + 1, M), -1, int); best[0, 0] = 0
for i in range(1, N + 1):
    s = sents[i - 1]['syl']; last = (i == N)
    big = (i < N and sents[i]['p'] != sents[i - 1]['p'])
    for j in (range(M - 1, M) if last else range(1, M - 1)):
        bonus = -2.0 * min(plen[j], 1.2) * (1.5 if big else 1.0) if not last else 0
        lo = max(0, j - 60); prev = best[i - 1, lo:j]
        if not np.isfinite(prev.min()) or prev.min() > 1e17: continue
        nuc = (cum[j] - cum[lo:j]) * k
        tot = prev + ((nuc - s) ** 2) / (s + 4)
        a = int(np.argmin(tot)); best[i, j] = tot[a] + bonus; bk[i, j] = lo + a
j = M - 1; b = [j]
for i in range(N, 0, -1):
    j = bk[i, j]; b.append(j)
b = b[::-1]
for i, s in enumerate(sents):
    s['start'] = round(cand[b[i]], 2); s['end'] = round(cand[b[i + 1]], 2)
json.dump(dict(T=T, sents=sents), open(out, 'w'), ensure_ascii=False, indent=0)
r = [s['syl'] / max(0.1, s['end'] - s['start']) for s in sents]
med = np.median(r)
bad = [(round(x, 2), s['start'], s['text'][:50]) for x, s in zip(r, sents) if x > med * 1.45 or x < med * 0.6]
print('T', round(T, 1), 'sents', N, 'median syl/s', round(med, 2), 'outliers', len(bad))
for x in bad: print(x)
