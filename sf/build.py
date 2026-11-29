"""Build a StoryForge timeline (JSON) + mixed audio (WAV) from a story dict.

Story dict keys:
  slug, title (YouTube), accent, host ("HOST" label), voices {"n": narrator, "h": host}, speed {"n":1.0,"h":1.05}
  brand {name, handle, mono, color}, bg {seed, sky[top,mid,bottom], palette[...], floor, speed}
  card {title, sub, stats, lines: N}      # hook card shown while the first N lines are read (default 1)
  lines [ {who:"n"|"h", text, flag:"word"|["w1","w2"], hi:["word"], gap:0.18, sfx:[{"type","at"}]} ]
  thread {title, start_line, end_line, msgs:[{from:"me"|"them", name, text}], first:0.3, every:1.1}
  verdict {question, options[], cta, dur, line:{who,text}}   # optional host line read over the verdict card
"""
import json
import re
from pathlib import Path

import numpy as np

from .audio import SR, SFX, ambience, cine, music, tts, write_wav
from .voice import breath, chain, insert_pause, perform, take

ROOT = Path(__file__).resolve().parent.parent


def _word_times(words, t0, dur):
    wts = []
    for w in words:
        base = len(re.sub(r"[^\w']", "", w)) + 2
        if re.search(r"[,;:]$", w):
            base += 3
        if re.search(r"[.!?…]$", w):
            base += 5
        wts.append(base)
    tot = sum(wts); out = []; t = t0
    for w, k in zip(words, wts):
        d = dur * k / tot
        out.append((t, t + d * 0.92)); t += d
    return out


def _chunks(words, max_words=3):
    groups, cur = [], []
    for i, w in enumerate(words):
        cur.append(i)
        if len(cur) >= max_words or re.search(r"[,.!?…:;]$", w["w"]) or len(" ".join(words[j]["w"] for j in cur)) > 16:
            groups.append(cur); cur = []
    if cur:
        groups.append(cur)
    return groups


def build(st, out_dir=None):
    out_dir = Path(out_dir or ROOT / "stories"); out_dir.mkdir(parents=True, exist_ok=True)
    voices = st.get("voices", {"n": "af_heart", "h": "am_puck"})
    speed = st.get("speed", {"n": 1.05, "h": 1.08})
    t = 0.25
    words_all, chunks, flags, lines_t, vox_parts, sfx, shot_marks, reveals = [], [], [], [], [], [], [], []
    lines = list(st["lines"])
    v = st.get("verdict")
    all_lines = lines + ([v["line"]] if v and v.get("line") else [])
    flow = st.get("flow", True)
    timed = {}
    if flow:   # continuous takes: one synthesis per stretch of the same speaker
        runs, cur = [], []
        for li, ln in enumerate(all_lines):
            who = ln.get("who", "n")
            new_run = not cur or all_lines[cur[-1]].get("who", "n") != who or li == len(lines) or ln.get("new_take")
            if new_run and cur:
                runs.append(cur); cur = []
            cur.append(li)
        if cur:
            runs.append(cur)
        tt = t
        for ri, run in enumerate(runs):
            who = all_lines[run[0]].get("who", "n")
            if run[0] == len(lines):
                tt += 0.35
            x, spans = take([all_lines[i]["text"] for i in run], voices[who], speed[who] * st.get("pace", 1.0), st.get("pitch", {}).get(who, 0.0))
            for k, i in enumerate(run):
                ln = all_lines[i]; extra = ln.get("pause", 0.28 if ln.get("mood") == "reveal" else 0.0)
                if k and extra:
                    x, spans = insert_pause(x, spans, k, extra)
            vox_parts.append((tt, x, who))
            for k, i in enumerate(run):
                timed[i] = (tt + spans[k][0], spans[k][1] - spans[k][0])
                if __import__("os").environ.get("SF_DEBUG"): print(f"  {who} {spans[k][1]-spans[k][0]:5.2f}s r={(spans[k][1]-spans[k][0])/max(1,len(all_lines[i]["text"])):.3f}  {all_lines[i]["text"][:60]}")
            last = all_lines[run[-1]]
            nxt_who = all_lines[runs[ri + 1][0]].get("who", "n") if ri + 1 < len(runs) else who
            tt += len(x) / SR + last.get("gap", 0.18 if nxt_who != "n" else 0.24)
        t_end_flow = tt
    for li, ln in enumerate(all_lines):
        is_vline = li >= len(lines)
        who = ln.get("who", "n")
        pace = st.get("pace", 1.0)
        if flow:
            t, dur = timed[li]
            if is_vline:
                v_t0 = t
        elif st.get("directed", False):
            audio = perform(ln["text"], voices[who], speed[who] * pace, ln.get("mood", "calm"), ln.get("stress", []), st.get("pitch", {}).get(who, 0.0))
        else:
            audio = tts(ln["text"].replace("*", ""), voices[who], speed[who])
        if not flow:
            dur = len(audio) / SR
            if is_vline:
                t += 0.35
                v_t0 = t
            vox_parts.append((t, audio, who))
            if st.get("directed") and who == "n" and li and ln.get("breath", li % 3 == 0):
                vox_parts.append((max(0, t - 0.3), breath(0.26, li), "n"))
        if ln.get("mood") == "reveal":
            reveals.append(t)
        ws = ln["text"].split()
        times = _word_times(ws, t, dur)
        hi = {h.lower() for h in ln.get("hi", [])}
        wl = [{"w": w.replace("*", ""), "t0": round(a, 3), "t1": round(b, 3), "hi": w.lower().strip(".,!?…*\"'") in hi or w.startswith("*")}
              for w, (a, b) in zip(ws, times)]
        for f in ([ln["flag"]] if isinstance(ln.get("flag"), str) else ln.get("flag", [])):
            for w in wl:
                if w["w"].lower().strip(".,!?…\"'") == f.lower().strip(".,!?…\"'"):
                    flags.append(w["t0"]); sfx.append(("alarm", w["t0"], 0.8)); break
        for g in _chunks(wl):
            chunks.append({"who": who, "label": ln.get("label"), "t0": wl[g[0]]["t0"], "t1": wl[g[-1]]["t1"], "words": [wl[i] for i in g]})
        for s in ln.get("sfx", []):
            sfx.append((s["type"], t + s.get("at", 0), s.get("gain", 1.0)))
        lines_t.append((t, t + dur))
        if ln.get("shot") is not None:
            shot_marks.append((t - 0.06, ln["shot"], (t, dur)))
        words_all += wl
        t += dur + ln.get("gap", 0.22 if who == "n" else 0.3) / st.get("pace", 1.0)
    if flow:
        t = t_end_flow
    # make chunk boundaries continuous (no flicker)
    for a, b in zip(chunks, chunks[1:]):
        if b["t0"] - a["t1"] < 0.45:
            a["t1"] = b["t0"] - 0.01
    duration = t + (v.get("dur", 3.0) if v else 0.5)
    shots = []
    for i, (st0, sh, (lt0, ldur)) in enumerate(shot_marks):
        st1 = shot_marks[i + 1][0] if i + 1 < len(shot_marks) else duration
        sh = dict(sh); sh["t0"], sh["t1"], sh["dur"] = round(max(0, st0 if i else 0), 3), round(st1, 3), round(st1 - (st0 if i else 0), 3)
        chars = []
        for c in sh.get("chars", []):
            c = dict(c)
            if c.pop("talking", False):
                c["talk"] = [[lt0, ldur]]
            chars.append(c)
        sh["chars"] = chars
        shots.append(sh)
        if i and st.get("cut_sfx", True):
            sfx.append(("tick", st0, 0.5))
    tl = {"engine": st.get("engine", "index"), "style": st.get("style", "stick"), "slug": st["slug"], "shots": shots, "landscape": st.get("landscape", False), "cast": st.get("cast", {}), "captionColor": st.get("captionColor"),
          "hookTitle": st.get("hookTitle"), "width": 1920 if st.get("landscape") else 1080, "height": 1080 if st.get("landscape") else 1920, "duration": round(duration, 3), "accent": st.get("accent", "#ffd43b"),
          "hostColor": st.get("hostColor", "#ff6b9d"), "host": st.get("host", "HOST"), "brand": st["brand"], "bg": st.get("bg", {}),
          "chunks": chunks, "flags": flags}
    if st.get("card"):
        c = dict(st["card"]); n = c.pop("lines", 1)
        c["t0"], c["t1"] = 0.0, lines_t[n - 1][1] + 0.25
        tl["card"] = c
        sfx.append(("whoosh", c["t1"] - 0.1, 0.6)); sfx.append(("pop", 0.02, 0.8))
    flag_resets, vcards, cases = [], [], []
    for li, ln in enumerate(lines):
        lt0, lt1 = lines_t[li]
        if ln.get("flag_reset"):
            flag_resets.append(round(lt0 - 0.1, 3))
        if ln.get("vcard"):
            vc = dict(ln["vcard"]); vcards.append(dict(vc, t0=round(lt0 - 0.05, 3), t1=round(lt1 + vc.pop("hold", 1.4), 3)))
            sfx.append(("boom", lt0 - 0.05, 0.7))
        if ln.get("case"):
            cs = dict(ln["case"]); cases.append(dict(cs, t0=round(lt0, 3), t1=round(lt0 + cs.get("dur", 3.4), 3)))
            sfx.append(("whoosh", lt0, 0.5))
    tl["flagResets"], tl["vcards"], tl["cases"] = flag_resets, vcards, cases
    threads = st.get("threads") or ([st["thread"]] if st.get("thread") else [])
    tl["threads"] = []
    for th in threads:
        t0 = lines_t[th["start_line"]][0]; t1 = lines_t[th["end_line"]][1] + 0.4
        msgs = []
        for i, m in enumerate(th["msgs"]):
            mt = lines_t[m["at_line"]][0] + m.get("dt", 0.2) if "at_line" in m else t0 + th.get("first", 0.3) + i * th.get("every", 1.1)
            msgs.append(dict(m, t=round(mt, 3))); sfx.append(("imsg", mt, 0.7))
            if m.get("flag"):
                flags.append(round(mt + 0.5, 3)); sfx.append(("alarm", mt + 0.5, 0.7))
        t1 = max(t1, msgs[-1]["t"] + th.get("hold", 1.8))
        tl["threads"].append({"title": th["title"], "t0": t0, "t1": round(t1, 3), "msgs": msgs})
    if len(tl["threads"]) == 1 and not st.get("landscape"):
        tl["thread"] = tl["threads"][0]
    tl["flags"] = sorted(flags)
    if v:
        tl["verdict"] = {"question": v["question"], "options": v["options"], "cta": v.get("cta"), "t0": round(v_t0 - 0.1, 3)}
        tl["freezeAt"] = round(v_t0 - 0.1, 3)
        sfx.append(("riser", v_t0 - 1.6, 0.7)); sfx.append(("boom", v_t0 - 0.1, 0.9))
    # audio mix
    n = int(SR * (duration + 0.3)); vn = np.zeros(n); vc = np.zeros(n); fx = np.zeros(n)
    for at, a, who in vox_parts:
        s = int(SR * at); bus = vn if who == "n" else vc; bus[s:s + len(a)] += a[: n - s]
    if st.get("directed"):
        vn = chain(vn, "narrator"); vc = chain(vc, "character") if np.abs(vc).max() > 0 else vc
    vox = vn + vc
    # foley + ambience from shots
    for sh in shots:
        kinds = {p.get("kind") for p in sh.get("props", [])}
        if "envelope" in kinds: sfx.append(("rustle", sh["t0"] + 0.1, 0.8))
        if "bill" in kinds: sfx.append(("flick", sh["t0"] + 0.05, 0.9))
        if sh.get("bg") == "vault": sfx.append(("clunk", sh["t0"] + 0.05, 0.7))
        if st.get("ambience", True):
            a = ambience(sh.get("bg", ""), sh["t1"] - sh["t0"] + 0.05, int(sh["t0"] * 10)); s0 = int(SR * sh["t0"])
            fx[s0:s0 + len(a)] += a[: max(0, n - s0)] * 0.9
    for name, at, g in sfx:
        x = SFX[name](); s = int(SR * max(0, at)); fx[s:s + len(x)] += x[: max(0, n - s)] * g
    mus = np.zeros(n)
    m = cine(duration + 0.3, st.get("music_seed", 5)) if st.get("music_style") == "cine" else music(duration + 0.3, st.get("music_seed", 3), st.get("bpm", 96))
    mus[: len(m)] = m[:n]
    env = np.convolve(np.abs(vox), np.ones(int(SR * 0.2)) / int(SR * 0.2), mode="same")
    duck = 1 - 0.55 * np.clip(env * 10, 0, 1)
    for rt in reveals:   # music drops out right before a reveal, then comes back
        a, b = int(SR * (rt - 0.6)), int(SR * (rt + 0.4))
        if a > 0:
            dip = np.ones(n); L = b - a; dip[a:b] = np.concatenate([np.linspace(1, 0.15, L // 2), np.linspace(0.15, 1, L - L // 2)]); duck *= dip
    if v:
        fz = int(SR * tl["freezeAt"]); mus[fz:] *= np.linspace(1, 0.35, n - fz)
    y = np.tanh((vox * 1.05 + fx * 0.75 + mus * 0.5 * duck) * 1.1) * 0.9
    wav = out_dir / f"{st['slug']}.wav"; write_wav(y, wav)
    tl["audio"] = wav.name
    js = out_dir / f"{st['slug']}.json"; js.write_text(json.dumps(tl, indent=1, ensure_ascii=False))
    print(js, f"{duration:.1f}s", len(chunks), "caption chunks")
    return js
