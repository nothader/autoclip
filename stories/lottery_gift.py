"""Original story (fiction, written for Do The Do): 'The Birthday Ticket'. Stick-style verdict Short, first person. Workplace / money debate."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from sf.build import build  # noqa: E402

CAST = {
    "me": dict(hair="bob", hairColor="#3a2418", earrings=True, seed=91),
    "dave": dict(hair="short", hairColor="#6a4a30", glasses=True, seed=92),
    "boss": dict(hair="grey", hairColor="#cfcfcf", seed=93),
    "co1": dict(hair="curly", hairColor="#1d1512", earrings=True, seed=94),
    "co2": dict(hair="spiky", hairColor="#2a1c14", seed=95),
}


def C(id, x=540, y=2000, s=1.15, **kw):
    return dict(id=id, x=x, y=y, s=s, **kw)


def face_cam(c, zoom=1.8, drift=0.08, dy=0):
    hy = c["y"] - 610 * c["s"] + dy
    return {"from": [c["x"], hy + 40, zoom], "to": [c["x"], hy + 30, zoom * (1 + drift)]}


def shot(bg, tod="day", chars=(), props=(), cam=None, **kw):
    return dict(bg=bg, tod=tod, chars=list(chars), props=list(props), cam=cam or {"from": [540, 980, 1.0], "to": [540, 960, 1.07]}, **kw)


me, dave, boss = C("me"), C("dave"), C("boss")
WIDE = {"from": [540, 1300, 1.0], "to": [540, 1290, 1.08]}
L = [
    ("My coworker gave me a lottery ticket for my birthday,", shot("plain", props=[dict(kind="ticket", x=540, y=980, s=1.05)], bgOpts={"wall": "#f3e2c0"},
                                                                   cam={"from": [540, 980, 1.2], "to": [540, 980, 1.02]}), dict(mood="tense", hi=["lottery"])),
    ("and it won fifty thousand dollars.", shot("plain", props=[dict(kind="ticket", x=540, y=980, s=1.05, scratched=True)], bgOpts={"wall": "#f3e2c0"},
                                               cam={"from": [540, 1150, 1.5], "to": [540, 1180, 1.7]}, fx=["shake"]),
     dict(mood="reveal", hi=["fifty", "thousand"], sfx=[{"type": "hit", "at": 0.0, "gain": 0.9}])),
    ("Dave gives everyone a scratch-off, it's his thing.", shot("office", chars=[C("dave", expr="happy", pose="wave")], cam={"from": [540, 1350, 1.05], "to": [540, 1330, 1.15]}), dict(mood="calm")),
    ("Usually they win two bucks.", shot("office", chars=[C("dave", expr="happy", look=0.3)], cam=face_cam(dave, 1.8)), dict(mood="calm", hi=["two", "bucks."])),
    ("I scratched mine at my desk,", shot("office", chars=[C("me", 380, 2000, 1.05, expr="neutral", look=1)], cam=WIDE), dict(mood="calm")),
    ("and the whole office heard me scream.", shot("office", chars=[C("me", expr="shock")], cam=face_cam(me, 2.6, 0.12), fx=["shake"]), dict(mood="build", hi=["scream."])),
    ("Dave walked over, smiling.", shot("office", chars=[C("me", 300, 2050, 1.0, expr="happy", look=1), C("dave", 790, 2000, 1.0, expr="happy", look=-1, flip=True, pose="hips")],
                                       cam=WIDE), dict(mood="calm")),
    ("So, we're splitting it, right?", shot("office", chars=[C("dave", expr="smug", talking=True, pose="point")], cam=face_cam(dave, 1.9)), dict(who="g", mood="smug", hi=["splitting"])),
    ("I bought it, I picked the store.", shot("office", chars=[C("dave", expr="smug", talking=True, pose="shrug")], cam=face_cam(dave, 2.2)), dict(who="g", mood="smug")),
    ("Without me, you get nothing.", shot("office", chars=[C("dave", expr="angry", talking=True, pose="point")], cam=face_cam(dave, 2.5, 0.1)), dict(who="g", mood="smug", hi=["nothing."])),
    ("But a gift is a gift.", shot("office", chars=[C("me", expr="angry", pose="crossed")], cam=face_cam(me, 1.7)), dict(mood="calm", hi=["gift"])),
    ("You don't ask for half your birthday sweater back.", shot("office", chars=[C("me", expr="smug", talking=True, pose="shrug")], cam=face_cam(me, 1.9)), dict(mood="smug", hi=["sweater"])),
    ("So I gave him five hundred dollars,", shot("plain", props=[dict(kind="card", x=540, y=900, s=1.0, cash=True, lines=["Dave,", "THANK YOU", "for the", "lucky ticket!"])],
                                               bgOpts={"wall": "#f3e2c0"}, cam={"from": [540, 1000, 1.15], "to": [540, 1000, 1.3]}), dict(mood="calm", hi=["five", "hundred"])),
    ("and a really nice thank-you card.", shot("office", chars=[C("me", 320, 2050, 1.0, expr="happy", look=1, pose="hold"), C("dave", 780, 2000, 1.0, expr="disgust", look=-1, flip=True)],
                                              cam=WIDE), dict(mood="calm")),
    ("He ripped it in half, in front of everyone.", shot("office", chars=[C("dave", expr="angry", pose="fist")], cam=face_cam(dave, 2.4, 0.12), fx=["shake"]),
     dict(mood="reveal", hi=["ripped"], sfx=[{"type": "hit", "at": 0.0, "gain": 0.8}])),
    ("Now half the office won't talk to me,", shot("office", chars=[C("co1", 280, 1950, 0.9, expr="disgust", look=1), C("co2", 560, 1950, 0.9, expr="angry", pose="crossed"), C("dave", 830, 1950, 0.9, expr="angry", look=-1, flip=True)],
                                                cam={"from": [540, 1300, 1.0], "to": [540, 1290, 1.06]}), dict(mood="build")),
    ("and my boss says I should've just shared it.", shot("office", chars=[C("boss", expr="disgust", talking=True, pose="hips")], cam=face_cam(boss, 1.8)), dict(mood="calm", hi=["shared"])),
    ("But it was MY birthday present.", shot("office", chars=[C("me", expr="sad", look=0)], cam=face_cam(me, 1.7)), dict(mood="calm", hi=["MY"])),
    ("Did I owe him half?", shot("office", chars=[C("me", expr="neutral", look=0)], cam=face_cam(me, 2.2, 0.06)), dict(mood="question", hi=["half?"])),
]

STORY = {
    "slug": "lottery_gift", "engine": "ink", "style": "stick", "title": "My coworker's birthday gift won $50,000… now he wants HALF #shorts",
    "voices": {"n": {"af_heart": 0.5, "af_nicole": 0.5}, "g": {"am_michael": 0.6, "am_onyx": 0.4}}, "speed": {"n": 1.24, "g": 1.2},
    "pitch": {"n": -0.6, "g": 0.0}, "directed": True,
    "brand": {"name": "Do The Do", "handle": "dothado"}, "cast": CAST, "music_style": "cine", "music_seed": 31,
    "captionColor": "#ffe7a3", "accent": "#e86a5a", "lines": [],
    "verdict": {"question": "WHO'S WRONG?", "options": ["🎟️ DAVE", "🙋 ME", "🤝 BOTH"], "cta": "COMMENT YOUR VERDICT 👇", "dur": 2.8,
                "line": {"who": "n", "text": "Be honest. Who's wrong?", "mood": "question"}},
}
for text, sh, extra in L:
    extra = dict(extra); extra.setdefault("gap", 0.26 if text.endswith((".", "?")) else 0.14)
    STORY["lines"].append(dict(text=text, shot=sh, **extra))

if __name__ == "__main__":
    build(STORY)
