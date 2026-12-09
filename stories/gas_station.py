"""Original story (fiction, written for Do The Do): 'Left at the Pump'. Illustrated verdict Short, third person, cars & road trips / a Christmas drive, a cruel aunt, a brother who drives off."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from sf.build import build  # noqa: E402

CAST = {
    "dean": dict(hair="short", hairColor="#3a2a20", beard="#4b3a30", hat="cap", hatColor="#3f7fd6", seed=121),
    "tess": dict(hair="wavy", hairColor="#c98a3a", earrings=True, scarf="#d62f2f", seed=122),
    "lily": dict(hair="ponytail", hairColor="#6b3a20", seed=123),
    "mom": dict(hair="bun", hairColor="#8d8d8d", stickHair="#a8a8a8", glasses=True, age="old", seed=124),
}


def C(id, x=540, y=2000, s=1.15, **kw):
    return dict(id=id, x=x, y=y, s=s, **kw)


def face_cam(c, zoom=1.8, drift=0.08, dy=0):
    hy = c["y"] - 610 * c["s"] + dy
    return {"from": [c["x"], hy + 40, zoom], "to": [c["x"], hy + 30, zoom * (1 + drift)]}


def shot(bg, chars=(), props=(), cam=None, tod="night", **kw):
    return dict(bg=bg, tod=tod, chars=list(chars), props=list(props), cam=cam or {"from": [540, 980, 1.0], "to": [540, 960, 1.07]}, **kw)


SIT = dict(legs="sit")
SNOW = dict(kind="snow", front=True, n=70)
DASH = dict(kind="dash", front=True, wheelX=780)
SEAT_D, SEAT_T = dict(kind="carseat", x=780, y=2000, s=1.0), dict(kind="carseat", x=300, y=2000, s=1.0)
GAS = dict(bgOpts={"price": "4.19", "name": "LAST GAS 80 MI"})
HIT = {"type": "hit", "at": 0.0, "gain": 0.9}
dean, tess, lily, mom = C("dean", 780, 2000, 1.0), C("tess", 300, 2000, 1.0), C("lily", 540, 1560, 0.62), C("mom")
L = [
    ("He drove off and left his own sister at a gas station,",
     shot("gasstation", [C("tess", 330, 2040, 0.95, expr="shock", pose="raise", look=1)], [dict(kind="minivan", x=830, y=1560, s=0.8, go=True, at=0.6), SNOW], {"from": [560, 1450, 1.0], "to": [520, 1440, 1.1]}, **GAS),
     dict(mood="tense", hi=["sister"])),
    ("at two in the morning, in the snow.", shot("gasstation", [C("tess", 540, 2000, 1.1, expr="angry", pose="fist", talking=True)], [SNOW], cam=face_cam(C("tess", 540, 2000, 1.1), 1.7, 0.12), **GAS),
     dict(mood="build", hi=["two", "snow."])),
    ("It was the Christmas drive to their mom's,",
     shot("carinside", [C("dean", 780, 2000, 1.0, expr="happy", look=-1, **SIT), C("tess", 300, 2000, 1.0, expr="neutral", look=1, **SIT)],
          [dict(kind="backrow", who="lily", x=540, y=1560, s=0.62, expr="happy", w=150), SEAT_D, SEAT_T, DASH], {"from": [540, 1350, 1.0], "to": [540, 1330, 1.08]}), dict(mood="calm", hi=["christmas"])),
    ("nine hours, in Dean's old minivan.", shot("plain", props=[dict(kind="minivan", x=540, y=1250, s=1.0), dict(kind="snow", n=50)], cam={"from": [540, 1050, 1.15], "to": [540, 1040, 1.25]}, bgOpts={"wall": "#c9d3ea"}),
     dict(mood="calm", hi=["nine"])),
    ("Tess didn't pay a single dollar for gas.", shot("gasstation", [C("dean", 640, 2000, 1.05, expr="sad", pose="hold", look=-1)], cam={"from": [420, 1350, 1.05], "to": [440, 1330, 1.16]}, **GAS),
     dict(mood="build", hi=["single", "dollar"])),
    ("She called his van a rolling dumpster,",
     shot("carinside", [C("tess", 400, 2000, 1.1, expr="disgust", pose="shrug", look=1, talking=True, **SIT)], [dict(kind="carseat", x=400, y=2000, s=1.1), dict(DASH, wheelX=None)], cam=face_cam(C("tess", 400, 2000, 1.1), 1.5, 0.1)),
     dict(mood="smug", hi=["dumpster,"])),
    ("and ate the kids' snacks, the whole bag.", shot("plain", props=[dict(kind="chips", x=540, y=800, s=1.0)], cam={"from": [540, 960, 1.0], "to": [540, 940, 1.1]}, bgOpts={"wall": "#e9b872"}),
     dict(mood="build", hi=["whole", "bag."])),
    ("Dean just kept driving. It's Christmas, right?",
     shot("carinside", [C("dean", 640, 2000, 1.1, expr="sad", look=0, **SIT)], [dict(kind="carseat", x=640, y=2000, s=1.1), dict(DASH, wheelX=640)], cam=face_cam(C("dean", 640, 2000, 1.1), 1.55, 0.1)),
     dict(mood="calm", hi=["christmas,"])),
    ("Then his little girl, Lily, asked her aunt a question.",
     shot("carinside", [], [dict(kind="backrow", who="lily", x=540, y=1700, s=0.85, expr="happy", w=420, col="#b8ab94", look=-1), dict(DASH, wheelX=None)], cam=face_cam(C("lily", 540, 1700, 0.85), 1.6, 0.1)),
     dict(mood="calm", hi=["lily,"])),
    ("Is Santa bringing me a bike this year?",
     shot("carinside", [], [dict(kind="backrow", who="lily", x=540, y=1700, s=0.85, expr="happy", w=420, col="#b8ab94", talking=True, blush=True), dict(DASH, wheelX=None)], cam=face_cam(C("lily", 540, 1700, 0.85), 2.1, 0.12)),
     dict(who="k", hi=["bike"])),
    ("Tess laughed.", shot("carinside", [C("tess", 400, 2000, 1.1, expr="happy", talking=True, look=1, **SIT)], [dict(kind="carseat", x=400, y=2000, s=1.1), dict(DASH, wheelX=None)],
                          cam=face_cam(C("tess", 400, 2000, 1.1), 1.8, 0.1)), dict(mood="smug", gap=0.2)),
    ("Santa's not real, sweetie. And your dad could never afford one.",
     shot("carinside", [C("tess", 650, 2080, 1.3, expr="smug", look=-1, talking=True, **SIT)], [dict(kind="otsHead", x=200, y=1780, s=1.4, front=True), dict(DASH, wheelX=None)], {"from": [600, 1320, 1.15], "to": [610, 1300, 1.24]}),
     dict(who="h", mood="reveal", hi=["not", "real,", "never"])),
    ("Lily didn't say another word.", shot("carinside", [], [dict(kind="backrow", who="lily", x=540, y=1700, s=0.85, expr="cry", w=420, col="#b8ab94"), dict(DASH, wheelX=None)], cam=face_cam(C("lily", 540, 1700, 0.85), 2.2, 0.1)),
     dict(mood="sad", hi=["another", "word."])),
    ("So at the next stop, Tess went inside for coffee,",
     shot("gasstation", [C("tess", 900, 1750, 0.7, expr="smug", look=1)], [dict(kind="minivan", x=200, y=1650, s=0.75), SNOW], {"from": [540, 1300, 1.0], "to": [560, 1300, 1.08]}, **GAS),
     dict(mood="tense", hi=["coffee,"])),
    ("and Dean drove off.", shot("carinside", [C("dean", 640, 2000, 1.1, expr="angry", look=0, **SIT)], [dict(kind="carseat", x=640, y=2000, s=1.1), dict(DASH, wheelX=640)],
                                 cam=face_cam(C("dean", 640, 2000, 1.1), 1.7, 0.14), bg_override=None),
     dict(mood="reveal", hi=["drove", "off."], sfx=[HIT])),
    ("He came back forty minutes later,", shot("plain", props=[dict(kind="clock", x=540, y=900, s=1.6, hour=2)], bgOpts={"wall": "#9fb4d8"}, cam={"from": [540, 900, 1.0], "to": [540, 900, 1.15]}),
     dict(mood="calm", hi=["forty"])),
    ("and she was still at the pump, screaming, with two coffees.",
     shot("gasstation", [C("tess", 540, 2000, 1.05, expr="angry", pose="hold", talking=True)], [dict(kind="coffee", x=540, y=1790, s=0.3, front=True), SNOW], {"from": [540, 1400, 1.1], "to": [540, 1380, 1.2]}, fx=["shake"], **GAS),
     dict(mood="build", hi=["screaming,"])),
    ("Now she's telling the whole family he left her to freeze,",
     shot("hearth", [C("tess", 330, 2000, 1.0, expr="cry", pose="face", look=1), C("mom", 790, 2000, 1.0, expr="angry", look=-1, flip=True)], cam={"from": [540, 1450, 1.0], "to": [540, 1430, 1.1]}, tod="dusk"),
     dict(mood="build", hi=["freeze,"])),
    ("and their mom wants an apology, at Christmas dinner.",
     shot("dining", [C("mom", 300, 1700, 0.75, expr="angry", pose="point", look=1, talking=True), C("dean", 780, 1720, 0.75, expr="neutral", pose="crossed", look=-1, flip=True)],
          cam={"from": [540, 1150, 1.0], "to": [540, 1170, 1.08]}, tod="dusk"), dict(mood="tense", hi=["apology,"])),
]

STORY = {
    "slug": "gas_station", "engine": "ink", "style": "stick", "title": "He drove off and left his sister at a gas station… on purpose #shorts",
    "voices": {"n": {"af_heart": 0.5, "af_nicole": 0.5}, "h": {"af_bella": 0.7, "af_sarah": 0.3}, "k": {"af_sky": 0.7, "af_nicole": 0.3}},
    "speed": {"n": 1.24, "h": 1.2, "k": 1.2}, "pitch": {"n": -0.6, "h": 0.8, "k": 1.8}, "directed": True,
    "brand": {"name": "Do The Do", "handle": "dothado"}, "cast": CAST, "music_style": "cine", "music_seed": 63,
    "captionColor": "#ffe7a3", "accent": "#e86a5a", "lines": [],
    "verdict": {"question": "WHO'S WRONG?", "options": ["🚗 DEAN", "☕ TESS", "😬 BOTH"], "cta": "COMMENT YOUR VERDICT 👇", "dur": 2.6,
                "line": {"who": "n", "text": "So, who's wrong here?", "mood": "question"}},
}
for text, sh, extra in L:
    extra = dict(extra); extra.setdefault("gap", 0.26 if text.endswith((".", "?", "!")) else 0.14)
    sh.pop("bg_override", None)
    STORY["lines"].append(dict(text=text, shot=sh, **extra))

if __name__ == "__main__":
    build(STORY)
