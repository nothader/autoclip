"""Original story (fiction, written for Do The Do): 'Already in Your Room'. Illustrated twist Short, first person, travel & hotels / a motel clerk invents a husband to save a guest."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from sf.build import build  # noqa: E402

CAST = {
    "me": dict(hair="wavy", hairColor="#6b3a20", scarf="#3f7fd6", eyeColor="#3e2a1e", seed=111),
    "clerk": dict(hair="bun", hairColor="#8d8d8d", stickHair="#a8a8a8", glasses=True, earrings=True, age="old", seed=112),
    "man": dict(hair="short", hairColor="#222222", hat="cap", hatColor="#4a4f57", beard="#4b3a30", seed=113),
    "earl": dict(hair="bald", hairColor="#8a5a34", beard="#b5713c", seed=114),
    "cop": dict(hair="short", hairColor="#3a2a20", hat="cowboy", mustache="#3a2a20", tie=True, outfitColor="#222222", seed=115),
}


def C(id, x=540, y=2000, s=1.15, **kw):
    return dict(id=id, x=x, y=y, s=s, **kw)


def face_cam(c, zoom=1.8, drift=0.08, dy=0):
    hy = c["y"] - 610 * c["s"] + dy
    return {"from": [c["x"], hy + 40, zoom], "to": [c["x"], hy + 30, zoom * (1 + drift)]}


def shot(bg, chars=(), props=(), cam=None, **kw):
    return dict(bg=bg, tod="night", chars=list(chars), props=list(props), cam=cam or {"from": [540, 980, 1.0], "to": [540, 960, 1.07]}, **kw)


me, clerk, man, earl = C("me"), C("clerk"), C("man"), C("earl")
DOOR, OFFICE = dict(bgOpts={"view": "door"}), dict(bgOpts={"office": True})
DESK = dict(kind="desk", x=540, y=1620, front=True)
HIT = {"type": "hit", "at": 0.0, "gain": 0.9}
L = [
    ("I checked into a motel alone,",
     shot("lobby", [C("clerk", 760, 1960, 0.95, expr="happy", look=-1), C("me", 290, 2010, 1.0, expr="neutral", look=1)], [dict(kind="desk", x=1180, y=1660, front=True, bellX=-640)],
          {"from": [540, 1430, 1.08], "to": [540, 1420, 1.16]}), dict(mood="tense", hi=["alone"])),
    ("and the clerk told me my husband was already in my room.", shot("lobby", [C("clerk", expr="happy", talking=True)], cam=face_cam(clerk, 1.6, 0.14)), dict(mood="build", hi=["husband", "room"])),
    ("I don't have a husband.", shot("lobby", [C("me", expr="shock")], cam=face_cam(me, 2.2, 0.14), **DOOR), dict(mood="reveal", hi=["don't"], sfx=[HIT])),
    ("It was midnight, and I was exhausted,",
     shot("motel", props=[dict(kind="motelSign", x=740, y=640, s=0.95), dict(kind="car", x=330, y=1480, s=0.85, col="#3f7fd6")], cam={"from": [540, 960, 1.0], "to": [540, 1000, 1.1]}), dict(mood="calm", hi=["midnight"])),
    ("so I just laughed.",
     shot("lobby", [C("me", 540, 2000, 1.1, expr="happy", pose="shrug", talking=True)], cam={"from": [540, 1430, 1.25], "to": [540, 1420, 1.35]}, **DOOR), dict(mood="calm", hi=["laughed"])),
    ("But she didn't laugh, she got louder.", shot("lobby", [C("clerk", expr="neutral", look=0)], cam=face_cam(clerk, 2.3, 0.14)), dict(mood="tense", hi=["louder"])),
    ("Big guy, right? He said he'd come get your bags!",
     shot("lobby", [C("clerk", 600, 1960, 1.1, expr="happy", pose="wave", talking=True)], [DESK, dict(kind="otsHead", x=190, y=1660, s=1.4, front=True)], {"from": [560, 1330, 1.08], "to": [570, 1320, 1.17]}),
     dict(who="h", hi=["big", "guy"])),
    ("Then she slid me my room key,", shot("plain", props=[dict(kind="keycard", x=520, y=930, s=0.95, finger=True)], cam={"from": [540, 980, 1.0], "to": [540, 960, 1.12]}),
     dict(mood="build", hi=["key"], sfx=[{"type": "flick", "at": 0.3, "gain": 0.9}])),
    ("and on the back, she'd written four words.", shot("lobby", [C("me", expr="scared", look=0.2)], cam=face_cam(me, 1.8, 0.1), **DOOR), dict(mood="tense", hi=["four", "words"])),
    ("Don't turn around. Smile.", shot("plain", props=[dict(kind="keycard", x=540, y=930, s=1.0, lines=["Don't", "turn", "around.", "!Smile."], rot=0.03)], cam={"from": [540, 980, 1.0], "to": [540, 950, 1.16]}),
     dict(mood="reveal", hi=["smile"], sfx=[HIT])),
    ("In the mirror behind her, I saw a man in a gray cap,", shot("plain", props=[dict(kind="mirror", x=540, y=900, s=1.0, who="man")], cam={"from": [540, 950, 0.98], "to": [550, 900, 1.3]}),
     dict(mood="tense", hi=["mirror", "gray", "cap"])),
    ("the same man from the gas station, two hours back.",
     shot("gasstation", [C("me", 270, 2000, 0.95, expr="neutral", look=-0.6), C("man", 830, 1850, 0.75, expr="angry", look=-1)], cam={"from": [540, 1400, 1.03], "to": [570, 1400, 1.15]}), dict(mood="build", hi=["same", "man"])),
    ("So I smiled, and said, that's him, always in a hurry.", shot("lobby", [C("me", expr="happy", sweat=True, talking=True)], cam=face_cam(me, 1.8, 0.1), **DOOR), dict(mood="calm", hi=["smiled"])),
    ("Then the office door opened,", shot("lobby", [C("clerk", 330, 2000, 1.05, expr="smug", look=1)], [dict(kind="desk", x=-420, y=1700, front=True, bell=False)], {"from": [520, 1330, 1.05], "to": [600, 1300, 1.2]}, **OFFICE),
     dict(mood="build", sfx=[{"type": "clunk", "at": 0.3, "gain": 0.8}])),
    ("and out came a giant in bunny slippers.",
     shot("lobby", [C("earl", 640, 1560, 1.45, expr="neutral", pose="hips"), C("me", 190, 1960, 0.7, expr="shock", look=1)], [dict(kind="bunnies", x=640, y=2095, s=1.45, front=True)], {"from": [560, 1820, 1.25], "to": [560, 1400, 0.82]}, **OFFICE),
     dict(mood="build", hi=["giant", "bunny", "slippers"])),
    ("There you are, honey! What took you so long?", shot("lobby", [C("earl", expr="happy", talking=True, pose="wave")], cam=face_cam(earl, 1.45, 0.12), **OFFICE), dict(who="m", hi=["honey"])),
    ("The man in the cap walked straight out,", shot("lobby", [C("man", expr="scared", look=-1)], cam=face_cam(man, 1.7, 0.1), **DOOR), dict(mood="calm", hi=["out"])),
    ("and right into the sheriff she'd already called.",
     shot("motel", [C("man", 300, 2010, 0.95, expr="shock", look=1, pose="raise"), C("cop", 790, 2010, 1.0, expr="angry", look=-1, pose="hips")], cam={"from": [540, 1430, 1.03], "to": [540, 1420, 1.13]}),
     dict(mood="build", hi=["sheriff"], sfx=[HIT])),
    ("She'd watched him pull in behind me, with his headlights off.",
     shot("motel", props=[dict(kind="car", x=800, y=1400, s=0.75, col="#3f7fd6"), dict(kind="car", x=270, y=1600, s=0.9, col="#4a4f57")], cam={"from": [560, 1280, 1.0], "to": [440, 1340, 1.2]}), dict(mood="tense", hi=["headlights", "off"])),
    ("The giant was Earl, her actual husband.",
     shot("lobby", [C("earl", 730, 1940, 1.12, expr="happy", look=-1, blush=True), C("clerk", 310, 2010, 0.92, expr="happy", look=1, blush=True)], cam={"from": [540, 1430, 1.05], "to": [540, 1410, 1.14]}), dict(mood="calm", hi=["earl", "actual"])),
    ("And every Christmas, I bake cookies for my husband,", shot("kitchen", [C("me", 540, 1980, 1.1, expr="happy", pose="hold", blush=True)], [dict(kind="cookies", x=540, y=1740, s=0.5, front=True)],
                                                                {"from": [540, 1430, 1.2], "to": [540, 1440, 1.3]}), dict(mood="calm", hi=["cookies", "my", "husband"])),
    ("and his wife.", shot("plain", props=[dict(kind="cookies", x=540, y=930, s=1.05, tag=["To my husband", "(and his wife)"])], cam={"from": [540, 1010, 1.0], "to": [540, 1030, 1.16]}), dict(mood="calm", hi=["wife"])),
]

STORY = {
    "slug": "motel_husband", "engine": "ink", "style": "stick", "title": "My husband was already in my motel room… I'm not married #shorts",
    "voices": {"n": {"af_heart": 0.5, "af_nicole": 0.5}, "h": {"af_bella": 0.7, "af_sarah": 0.3}, "m": {"am_michael": 0.6, "am_onyx": 0.4}}, "speed": {"n": 1.24, "h": 1.2, "m": 1.2},
    "pitch": {"n": -0.6, "h": 0.8, "m": -0.8}, "directed": True,
    "brand": {"name": "Do The Do", "handle": "dothado"}, "cast": CAST, "music_style": "cine", "music_seed": 52,
    "captionColor": "#ffe7a3", "accent": "#e86a5a", "lines": [],
}
for text, sh, extra in L:
    extra = dict(extra); extra.setdefault("gap", 0.26 if text.endswith((".", "?", "!")) else 0.14)
    STORY["lines"].append(dict(text=text, shot=sh, **extra))

if __name__ == "__main__":
    build(STORY)
