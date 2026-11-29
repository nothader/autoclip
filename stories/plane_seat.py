"""Original story (fiction, written for Do The Do): 'Seat 12A'. Stick-style twist Short, third person. Travel / seat-swap debate."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from sf.build import build  # noqa: E402

CAST = {
    "priya": dict(hair="long", hairColor="#1d1512", earrings=True, seed=101),
    "dad": dict(hair="short", hairColor="#4a3a30", beard=True, hat="cap", seed=102),
    "kid": dict(hair="spiky", hairColor="#4a3a30", seed=103),
    "fa": dict(hair="bun", hairColor="#7a4a30", outfit="suit", seed=104),
    "p1": dict(hair="grey", hairColor="#cfcfcf", glasses=True, age="old", seed=105),
    "p2": dict(hair="wavy", hairColor="#e3b45a", seed=106),
}


def C(id, x=540, y=2000, s=1.15, **kw):
    return dict(id=id, x=x, y=y, s=s, **kw)


def face_cam(c, zoom=1.8, drift=0.08, dy=0):
    hy = c["y"] - 610 * c["s"] + dy
    return {"from": [c["x"], hy + 40, zoom], "to": [c["x"], hy + 30, zoom * (1 + drift)]}


def shot(bg, tod="day", chars=(), props=(), cam=None, **kw):
    return dict(bg=bg, tod=tod, chars=list(chars), props=list(props), cam=cam or {"from": [540, 980, 1.0], "to": [540, 960, 1.07]}, **kw)


priya, dad, fa = C("priya"), C("dad"), C("fa")
WIDE = {"from": [540, 1300, 1.0], "to": [540, 1290, 1.08]}
L = [
    ("She paid three hundred dollars extra for her seat,", shot("plane", props=[dict(kind="seat", x=540, y=1500, s=1.2, tag="12A")], cam={"from": [540, 1150, 1.3], "to": [540, 1150, 1.1]}),
     dict(mood="tense", hi=["three", "hundred"])),
    ("and a stranger expected her to just give it up.", shot("plane", chars=[C("priya", expr="shock", look=0.3)], cam=face_cam(priya, 2.2, 0.1), fx=["shake"]),
     dict(mood="build", hi=["give", "it", "up."], sfx=[{"type": "hit", "at": 0.0, "gain": 0.7}])),
    ("Priya booked the window months ago,", shot("plane", chars=[C("priya", expr="happy", look=-0.5)], cam={"from": [540, 1350, 1.05], "to": [540, 1330, 1.15]}), dict(mood="calm")),
    ("because she gets sick in the back.", shot("plane", chars=[C("priya", expr="sad", look=0)], cam=face_cam(priya, 1.8)), dict(mood="calm", hi=["sick"])),
    ("Before takeoff, a dad leaned over.", shot("plane", chars=[C("priya", 330, 2050, 1.0, expr="neutral", look=1), C("dad", 790, 2000, 1.05, expr="happy", look=-1, flip=True, pose="wave")],
                                             cam=WIDE), dict(mood="tense")),
    ("Would you swap with me, so I can sit with my son?", shot("plane", chars=[C("dad", expr="sad", talking=True, look=-0.3)], cam=face_cam(dad, 1.8)), dict(who="g", mood="calm", hi=["son?"])),
    ("His seat was a middle, in row forty-one.", shot("plane", props=[dict(kind="seat", x=540, y=1500, s=1.2, col="#8a8f99", tag="41E")], cam={"from": [540, 1150, 1.1], "to": [540, 1180, 1.35]}),
     dict(mood="smug", hi=["forty-one."])),
    ("She said sorry, no.", shot("plane", chars=[C("priya", expr="neutral", talking=True, pose="shrug")], cam=face_cam(priya, 1.8)), dict(mood="calm", hi=["no."])),
    ("The whole row turned and glared,", shot("plane", chars=[C("p1", 280, 1950, 0.9, expr="disgust", look=1), C("p2", 560, 1950, 0.9, expr="angry"), C("dad", 830, 1950, 0.9, expr="sad", look=-1, flip=True)],
                                          cam={"from": [540, 1300, 1.0], "to": [540, 1290, 1.06]}), dict(mood="build", hi=["glared,"])),
    ("then a flight attendant asked her again.", shot("plane", chars=[C("fa", expr="neutral", talking=True, pose="hips")], cam=face_cam(fa, 1.7)), dict(mood="tense")),
    ("Priya still said no.", shot("plane", chars=[C("priya", expr="angry", pose="crossed")], cam=face_cam(priya, 2.0)), dict(mood="calm", hi=["still"])),
    ("The little boy cried for the first hour,", shot("plane", chars=[C("kid", 540, 2000, 0.75, expr="cry")], cam=face_cam(C("kid", 540, 2000, 0.75), 2.0)), dict(mood="sad", hi=["cried"])),
    ("and she felt like a monster.", shot("plane", "night", chars=[C("priya", expr="sad", look=-0.5)], cam=face_cam(priya, 1.8)), dict(mood="sad", hi=["monster."])),
    ("Until baggage claim,", shot("street", chars=[C("priya", 330, 2050, 0.95, expr="neutral", look=1)], cam=WIDE), dict(mood="reveal")),
    ("when she heard the dad on the phone.", shot("street", chars=[C("dad", expr="happy", pose="phone", look=0.3)], cam={"from": [540, 1350, 1.1], "to": [540, 1330, 1.2]}), dict(mood="tense")),
    ("Didn't work this time.", shot("street", chars=[C("dad", expr="smug", pose="phone", talking=True)], cam=face_cam(dad, 1.8, dy=-40)), dict(who="g", mood="smug")),
    ("Usually somebody caves, and I never pay for seats.", shot("street", chars=[C("dad", expr="smug", pose="phone", talking=True, look=0.3)], cam=face_cam(dad, 2.1, 0.12, dy=-60), fx=["shake"]),
     dict(who="g", mood="smug", hi=["never", "pay"], sfx=[{"type": "hit", "at": 0.0, "gain": 0.9}])),
    ("Priya just smiled.", shot("street", chars=[C("priya", expr="smug", look=0)], cam=face_cam(priya, 1.8)), dict(mood="smug", hi=["smiled."])),
    ("So tell me, would YOU have given up your seat?", shot("plane", chars=[C("priya", expr="neutral", look=0)], cam=face_cam(priya, 2.2, 0.06)), dict(mood="question", hi=["YOU"])),
]

STORY = {
    "slug": "plane_seat", "engine": "ink", "style": "stick", "title": "She refused to give a dad her plane seat… then she heard his call #shorts",
    "voices": {"n": {"af_heart": 0.5, "af_nicole": 0.5}, "g": {"am_michael": 0.6, "am_onyx": 0.4}}, "speed": {"n": 1.24, "g": 1.2},
    "pitch": {"n": -0.6, "g": 0.0}, "directed": True,
    "brand": {"name": "Do The Do", "handle": "dothado"}, "cast": CAST, "music_style": "cine", "music_seed": 37,
    "captionColor": "#ffe7a3", "accent": "#e86a5a", "lines": [],
}
for text, sh, extra in L:
    extra = dict(extra); extra.setdefault("gap", 0.26 if text.endswith((".", "?")) else 0.14)
    STORY["lines"].append(dict(text=text, shot=sh, **extra))

if __name__ == "__main__":
    build(STORY)
