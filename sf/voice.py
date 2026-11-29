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


# ---------------------------------------------------------------- flow narration
# One continuous take per stretch of the same speaker: Kokoro reads the whole passage at once, so
# intonation carries across lines like a real storyteller. Line boundaries are found from the natural
# pauses in that take (no splicing, no per-word re-synthesis, no speed jumps between lines).

def _weights(text):
    w = 0
    for t in text.split():
        w += len(re.sub(r"[^\w']", "", t)) + 2 + (3 if re.search(r"[,;:]$", t) else 0) + (5 if re.search(r"[.!?…]$", t) else 0)
    return max(w, 1)


def _silences(x, thr_rel=0.03, min_len=0.05):
    fr = int(0.01 * SR); n = len(x) // fr
    if n == 0:
        return []
    rms = np.sqrt((x[: n * fr].reshape(n, fr) ** 2).mean(1)); thr = rms.max() * thr_rel
    quiet = rms < thr; out = []; i = 0
    while i < n:
        if quiet[i]:
            j = i
            while j < n and quiet[j]:
                j += 1
            if (j - i) * 0.01 >= min_len:
                out.append((i * 0.01, j * 0.01))
            i = j
        else:
            i += 1
    return out


def _speech_span(x, a, b, thr_rel=0.03):
    seg = np.abs(x[int(a * SR): int(b * SR)])
    if not len(seg):
        return a, b
    idx = np.where(seg > np.abs(x).max() * thr_rel)[0]
    return (a + idx[0] / SR, a + idx[-1] / SR) if len(idx) else (a, b)


def _ensure_end(t):
    t = t.strip().replace("*", "")
    return t if re.search(r"[.!?…,;:\"')]$", t) else t + ","


def take(texts, voice, speed, pitch=0.0):
    """Read several lines as one take. Returns (audio, [(start, end)] per line in seconds)."""
    text = " ".join(_ensure_end(t) for t in texts)
    x = _raw(text, voice_style(voice), speed)
    x = tighten(_pitch(x, pitch))
    D = len(x) / SR
    if len(texts) == 1:
        return x, [_speech_span(x, 0, D)]
    cuts = _align(x, texts)
    edges = [0.0] + cuts + [D]
    return x, [_speech_span(x, a, b) for a, b in zip(edges, edges[1:])]


def insert_pause(x, spans, before_line, secs):
    """Open a deliberate dramatic pause before a line (cut sits inside an existing natural pause)."""
    if before_line <= 0 or before_line >= len(spans) or secs <= 0:
        return x, spans
    cut = (spans[before_line - 1][1] + spans[before_line][0]) / 2; i = int(cut * SR)
    x = np.concatenate([x[:i], np.zeros(int(secs * SR), np.float32), x[i:]])
    spans = [s if j < before_line else (s[0] + secs, s[1] + secs) for j, s in enumerate(spans)]
    return x, spans


def tighten(x, max_gap=0.30, keep_tail=0.06):
    """Shorten the model's long dead-air pauses so lines flow like a told story, not a read list."""
    parts, last = [], 0
    for a, b in _silences(x, 0.02, max_gap + 0.02):
        a2 = int((a + keep_tail) * SR); b2 = int((b - (max_gap - keep_tail)) * SR)
        if b2 > a2:
            parts.append(x[last:a2]); last = b2
    parts.append(x[last:])
    y = np.concatenate(parts)
    for cut in np.cumsum([len(p) for p in parts[:-1]]):   # 5 ms crossfade at each join, no clicks
        n = int(0.005 * SR)
        if n < cut < len(y) - n:
            y[cut - n:cut + n] *= np.concatenate([np.linspace(1, 0, n), np.linspace(0, 1, n)]) ** 0.5 + 0.0
    return y.astype(np.float32)


def _align(x, texts):
    """Global best placement of line boundaries on the take's pauses (dynamic programming)."""
    D = len(x) / SR; N = len(texts)
    sil = _silences(x, 0.03, 0.04)
    cand = [((a + b) / 2, b - a) for a, b in sil if 0.1 < (a + b) / 2 < D - 0.1]
    def wt(t):   # speech length estimate: letters + internal pauses (the line-final pause is the boundary itself)
        toks = t.split(); w = 0
        for i, tok in enumerate(toks):
            w += len(re.sub(r"[^\w']", "", tok)) + 1
            if i < len(toks) - 1:
                w += 7 if re.search(r"[.!?…]\W*$", tok) else 3 if re.search(r"[,;:]$", tok) else 0
        return max(w, 1)
    ws = np.array([wt(t) for t in texts], float)
    rate = D / ws.sum(); exp = ws * rate
    ends_sentence = [bool(re.search(r"[.!?…]\W*$", t.strip())) for t in texts]
    C = len(cand); INF = 1e18
    if C < N - 1:
        return list(np.cumsum(exp)[:-1])
    pos = [0.0] + [c for c, _ in cand]
    # dp[k][j]: best cost with line k ending at candidate j (pos index j>=1)
    dp = np.full((N, C + 1), INF); bk = np.zeros((N, C + 1), int)
    def lc(k, d):
        return ((d - exp[k]) / max(exp[k], 0.25)) ** 2
    for j in range(1, C + 1):
        dp[0][j] = lc(0, pos[j]) - (2.5 if ends_sentence[0] else 1.0) * cand[j - 1][1] * 4
    for k in range(1, N - 1):
        bonus = (2.5 if ends_sentence[k] else 1.0) * 4
        for j in range(1, C + 1):
            best, arg = INF, 0
            for i in range(1, j):
                v = dp[k - 1][i] + lc(k, pos[j] - pos[i])
                if v < best:
                    best, arg = v, i
            dp[k][j] = best - bonus * cand[j - 1][1]; bk[k][j] = arg
    best, arg = INF, 0
    for i in range(1, C + 1):
        v = dp[N - 2][i] + lc(N - 1, D - pos[i])
        if v < best:
            best, arg = v, i
    cuts = []; j = arg
    for k in range(N - 2, -1, -1):
        cuts.append(pos[j]); j = bk[k][j]
    return cuts[::-1]
