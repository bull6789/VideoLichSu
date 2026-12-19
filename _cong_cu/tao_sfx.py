"""Tao thu vien hieu ung am thanh (tu tong hop, khong ban quyen) vao _cong_cu/sfx/*.wav.
Chay lai bat ky luc nao: python3 tao_sfx.py
"""
import os
import numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile

SR = 44100
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sfx")
rng = np.random.default_rng(7)


def t(d): return np.arange(int(d * SR)) / SR
def lp(x, f, o=4): return sosfilt(butter(o, f, "low", fs=SR, output="sos"), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, "high", fs=SR, output="sos"), x)
def bp(x, a, b, o=2): return sosfilt(butter(o, [a, b], "band", fs=SR, output="sos"), x)
def noise(d): return rng.standard_normal(int(d * SR))
def brown(d):
    x = np.cumsum(noise(d)); x -= np.linspace(x[0], x[-1], len(x)); return hp(x, 20)
def norm(x, peak=0.9): return x / (np.max(np.abs(x)) + 1e-9) * peak
def fade(x, a=0.01, b=0.05):
    n = len(x); ea = min(int(a * SR), n // 2); eb = min(int(b * SR), n // 2)
    x[:ea] *= np.linspace(0, 1, ea); x[n - eb:] *= np.linspace(1, 0, eb); return x


def whoosh(d=0.9):
    x = noise(d); tt = t(d); u = np.sin(np.pi * tt / d)
    y = lp(x, 700) * (1 - u) + bp(x, 1200, 5000) * u
    env = np.sin(np.pi * tt / d) ** 2
    return fade(norm(y * env, 0.8))


def impact(d=2.0):
    tt = t(d)
    f = 55 + 40 * np.exp(-tt * 12)
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 2.2)
    hit = lp(noise(d), 1500) * np.exp(-tt * 25)
    tail = lp(brown(d), 200) * np.exp(-tt * 1.5) * 0.3
    return fade(norm(body + 0.6 * hit + tail, 0.95), 0.002, 0.3)


def trong(d=1.0):
    tt = t(d)
    f = 95 * np.exp(-tt * 3) + 55
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 5)
    x += lp(noise(d), 900) * np.exp(-tt * 40) * 0.5
    return fade(norm(x, 0.95), 0.001, 0.2)


def trong_tran(d=4.0):
    out = np.zeros(int(d * SR)); h = trong()
    for k, (st, g) in enumerate([(0, 1), (0.5, .7), (1.0, 1), (1.5, .7), (2.0, 1), (2.25, .8), (2.5, 1), (3.0, 1)]):
        i = int(st * SR); n = min(len(h), len(out) - i); out[i:i + n] += h[:n] * g
    return fade(norm(out, 0.9), 0.001, 0.3)


def tim(d=1.8):
    out = np.zeros(int(d * SR)); tt = t(0.25)
    beat = np.sin(2 * np.pi * 50 * tt) * np.exp(-tt * 18)
    for st, g in ((0.0, 1), (0.28, 0.75), (0.9, 1), (1.18, 0.75)):
        i = int(st * SR); out[i:i + len(beat)] += beat * g
    return fade(norm(lp(out, 300), 0.9), 0.001, 0.1)


def sam(d=4.0):
    tt = t(d)
    env = np.exp(-tt * 1.1) * (1 + 0.6 * np.abs(lp(noise(d), 6)) * 8)
    crack = hp(noise(d), 1500) * np.exp(-tt * 9) * 0.6
    x = lp(brown(d), 400) * env + crack
    return fade(norm(x, 0.9), 0.003, 0.8)


def kim_loai(d=2.0):
    tt = t(d); x = np.zeros_like(tt)
    for f, a, dec in ((523, 1, 3), (1347, .6, 4), (2210, .45, 6), (3120, .3, 8), (4480, .2, 10)):
        x += a * np.sin(2 * np.pi * f * tt) * np.exp(-tt * dec)
    x += hp(noise(d), 3000) * np.exp(-tt * 60) * 0.5
    return fade(norm(x, 0.85), 0.001, 0.3)


def chuong(d=5.0):
    tt = t(d); x = np.zeros_like(tt)
    for f, a, dec in ((196, 1, .6), (392, .5, .8), (523, .35, 1.1), (784, .25, 1.4), (1046, .15, 2)):
        x += a * np.sin(2 * np.pi * f * tt) * np.exp(-tt * dec) * (1 + 0.1 * np.sin(2 * np.pi * 3 * tt))
    return fade(norm(x, 0.8), 0.003, 0.8)


def nen_toi(d=30.0):
    """Nen tram, u am (lap lai duoc)."""
    tt = t(d)
    x = 0.5 * np.sin(2 * np.pi * 55 * tt) * (0.7 + 0.3 * np.sin(2 * np.pi * tt / 7.5))
    x += 0.3 * np.sin(2 * np.pi * 82.4 * tt) * (0.7 + 0.3 * np.sin(2 * np.pi * tt / 10))
    x += 0.25 * np.sin(2 * np.pi * 110 * tt + 1) * (0.5 + 0.5 * np.sin(2 * np.pi * tt / 15))
    x += lp(brown(d), 300) * 0.4
    x = norm(x, 0.7)
    k = int(2 * SR); x[:k] = x[:k] * np.linspace(0, 1, k) + x[-k:] * np.linspace(1, 0, k); return x[:-k]


def gio(d=30.0):
    """Nen gio (lap lai duoc)."""
    x = noise(d); tt = t(d)
    mod = 0.5 + 0.5 * np.sin(2 * np.pi * tt / 6) * np.sin(2 * np.pi * tt / 9.7)
    y = bp(x, 250, 1200) * (0.3 + 0.7 * mod) + lp(brown(d), 200) * 0.5
    y = norm(y, 0.7)
    k = int(2 * SR); y[:k] = y[:k] * np.linspace(0, 1, k) + y[-k:] * np.linspace(1, 0, k); return y[:-k]


def chien(d=30.0):
    """Nen chien truong xa: gio + trong tran rat xa."""
    y = gio(d + 2)[: int(d * SR) - 2 * SR] * 0.8
    h = lp(trong(), 300)
    for st in np.arange(0.5, len(y) / SR - 1, 1.6):
        i = int(st * SR); n = min(len(h), len(y) - i); y[i:i + n] += h[:n] * 0.35
    return norm(y, 0.7)


def song(d=30.0):
    """Nen song bien."""
    x = noise(d); tt = t(d)
    env = 0.25 + 0.75 * (0.5 + 0.5 * np.sin(2 * np.pi * tt / 5.5)) ** 2
    y = lp(x, 1200) * env + lp(brown(d), 150) * 0.6
    y = norm(y, 0.7)
    k = int(2 * SR); y[:k] = y[:k] * np.linspace(0, 1, k) + y[-k:] * np.linspace(1, 0, k); return y[:-k]


SFX = dict(whoosh=whoosh, impact=impact, trong=trong, trong_tran=trong_tran, tim=tim, sam=sam,
           kim_loai=kim_loai, chuong=chuong, nen_toi=nen_toi, gio=gio, chien=chien, song=song)

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for k, fn in SFX.items():
        x = fn().astype(np.float32)
        wavfile.write(os.path.join(OUT, k + ".wav"), SR, (x * 32767).astype(np.int16))
        print(k, round(len(x) / SR, 1), "s")
