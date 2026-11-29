"""Directed narration: blended voices, per-phrase moods, word stress, breaths and a broadcast-style vocal chain."""
import hashlib
import re

import numpy as np

from .audio import SR, CACHE, _kokoro, _lp, _noise

MOODS = {   # speed multiplier, pitch shift (semitones), gain dB, lead pause
    "calm": (1.0, 0.0, 0.0, 0.0),
    "build": (1.08, 0.3, 0.5, 0.0),
    "tense": (0.97, -0.3, -1.0, 0.05),
    "reveal": (0.92, -0.8, 1.0, 0.18),
    "whisper": (0.95, 0.0, -5.0, 0.05),
    "smug": (1.02, 0.6, 0.0, 0.0),
    "excited": (1.12, 1.0, 1.5, 0.0),
    "sad": (0.95, -0.5, -1.5, 0.08),
    "question": (1.0, 0.5, 0.0, 0.0),
}


def voice_style(spec):
    """'am_onyx' or {'am_onyx': 0.6, 'bm_george': 0.4} -> style array or name."""
    if isinstance(spec, str):
        return spec
    k = _kokoro(); tot = sum(spec.values())
    return sum(k.get_voice_style(n) * (w / tot) for n, w in spec.items())


def _raw(text, voice, speed):
    key = hashlib.sha1(f"v2|{text}|{voice if isinstance(voice, str) else voice.tobytes()[:64].hex() + str(voice.sum())}|{speed:.3f}".encode()).hexdigest()[:16]
    f = CACHE / "sf_v2" / f"{key}.npy"
    if f.exists():
        return np.load(f)
    s, sr = _kokoro().create(text, voice=voice, speed=speed, lang="en-us")
    x = np.interp(np.arange(int(len(s) * SR / sr)) * sr / SR, np.arange(len(s)), s).astype(np.float32)
    a = np.abs(x); idx = np.where(a > a.max() * 0.02)[0]
    if len(idx):
        x = x[max(0, idx[0] - int(0.015 * SR)): idx[-1] + int(0.05 * SR)]
    f.parent.mkdir(parents=True, exist_ok=True); np.save(f, x)
    return x


def breath(d=0.32, seed=1):
    n = int(SR * d); x = _lp(_noise(n, seed), 0.35) - _lp(_lp(_noise(n, seed), 0.35), 0.05)
    env = np.sin(np.linspace(0, np.pi, n)) ** 1.5
    return (x * env * 0.10).astype(np.float32)


def _pitch(x, st):
    if abs(st) < 0.05:
        return x
    import librosa
    return librosa.effects.pitch_shift(x.astype(np.float32), sr=SR, n_steps=st).astype(np.float32)


def perform(text, voice, speed=1.0, mood="calm", stress=(), pitch=0.0):
    """Render one phrase with direction. stress = words to land on (slower, louder, tiny pause before)."""
    sp, st, gain, _ = MOODS.get(mood, MOODS["calm"])
    v = voice_style(voice)
    clean = text.replace("*", "")
    words = clean.split(); stress_l = {w.lower().strip(".,!?…") for w in stress}
    parts, cur = [], []
    for w in words:
        if w.lower().strip(".,!?…\"'") in stress_l:
            if cur:
                parts.append((" ".join(cur), False)); cur = []
            parts.append((w, True))
        else:
            cur.append(w)
    if cur:
        parts.append((" ".join(cur), False))
    segs = []
    for txt, strong in parts:
        a = _raw(txt, v, speed * sp * (0.92 if strong else 1.0))
        if strong:
            a = a * 10 ** (2.5 / 20)
            segs.append(np.zeros(int(0.06 * SR), np.float32))
        segs.append(a)
        if strong:
            segs.append(np.zeros(int(0.03 * SR), np.float32))
    x = np.concatenate(segs) if segs else np.zeros(1, np.float32)
    x = _pitch(x, st + pitch)
    return (x * 10 ** (gain / 20)).astype(np.float32)


def chain(x, kind="narrator"):
    """Broadcast vocal chain: HPF, warmth, mud cut, presence, compression, saturation, small room, limiter."""
    from pedalboard import Compressor, HighpassFilter, Limiter, LowShelfFilter, PeakFilter, Pedalboard, Reverb, Gain, HighShelfFilter
    if kind == "narrator":
        fx = [HighpassFilter(70), LowShelfFilter(160, 3.5), PeakFilter(380, -2.5, 1.0), PeakFilter(3200, 2.5, 0.9), HighShelfFilter(9000, 1.5),
              Compressor(-20, 3.2, 4, 80), Gain(3), Reverb(0.12, 0.6, 0.05, 0.95, 0.6), Limiter(-1.0)]
    else:   # character: thinner, a bit more room so it sits "in the scene"
        fx = [HighpassFilter(140), PeakFilter(2500, 2.0, 1.0), Compressor(-18, 2.5, 5, 90), Reverb(0.25, 0.5, 0.12, 0.9, 0.8), Limiter(-1.5)]
    y = Pedalboard(fx)(x.astype(np.float32)[None, :], SR)[0]
    return np.tanh(y * 1.15) / 1.05
