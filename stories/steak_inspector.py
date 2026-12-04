"""Original story (fiction, written for Do The Do): 'Pick It Up'. Illustrated twist Short, first person, restaurants & service jobs -> karma."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from sf.build import build  # noqa: E402

CAST = {
    "me": dict(skin="#e8b48c", hair="long", hairColor="#5a3a24", earrings=True, outfit="apron", outfitColor="#f4f1ea", eyeColor="#3e2a1e", seed=81),
    "me2": dict(skin="#e8b48c", hair="long", hairColor="#5a3a24", earrings=True, outfit="shirt", outfitColor="#5b7fa6", eyeColor="#3e2a1e", seed=81),
    "grant": dict(skin="#f0bc98", hair="short", hairColor="#6b4a2a", outfit="suit", outfitColor="#3a3f4a", mustache="#6b4a2a", seed=82),
    "f1": dict(skin="#c98e66", hair="bald", hairColor="#2b1c13", outfit="shirt", outfitColor="#8d6e4f", beard="#2b1c13", seed=83),
    "f2": dict(skin="#f2c6a0", hair="spiky", hairColor="#c9a04a", outfit="shirt", outfitColor="#6d8f6a", seed=84),
}


def C(id, x=540, y=2000, s=1.15, **kw):
    return dict(id=id, x=x, y=y, s=s, **kw)


def face_cam(c, zoom=1.8, drift=0.08, dy=0):
    hy = c["y"] - 610 * c["s"] + dy
    return {"from": [c["x"], hy + 40, zoom], "to": [c["x"], hy + 30, zoom * (1 + drift)]}


def shot(bg, tod="night", chars=(), props=(), cam=None, **kw):
    return dict(bg=bg, tod=tod, chars=list(chars), props=list(props), cam=cam or {"from": [540, 980, 1.0], "to": [540, 960, 1.07]}, **kw)


me, me2, grant = C("me"), C("me2"), C("grant")
FLOOR_STEAK = dict(kind="steak", floor=True, front=True)
L = [
    ("A man dumped his steak on the floor, and told me to pick it up.",
     shot("restaurant", chars=[C("me", 300, 2050, 1.0, expr="shock", look=1), C("grant", 790, 2050, 1.0, expr="smug", pose="point", look=-1, flip=True)],
          props=[dict(FLOOR_STEAK, x=520, y=2000, s=0.8)], cam={"from": [540, 1380, 1.0], "to": [540, 1360, 1.09]}),
     dict(mood="tense", hi=["floor,"])),
    ("It was my last shift as a waitress,", shot("restaurant", chars=[C("me", expr="sad", look=0.2)], cam=face_cam(me, 1.6)), dict(mood="calm")),
    ("and he'd sent that steak back three times.", shot("restaurant", props=[dict(kind="steak", x=540, y=1150, s=1.3)], bgOpts={},
                                                        cam={"from": [540, 1130, 1.25], "to": [540, 1120, 1.4]}), dict(mood="build", hi=["three"])),
    ("First it was too cold, then too rare, then too slow.", shot("restaurant", chars=[C("grant", expr="disgust", pose="crossed", look=0)], cam=face_cam(grant, 1.7)), dict(mood="build")),
    ("His friends thought it was hilarious.", shot("restaurant", chars=[C("f1", 300, 2000, 0.95, expr="happy", look=1), C("f2", 780, 2000, 0.95, expr="happy", look=-1, flip=True)],
                                                   cam={"from": [540, 1350, 1.05], "to": [540, 1340, 1.13]}), dict(mood="smug")),
    ("Go on, sweetheart. That's what you're paid for.",
     shot("restaurant", chars=[C("grant", 660, 2080, 1.3, expr="smug", look=-1, flip=True, talking=True)],
          props=[dict(kind="otsHead", x=200, y=1780, s=1.5, front=True, hair="#5a3a24", col="#f4f1ea")], cam={"from": [600, 1320, 1.15], "to": [610, 1300, 1.22]}),
     dict(who="m", mood="smug", hi=["paid"])),
    ("So I knelt down, picked it up, and smiled.", shot("restaurant", chars=[C("me", 540, 2100, 1.1, expr="neutral", pose="hold", look=0)],
                                                         props=[dict(FLOOR_STEAK, x=520, y=1960, s=0.5)], cam={"from": [540, 1500, 1.2], "to": [540, 1480, 1.3]}), dict(mood="calm", hi=["smiled."])),
    ("He left one penny, and a napkin that said,", shot("plain", props=[dict(kind="note", x=540, y=1000, s=0.9, lines=["", "", ""], hand=False)], bgOpts={"wall": "#e8dcc4"},
                                                         cam={"from": [540, 1000, 1.0], "to": [540, 990, 1.1]}), dict(mood="tense", hi=["penny,"])),
    ("Get a real job, sweetheart.", shot("plain", props=[dict(kind="note", x=540, y=1000, s=0.9, lines=["", "Get a", "REAL job.", ""], hand=False)], bgOpts={"wall": "#e0d2b4"},
                             cam={"from": [540, 900, 1.6], "to": [540, 890, 1.85]}, fx=["shake"]),
     dict(who="m", mood="smug", hi=["real"], sfx=[{"type": "hit", "at": 0.0, "gain": 0.7}])),
    ("What he didn't know was,", shot("restaurant", chars=[C("me", expr="smug", look=0)], cam=face_cam(me, 2.4, 0.1)), dict(mood="whisper")),
    ("I'd passed my state exam that same morning.", shot("plain", "day", props=[dict(kind="badge", x=540, y=1000, s=1.2, text="EXAM: PASSED", col="#3a6a4a")], bgOpts={"wall": "#e9d7a8"},
                                                          cam={"from": [540, 1000, 1.0], "to": [540, 1000, 1.12]}), dict(mood="build", hi=["passed"])),
    ("On Monday, I started my real job,", shot("office", "day", chars=[C("me2", expr="happy", look=0.3)], cam=face_cam(me2, 1.6)), dict(mood="calm", new_take=True)),
    ("as a county health inspector.", shot("plain", "day", props=[dict(kind="clipboard", x=540, y=1050, s=1.05, marks=["", "", "", ""], skin="#ffffff")], bgOpts={"wall": "#cfe0ea"},
                                           cam={"from": [540, 1100, 1.3], "to": [540, 1050, 1.05]}),
     dict(mood="reveal", hi=["inspector."], sfx=[{"type": "hit", "at": 0.05, "gain": 0.9}])),
    ("My very first inspection?", shot("street", "day", chars=[C("me2", 540, 2050, 1.0, expr="neutral", pose="hold", look=0.4)], cam={"from": [540, 1300, 1.0], "to": [540, 1290, 1.08]}),
     dict(mood="tense")),
    ("A steakhouse on Main Street.", shot("street", "day", props=[dict(kind="sign", x=540, y=950, s=1.1, text="GRANT'S", sub="STEAKHOUSE", col="#7a3b33")],
                                          cam={"from": [540, 950, 1.0], "to": [540, 950, 1.14]}), dict(mood="build", hi=["steakhouse"])),
    ("The owner opened the kitchen door,", shot("steakkitchen", "day", chars=[C("grant", 760, 2050, 1.0, expr="smug", look=-1, flip=True)],
                                                cam={"from": [600, 1350, 1.0], "to": [620, 1340, 1.07]}), dict(mood="tense")),
    ("and he froze, right in the doorway.", shot("steakkitchen", "day", chars=[C("grant", expr="shock")], cam=face_cam(grant, 2.6, 0.1), fx=["shake"]),
     dict(mood="tense", hi=["froze,"], sfx=[{"type": "hit", "at": 0.0, "gain": 1.0}])),
    ("I didn't mention the steak. I didn't have to.", shot("steakkitchen", "day", chars=[C("me2", expr="smug", look=0.2)], cam=face_cam(me2, 1.7)), dict(mood="calm")),
    ("His walk-in fridge was at fifty-two degrees,", shot("steakkitchen", "day", bgOpts={"temp": "52°F"}, props=[dict(kind="badge", x=880, y=900, s=1.0, text="52°F", col="#d62f2f")], cam={"from": [800, 950, 1.3], "to": [820, 930, 1.45]}), dict(mood="build", hi=["fifty-two"])),
    ("and the floor was worse than mine ever was.", shot("steakkitchen", "day", bgOpts={"temp": "52°F", "dirty": True}, props=[dict(kind="stain", x=320, y=1650, s=1.2), dict(kind="stain", x=760, y=1820, s=0.9), dict(kind="stain", x=560, y=1450, s=0.7), dict(kind="steak", floor=True, x=420, y=1950, s=0.6)], cam={"from": [540, 1500, 1.15], "to": [540, 1520, 1.25]}),
     dict(mood="build", hi=["worse"])),
    ("By noon, there was a red sign on his door.", shot("plain", "day", props=[dict(kind="closed", x=540, y=1000, s=1.2)], bgOpts={"wall": "#c8b49a"},
                                                         cam={"from": [540, 1000, 1.0], "to": [540, 1000, 1.14]}), dict(mood="build", hi=["red"])),
    ("I handed him the report and said, get a real kitchen.",
     shot("steakkitchen", "day", chars=[C("me2", 300, 2050, 1.0, expr="smug", pose="hold", look=1), C("grant", 790, 2050, 1.0, expr="sad", look=-1, flip=True)],
          props=[dict(kind="clipboard", x=470, y=1530, s=0.32, marks=["x", "x", "x", "x"], grade="F", hand=False)], bgOpts={"dirty": True},
          cam={"from": [540, 1380, 1.0], "to": [540, 1360, 1.1]}), dict(mood="smug", hi=["kitchen."])),
]

STORY = {
    "slug": "steak_inspector", "engine": "ink", "style": "stick", "title": "He made me pick his steak up off the floor… then I became the health inspector #shorts",
    "voices": {"n": {"af_heart": 0.5, "af_nicole": 0.5}, "m": {"am_michael": 0.6, "am_onyx": 0.4}}, "speed": {"n": 1.24, "m": 1.2},
    "pitch": {"n": -0.6, "m": 0.0}, "directed": True,
    "brand": {"name": "Do The Do", "handle": "dothado"}, "cast": CAST, "music_style": "cine", "music_seed": 21,
    "captionColor": "#ffe7a3", "accent": "#e86a5a", "lines": [],
}
for text, sh, extra in L:
    extra = dict(extra); extra.setdefault("gap", 0.26 if text.endswith((".", "?")) else 0.14)
    STORY["lines"].append(dict(text=text, shot=sh, **extra))

if __name__ == "__main__":
    build(STORY)
