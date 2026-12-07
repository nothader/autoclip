"""StoryForge audio: Kokoro voices, synthesized SFX, a tense generated music bed, mixing."""
import hashlib
import os
import wave
from pathlib import Path

import numpy as np

SR = 44100
CACHE = Path(os.environ.get("SF_TTS_CACHE", Path.home() / ".cache" / "dinkcam" / "tts"))


def _t(d):
    return np.arange(int(SR * d)) / SR


def _noise(n, seed=0):
    return np.random.default_rng(seed).uniform(-1, 1, n)


def _lp(x, k=0.1):
    y = np.empty_like(x); acc = 0.0
    for i in range(len(x)):
        acc += k * (x[i] - acc); y[i] = acc
    return y


# ───────── TTS ─────────
_kok = None


def _kokoro():
    global _kok
    if _kok is None:
        from kokoro_onnx import Kokoro
        m, v = CACHE / "kokoro-v1.0.int8.onnx", CACHE / "voices-v1.0.bin"
        if not (m.exists() and v.exists()):
            raise RuntimeError(f"Kokoro model missing in {CACHE}: download kokoro-v1.0.int8.onnx and voices-v1.0.bin from "
                               "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/")
        _kok = Kokoro(str(m), str(v))
    return _kok


def tts(text, voice, speed=1.0):
    """Returns float32 mono at SR with leading/trailing silence trimmed."""
    key = hashlib.sha1(f"sf|{text}|{voice}|{speed}".encode()).hexdigest()[:16]
    f = CACHE / "sf_lines" / f"{key}.npy"
    if f.exists():
        return np.load(f)
    s, sr = _kokoro().create(text, voice=voice, speed=speed, lang="en-us")
    x = np.interp(np.arange(int(len(s) * SR / sr)) * sr / SR, np.arange(len(s)), s).astype(np.float32)
    a = np.abs(x); th = a.max() * 0.02
    idx = np.where(a > th)[0]
    if len(idx):
        x = x[max(0, idx[0] - int(0.02 * SR)): idx[-1] + int(0.06 * SR)]
    f.parent.mkdir(parents=True, exist_ok=True)
    np.save(f, x)
    return x


# ───────── SFX ─────────
def whoosh(d=0.35):
    n = int(SR * d); x = _noise(n, 1); f = np.linspace(0.02, 0.3, n); y = np.empty(n); acc = 0.0
    for i in range(n):
        acc += f[i] * (x[i] - acc); y[i] = acc
    return y * np.sin(np.linspace(0, np.pi, n)) * 0.8


def pop(d=0.08):
    t = _t(d); return np.sin(2 * np.pi * (1100 - 6000 * t) * t) * np.exp(-t * 45) * 0.5


def imsg(d=0.25):   # message "swoosh-ding"
    t = _t(d); return (np.sin(2 * np.pi * 1568 * t) * 0.3 + np.sin(2 * np.pi * 2093 * t) * 0.2) * np.exp(-t * 18)


def alarm(d=0.35):   # red flag
    t = _t(d); return np.sign(np.sin(2 * np.pi * (880 + 220 * (t < d / 2)) * t)) * 0.12 * np.exp(-t * 4)


def boom(d=1.2):
    t = _t(d); return (np.sin(2 * np.pi * (55 - 20 * t) * t) * 1.0 + _noise(len(t), 4) * 0.3 * np.exp(-t * 20)) * np.exp(-t * 3) * 0.9


def riser(d=1.5):
    t = _t(d); f = 150 * (10 ** (t / d))
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.12 + _lp(_noise(len(t), 8), 0.35) * 0.2) * (t / d) ** 2


def tick(d=0.04):
    t = _t(d); return np.sin(2 * np.pi * 2400 * t) * np.exp(-t * 140) * 0.3


SFX = dict(whoosh=whoosh, pop=pop, imsg=imsg, alarm=alarm, boom=boom, riser=riser, tick=tick)


# ───────── music: tense minor pulse ─────────
def _pluck(f, d, seed=0, damp=0.995):
    n = int(SR * d); p = max(2, int(SR / f)); buf = np.random.default_rng(seed).uniform(-1, 1, p); out = np.empty(n)
    for i in range(n):
        out[i] = buf[i % p]; buf[i % p] = damp * 0.5 * (buf[i % p] + buf[(i + 1) % p])
    return out


def music(duration, seed=3, bpm=96):
    rng = np.random.default_rng(seed)
    N = lambda m: 440 * 2 ** ((m - 69) / 12)
    key = 45 + int(rng.integers(0, 5))          # A2..C#3 minor
    prog = [[0, 3, 7], [8, 12, 15], [5, 8, 12], [7, 11, 14]]   # i - VI - iv - V
    beat = 60 / bpm; n = int(SR * (duration + 1)); out = np.zeros(n); t = 0.0; bi = 0
    while t < duration + 0.5:
        ch = prog[bi % 4]
        # pad
        tt = _t(beat * 4)
        pad = sum(np.sin(2 * np.pi * N(key + 12 + c) * tt) for c in ch) * 0.035 * np.minimum(1, tt / 0.6) * np.minimum(1, (beat * 4 - tt) / 0.4)
        s = int(SR * t); out[s:s + len(pad)] += pad[: max(0, n - s)]
        # 16th pluck pattern
        for k in range(16):
            if k % 4 == 3 and rng.random() < 0.5:
                continue
            m = key + 24 + ch[(k * 2) % 3] + (12 if k in (6, 14) else 0)
            s = int(SR * (t + k * beat / 4))
            if s >= n:
                break
            p = _pluck(N(m), beat * 0.6, seed=bi * 16 + k) * (0.07 if k % 2 else 0.1)
            out[s:s + len(p)] += p[: n - s]
        # heartbeat kick on 1 and the "and" of 1
        for off in (0, 0.28, 2, 2.28):
            s = int(SR * (t + off * beat))
            if s >= n:
                break
            kt = _t(0.25); kk = np.sin(2 * np.pi * (70 - 40 * kt) * kt) * np.exp(-kt * 16) * (0.5 if off in (0, 2) else 0.3)
            out[s:s + len(kk)] += kk[: n - s]
        t += beat * 4; bi += 1
    return out[: int(SR * duration)]


def write_wav(y, path):
    y16 = (np.clip(y, -1, 1) * 32767).astype(np.int16)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(y16.tobytes())


def cine(duration, seed=5):
    """Dark cinematic bed: low drone, slow heartbeat pulse, airy pad, swells every 8 s."""
    t = _t(duration + 0.5); rng = np.random.default_rng(seed)
    root = 41.2 * 2 ** (int(rng.integers(0, 5)) / 12)   # E1..G#1
    lfo = 0.6 + 0.4 * np.sin(2 * np.pi * 0.07 * t)
    drone = (np.sin(2 * np.pi * root * t) * 0.22 + np.sin(2 * np.pi * root * 1.5 * t) * 0.10 + np.sin(2 * np.pi * root * 2 * t) * 0.06) * lfo
    pad = sum(np.sin(2 * np.pi * root * m * t + rng.random() * 6) for m in (4, 4.76, 6, 8)) * 0.018 * (0.5 + 0.5 * np.sin(2 * np.pi * 0.05 * t))
    air = _lp(_noise(len(t), 11), 0.04) * 0.25
    out = drone + pad + air
    beat = 60 / 64
    for k in range(int(duration / beat) + 1):   # heartbeat
        for off, g in ((0, 0.45), (0.22, 0.3)):
            s = int(SR * (k * beat + off)); kt = _t(0.3); kk = np.sin(2 * np.pi * (58 - 30 * kt) * kt) * np.exp(-kt * 14) * g
            out[s:s + len(kk)] += kk[: max(0, len(out) - s)]
    for k in range(int(duration / 8)):   # swell
        s = int(SR * (k * 8 + 4)); sw = riser(2.0) * 0.6; out[s:s + len(sw)] += sw[: max(0, len(out) - s)]
    fade = int(SR * 0.8); out[:fade] *= np.linspace(0, 1, fade)
    return out[: int(SR * duration)]


def hit(d=1.0):
    t = _t(d); return (np.sin(2 * np.pi * (48 - 18 * t) * t) + _lp(_noise(len(t), 12), 0.2) * 0.6 * np.exp(-t * 8)) * np.exp(-t * 3.5) * 0.9


SFX.update(hit=hit)


def rustle(d=0.6):
    n = int(SR * d); x = _noise(n, 21); env = np.abs(np.sin(np.linspace(0, 7 * np.pi, n))) * np.exp(-np.linspace(0, 3, n))
    return (x - _lp(x, 0.2)) * env * 0.25


def flick(d=0.18):
    t = _t(d); x = _noise(len(t), 22); return (x - _lp(x, 0.3)) * np.exp(-t * 30) * 0.4


def clunk(d=0.7):
    t = _t(d); return (np.sin(2 * np.pi * 140 * t) * 0.6 + np.sin(2 * np.pi * 377 * t) * 0.3 + _noise(len(t), 23) * 0.2 * np.exp(-t * 40)) * np.exp(-t * 7) * 0.7


def ambience(kind, d, seed=0):
    n = int(SR * d); t = _t(d); base = _lp(_noise(n, 30 + seed), 0.02) * 0.6
    if kind in ("lawoffice", "office", "living", "dining", "bedroom", "kitchen", "church", "courtroom", "restaurant", "meeting"):
        out = base * 0.35
        if kind in ("lawoffice", "living"):   # ticking clock
            for k in range(int(d)):
                s = int(SR * (k + 0.1)); tk = tick() * 0.5; out[s:s + len(tk)] += tk[: max(0, n - s)]
        return out
    if kind in ("house", "street", "driveway"):
        out = base * 0.5; rng = np.random.default_rng(seed)
        for _ in range(int(d * 1.2)):   # birds
            s = int(SR * rng.uniform(0, d)); bt = _t(0.12); f = rng.uniform(2800, 4200)
            ch = np.sin(2 * np.pi * (f + 900 * np.sin(2 * np.pi * 18 * bt)) * bt) * np.exp(-bt * 20) * 0.05
            out[s:s + len(ch)] += ch[: max(0, n - s)]
        return out
    if kind == "porch":   # winter wind
        return _lp(_noise(n, 60 + seed), 0.05) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.35 * t)) * 0.8
    if kind == "vault":
        return base * 0.3 + np.sin(2 * np.pi * 60 * t) * 0.015
    return base * 0.2


SFX.update(rustle=rustle, flick=flick, clunk=clunk)


def knock(d=0.9):   # three knocks on a wooden door
    y = np.zeros(int(SR * d))
    for k, at in enumerate((0.0, 0.2, 0.4)):
        t = _t(0.18); x = (np.sin(2 * np.pi * 120 * t) + 0.6 * np.sin(2 * np.pi * 210 * t) + 0.3 * _noise(len(t), 70 + k)) * np.exp(-t * 38)
        s = int(SR * at); y[s:s + len(x)] += x * 0.8
    return y


SFX.update(knock=knock)


def bell(d=1.6):   # boxing ring bell, two strikes
    y = np.zeros(int(SR * d))
    for at in (0.0, 0.22):
        t = _t(1.3); x = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t * k) for f, a, k in ((880, 0.5, 4), (1410, 0.3, 5), (2350, 0.2, 8)))
        s = int(SR * at); y[s:s + len(x)] += x[: len(y) - s] * 0.4
    return y


def cheer(d=2.2):   # gym crowd roar
    n = int(SR * d); t = np.arange(n) / SR
    return (_lp(_noise(n, 81), 0.25) - _lp(_noise(n, 81), 0.04)) * np.minimum(1, t * 5) * np.exp(-t * 1.1) * 0.8


SFX.update(bell=bell, cheer=cheer)
