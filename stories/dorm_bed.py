"""Original story (fiction, written for Do The Do): 'Bed B'. Illustrated verdict Short, third person, college & roommates / a roommate secretly rents out Maya's dorm bed every weekend."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from sf.build import build  # noqa: E402

CAST = {
    "maya": dict(hair="curly", hairColor="#2a1a12", earrings=True, outfit="hoodie", outfitColor="#3f7fd6", seed=151),
    "jess": dict(hair="wavy", hairColor="#d9b25a", earrings=True, outfit="blouse", outfitColor="#e58fb0", seed=152),
    "dale": dict(hair="short", hairColor="#6b5a4a", mustache="#6b5a4a", outfit="tshirt", outfitColor="#5fa8a0", seed=153),
    "jmom": dict(hair="bob", hairColor="#c9a04a", earrings=True, glasses=True, seed=154),
    "jdad": dict(hair="bald", hairColor="#6b4a2a", beard="#6b4a2a", tie=True, outfitColor="#2f3e5c", seed=155),
    "clerk": dict(hair="bun", hairColor="#3a2a20", glasses=True, seed=156),
}


def C(id, x=540, y=2000, s=1.15, **kw):
    return dict(id=id, x=x, y=y, s=s, **kw)


def face_cam(c, zoom=1.8, drift=0.08, dy=0):
    hy = c["y"] - 610 * c["s"] + dy
    return {"from": [c["x"], hy + 40, zoom], "to": [c["x"], hy + 30, zoom * (1 + drift)]}


def shot(bg, chars=(), props=(), cam=None, tod="day", **kw):
    return dict(bg=bg, tod=tod, chars=list(chars), props=list(props), cam=cam or {"from": [540, 980, 1.0], "to": [540, 960, 1.07]}, **kw)


HIT = {"type": "hit", "at": 0.0, "gain": 0.9}
SLEEPER = dict(kind="sleeper", x=680, y=1700, s=0.86, flip=True)
ROWS = [["Sep 6", "Mr. Dale", "$80"], ["Sep 13", "the Parks", "$80"], ["Sep 20", "Mrs. Ortiz", "$80"], ["Sep 27", "Mr. Dale", "$80"],
        ["Oct 4", "Linda K.", "$80"], ["Oct 11", "Mr. Dale", "$80"], ["Oct 18", "the Hoangs", "$80"], ["Oct 25", "Gary", "$80"],
        ["Nov 1", "Mr. Dale", "$80"], ["Nov 8", "Bev + Tom", "$80"], ["Nov 15", "Mr. Dale", "$80"]]
maya, jess = C("maya"), C("jess")
L = [
    ("Maya came back to her dorm early, and a stranger was asleep in her bed.",
     shot("dorm", [C("maya", 210, 2040, 0.95, expr="shock", look=1)], [SLEEPER], {"from": [560, 1430, 1.0], "to": [580, 1420, 1.1]}, tod="night"),
     dict(mood="tense", hi=["stranger"])),
    ("A grown man, snoring, under her blanket.",
     shot("dorm", props=[dict(SLEEPER, x=540, y=1400, s=1.0)], cam={"from": [760, 1280, 1.7], "to": [770, 1270, 1.88]}, tod="night"),
     dict(mood="build", hi=["snoring,"])),
    ("Subscribe, because this gets so much worse.",
     shot("plain", props=[dict(kind="subscribe", x=500, y=930, s=1.0, at=0.8)], cam={"from": [540, 980, 1.0], "to": [540, 960, 1.08]}, bgOpts={"wall": "#e9e3d6"}),
     dict(mood="calm", hi=["subscribe,"])),
    ("He woke up, yawned, and asked her for more towels.",
     shot("dorm", [C("maya", 260, 2040, 0.95, expr="disgust", look=1), C("dale", 790, 2040, 1.0, expr="happy", pose="shrug", look=-1, flip=True)],
          cam={"from": [540, 1420, 1.02], "to": [540, 1410, 1.12]}, tod="night"),
     dict(mood="build", hi=["towels."])),
    ("Jess said towels were included.",
     shot("dorm", [C("dale", 640, 2080, 1.3, expr="happy", look=-1, flip=True, talking=True)], [dict(kind="otsHead", x=190, y=1760, s=1.4, front=True)],
          {"from": [600, 1310, 1.12], "to": [610, 1295, 1.22]}, tod="night"),
     dict(who="m", hi=["included."])),
    ("Jess. Her roommate.",
     shot("dorm", [C("maya", expr="angry", look=0.2)], cam=face_cam(maya, 2.3, 0.1), tod="night", fx=["shake"]),
     dict(mood="build", hi=["roommate."], sfx=[HIT])),
    ("Every weekend Maya went home, and Jess rented her bed out,",
     shot("dorm", [C("jess", 540, 2000, 1.05, expr="smug", pose="hips", look=0.5)], cam={"from": [540, 1380, 1.08], "to": [540, 1360, 1.17]}),
     dict(mood="smug", new_take=True, hi=["rented"])),
    ("forty dollars a night, to visiting parents.",
     shot("plain", props=[dict(kind="money", x=540, y=1000, s=1.6)], cam={"from": [540, 1000, 1.2], "to": [540, 1000, 1.05]}, bgOpts={"wall": "#cfe0d0"}),
     dict(mood="build", hi=["forty"])),
    ("Then Maya found a notebook in Jess's desk.",
     shot("dorm", [C("maya", 540, 2000, 1.1, expr="shock", pose="hold", look=0)], cam=face_cam(C("maya", 540, 2000, 1.1), 1.6, 0.1)),
     dict(mood="tense", hi=["notebook"])),
    ("Eleven weekends. Eight hundred and eighty dollars.",
     shot("plain", props=[dict(kind="ledger", x=540, y=1000, s=1.0, rows=ROWS, every=0.13, total="$880")], cam={"from": [540, 980, 0.95], "to": [540, 1000, 1.08]}, bgOpts={"wall": "#c9b48e"}),
     dict(mood="reveal", hi=["eleven", "eighty"])),
    ("Jess didn't even say sorry.",
     shot("dorm", [C("jess", 540, 2000, 1.05, expr="smug", pose="shrug", look=-0.3)], cam=face_cam(C("jess", 540, 2000, 1.05), 1.55, 0.1)),
     dict(mood="calm", hi=["sorry."])),
    ("It's a bed, Maya. Not a kidney.",
     shot("dorm", [C("jess", 640, 2080, 1.3, expr="smug", look=-1, flip=True, talking=True)], [dict(kind="otsHead", x=190, y=1760, s=1.4, front=True)],
          {"from": [600, 1310, 1.12], "to": [610, 1295, 1.22]}),
     dict(who="h", hi=["kidney."])),
    ("So Maya took that notebook straight to housing.",
     shot("office", [C("maya", 330, 2000, 1.0, expr="angry", pose="hold", look=1), C("clerk", 800, 2000, 1.0, expr="shock", look=-1, flip=True)],
          cam={"from": [560, 1400, 1.0], "to": [540, 1390, 1.1]}),
     dict(mood="tense", new_take=True, hi=["housing."])),
    ("Jess was kicked out of the dorms that same week,",
     shot("dorm", [C("jess", 540, 2000, 1.05, expr="cry", pose="face")], cam=face_cam(C("jess", 540, 2000, 1.05), 1.6, 0.1), bgOpts={"leftBed": "#e9e1cf"}),
     dict(mood="sad", hi=["kicked", "out"])),
    ("and she lost the scholarship that paid for her room.",
     shot("plain", props=[dict(kind="notice", x=540, y=1000, s=1.0, head="OFFICE OF FINANCIAL AID", title="SCHOLARSHIP STATUS", lines=["Student: Jessica R.", "Housing violation", "Effective: Spring"],
                               amount="$0.00", stamp="REVOKED", at=0.6)], cam={"from": [540, 1000, 1.0], "to": [540, 990, 1.12]}, bgOpts={"wall": "#e9e3d6"}, fx=["shake"]),
     dict(mood="reveal", hi=["scholarship"], sfx=[{"type": "hit", "at": 0.6, "gain": 0.9}])),
    ("Now her parents say Maya ruined her life, over a mattress.",
     shot("street", [C("jmom", 300, 2040, 0.95, expr="angry", pose="point", look=1, talking=True), C("jdad", 790, 2040, 0.95, expr="angry", pose="crossed", look=-1, flip=True)],
          cam={"from": [540, 1420, 1.02], "to": [540, 1410, 1.12]}, tod="golden"),
     dict(mood="build", hi=["ruined"])),
    ("Was Maya wrong to report her?",
     shot("dorm", [C("maya", expr="sad", look=0)], cam=face_cam(maya, 1.6, 0.1), tod="night", bgOpts={"bare": True}),
     dict(mood="question", hi=["wrong"])),
]

STORY = {
    "slug": "dorm_bed", "engine": "ink", "style": "stick", "title": "She found a stranger asleep in her dorm bed… #shorts",
    "voices": {"n": {"af_heart": 0.5, "af_nicole": 0.5}, "h": {"af_bella": 0.7, "af_sarah": 0.3}, "m": {"am_michael": 0.6, "am_onyx": 0.4}},
    "speed": {"n": 1.24, "h": 1.2, "m": 1.2}, "pitch": {"n": -0.6, "h": 0.8, "m": 0.0}, "directed": True,
    "brand": {"name": "Do The Do", "handle": "dothado"}, "cast": CAST, "music_style": "cine", "music_seed": 83,
    "captionColor": "#ffe7a3", "accent": "#e86a5a", "lines": [],
    "verdict": {"question": "WHO'S WRONG?", "options": ["🛏️ MAYA", "💸 JESS", "😬 BOTH"], "cta": "COMMENT YOUR VERDICT 👇", "dur": 2.6,
                "line": {"who": "n", "text": "You tell me. Who's wrong?", "mood": "question"}},
}
for text, sh, extra in L:
    extra = dict(extra); extra.setdefault("gap", 0.26 if text.endswith((".", "?", "!")) else 0.14)
    STORY["lines"].append(dict(text=text, shot=sh, **extra))

if __name__ == "__main__":
    build(STORY)
