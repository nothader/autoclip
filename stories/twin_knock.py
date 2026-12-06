"""Original story (fiction, written for Do The Do): 'Still in the Wall'. Illustrated twist Short, first person, moving house & strangers / estranged twins at Christmas."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from sf.build import build  # noqa: E402

OLD = dict(skin="#f0c8a8", hair="grey", hairColor="#b9b9b9", age="old", mustache="#c9c9c9", scarf="#d62f2f", stickHair="#b4b4b4")
YOUNG = dict(hair="short", age=None, mustache=None, scarf=None, stickHair=None)
CAST = {
    "me": dict(skin="#e8b48c", hair="long", earrings=True, hairColor="#4a2f20", outfit="hoodie", outfitColor="#5b7fa6", eyeColor="#3e2a1e", seed=91),
    "warren": dict(OLD, seed=92), "walter": dict(OLD, seed=92),
}


def C(id, x=540, y=2000, s=1.15, **kw):
    return dict(id=id, x=x, y=y, s=s, **kw)


def face_cam(c, zoom=1.8, drift=0.08, dy=0):
    hy = c["y"] - 610 * c["s"] + dy
    return {"from": [c["x"], hy + 40, zoom], "to": [c["x"], hy + 30, zoom * (1 + drift)]}


def shot(bg, chars=(), props=(), cam=None, **kw):
    return dict(bg=bg, tod="night", chars=list(chars), props=list(props), cam=cam or {"from": [540, 980, 1.0], "to": [540, 960, 1.07]}, **kw)


me, war = C("me"), C("warren")
SNOW = dict(kind="snow", clip=[262, 372, 556, 1120], n=45)
HIT = {"type": "hit", "at": 0.0, "gain": 0.9}
L = [
    ("On Christmas Eve, a dead man knocked on my front door.",
     shot("porch", [C("warren", 540, 1700, 1.0, expr="neutral")], [SNOW], {"from": [540, 1120, 1.25], "to": [540, 1130, 1.45]}),
     dict(mood="tense", hi=["dead"], sfx=[{"type": "knock", "at": 0.0, "gain": 0.7}])),
    ("I knew his face, because I'd bought his house.", shot("hearth", [C("me", expr="shock", pose="mouth")], cam=face_cam(me, 1.6)), dict(mood="build", hi=["face"])),
    ("His name was Walter Boone, he died in January,", shot("house", bgOpts={}, props=[dict(kind="badge", x=540, y=1150, s=0.9, text="SOLD", col="#d62f2f")],
                                                       cam={"from": [540, 930, 1.0], "to": [540, 960, 1.1]}), dict(mood="calm", hi=["january"])),
    ("and his portrait still hung in my hallway.", shot("plain", props=[dict(kind="portrait", x=540, y=930, s=1.05, who="walter", text="WALTER BOONE")],
                                                                cam={"from": [540, 980, 1.0], "to": [540, 960, 1.14]}), dict(mood="build", hi=["portrait"])),
    ("Same white mustache, same red scarf,", shot("porch", [C("warren", expr="neutral")], [dict(kind="snow", n=40)], face_cam(war, 2.0, 0.12, 60)), dict(mood="tense", hi=["scarf"])),
    ("standing right there in the snow.",
     shot("house", [C("warren", 540, 1800, 0.62, expr="sad")], [dict(kind="snow", n=90)], {"from": [540, 1200, 1.05], "to": [540, 1260, 1.18]}), dict(mood="build")),
    ("He looked past me, and said,",
     shot("porch", [C("warren", 620, 2000, 1.2, expr="sad", look=-1)], [dict(kind="otsHead", x=200, y=1640, s=1.4, front=True)], {"from": [580, 1280, 1.1], "to": [590, 1270, 1.18]}), dict(mood="whisper")),
    ("Is it still in the wall?", shot("porch", [C("warren", expr="scared", talking=True)], cam=face_cam(war, 2.5, 0.12)), dict(who="m", hi=["wall"], sfx=[HIT])),
    ("I should have slammed the door.", shot("hearth", [C("me", expr="scared", pose="face")], cam=face_cam(me, 1.8)), dict(mood="tense", hi=["slammed"])),
    ("But he walked straight to my fireplace,",
     shot("hearth", [C("me", 220, 2060, 0.95, expr="shock", look=1), C("warren", 760, 1980, 0.95, expr="sad", pose="point", look=1)], cam={"from": [540, 1330, 1.0], "to": [550, 1310, 1.08]}), dict(mood="build")),
    ("counted seven bricks up, and pulled one out.", shot("plain", props=[dict(kind="brickwall", x=540, y=900, s=1.0, at=1.3)], cam={"from": [540, 980, 1.0], "to": [540, 940, 1.2]}),
     dict(mood="build", hi=["seven"], sfx=[{"type": "clunk", "at": 1.5, "gain": 0.8}])),
    ("Behind it was a rusty cookie tin,", shot("plain", props=[dict(kind="tin", x=540, y=950, s=1.05)], cam={"from": [540, 1030, 1.0], "to": [540, 1030, 1.14]}), dict(mood="tense", hi=["tin"])),
    ("but his hands shook so badly, I opened it.",
     shot("hearth", [C("me", 300, 2050, 1.0, expr="scared", pose="hold", look=1), C("warren", 790, 2050, 1.0, expr="cry", pose="face", look=-1)],
          [dict(kind="tin", x=300, y=1800, s=0.36, hand=False, front=True)], {"from": [540, 1480, 1.0], "to": [540, 1470, 1.07]}), dict(mood="calm")),
    ("Forty Christmas cards, all sealed, all addressed to Warren.",
     shot("plain", props=[dict(kind="tin", x=540, y=1020, s=1.1, open=True, name="Warren")], cam={"from": [540, 1030, 1.0], "to": [560, 960, 1.16]}), dict(mood="reveal", hi=["forty", "warren"])),
    ("That's me. Walter was my twin. We grew up here.", shot("hearth", [C("warren", expr="cry", talking=True)], cam=face_cam(war, 2.0, 0.1)), dict(who="m", hi=["twin"], sfx=[HIT])),
    ("They had one stupid fight in nineteen eighty-five,",
     shot("hearth", [dict(C("warren", 290, 2050, 0.95, expr="angry", pose="fist", look=1), **YOUNG), dict(C("walter", 800, 2050, 0.95, expr="angry", pose="fist", look=1, flip=True), **YOUNG)],
          [dict(kind="badge", x=540, y=930, s=0.75, text="1985", col="#d62f2f")], {"from": [540, 1330, 1.0], "to": [540, 1320, 1.09]}), dict(mood="build", hi=["fight"])),
    ("and never spoke again.", shot("plain", [C("warren", 540, 2050, 0.9, expr="sad")], [dict(kind="snow", n=50)], {"from": [540, 1500, 1.15], "to": [540, 1480, 1.0]}), dict(mood="calm", hi=["never"])),
    ("But at the bottom was one more envelope, for me.",
     shot("plain", props=[dict(kind="addressed", x=540, y=930, s=1.05, lines=["To whoever", "lives here now"])], cam={"from": [540, 1000, 1.0], "to": [540, 960, 1.15]}),
     dict(mood="tense", hi=["me"], sfx=[{"type": "rustle", "at": 0.1, "gain": 0.8}])),
    ("It said, if a man with my face shows up at Christmas,", shot("living", [C("me", expr="shock", look=-0.3)], cam=face_cam(me, 1.8)), dict(mood="whisper", hi=["face"])),
    ("please let him in. He's always late.",
     shot("plain", props=[dict(kind="note", x=540, y=950, s=1.1, lines=["", "Please let", "him in.", "He's always", "!late."])], cam={"from": [540, 1080, 1.25], "to": [540, 1080, 1.38]}), dict(mood="reveal", hi=["late"])),
    ("So I set another plate.",
     shot("dining", [C("me", 290, 1930, 0.95, expr="happy", look=1), C("warren", 790, 1930, 0.95, expr="happy", look=-1, blush=True)],
          [dict(kind="plates", x=540, y=1660, s=1.0, front=True)], {"from": [540, 1380, 1.12], "to": [540, 1370, 1.22]}), dict(mood="calm", hi=["plate"])),
]

STORY = {
    "slug": "twin_knock", "engine": "ink", "style": "stick", "title": "A dead man knocked on my door… “Is it still in the wall?” #shorts",
    "voices": {"n": {"af_heart": 0.5, "af_nicole": 0.5}, "m": {"am_michael": 0.6, "am_onyx": 0.4}}, "speed": {"n": 1.24, "m": 1.2},
    "pitch": {"n": -0.6, "m": -0.8}, "directed": True,
    "brand": {"name": "Do The Do", "handle": "dothado"}, "cast": CAST, "music_style": "cine", "music_seed": 33,
    "captionColor": "#ffe7a3", "accent": "#e86a5a", "lines": [],
}
for text, sh, extra in L:
    extra = dict(extra); extra.setdefault("gap", 0.26 if text.endswith((".", "?")) else 0.14)
    STORY["lines"].append(dict(text=text, shot=sh, **extra))

if __name__ == "__main__":
    build(STORY)
