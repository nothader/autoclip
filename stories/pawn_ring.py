"""Original story (fiction, written for Do The Do): 'Room Twelve'. Illustrated twist Short, first person, grandparents & elder care / a grandpa everyone calls confused sets a trap for the night aide stealing from residents."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from sf.build import build  # noqa: E402

CAST = {
    "me": dict(hair="ponytail", hairColor="#2a1a12", earrings=True, seed=131),
    "walt": dict(hair="grey", hairColor="#8d8d8d", stickHair="#a8a8a8", glasses=True, mustache="#a8a8a8", age="old", hat="cap", hatColor="#2f5f9e", seed=132),
    "derek": dict(hair="spiky", hairColor="#222222", beard="#3a2a20", seed=133),
    "mom": dict(hair="bob", hairColor="#5a3a28", earrings=True, seed=134),
    "ruiz": dict(hair="bun", hairColor="#8d8d8d", stickHair="#a8a8a8", earrings=True, age="old", seed=135),
    "owner": dict(hair="bald", hairColor="#8a5a34", beard="#8d8d8d", glasses=True, seed=136),
    "cop": dict(hair="short", hairColor="#3a2a20", hat="cowboy", mustache="#3a2a20", tie=True, outfitColor="#222222", seed=137),
}


def C(id, x=540, y=2000, s=1.15, **kw):
    return dict(id=id, x=x, y=y, s=s, **kw)


def face_cam(c, zoom=1.8, drift=0.08, dy=0):
    hy = c["y"] - 610 * c["s"] + dy
    return {"from": [c["x"], hy + 40, zoom], "to": [c["x"], hy + 30, zoom * (1 + drift)]}


def shot(bg, chars=(), props=(), cam=None, tod="day", **kw):
    return dict(bg=bg, tod=tod, chars=list(chars), props=list(props), cam=cam or {"from": [540, 980, 1.0], "to": [540, 960, 1.07]}, **kw)


def walker(c):
    return dict(kind="walker", x=c["x"], y=c["y"], s=c["s"], front=True)


HIT = {"type": "hit", "at": 0.0, "gain": 0.9}
WALT = C("walt", 330, 2000, 1.0)
SHOP = dict(bgOpts={"price": "$300"})
COUNTER = dict(kind="desk", x=540, y=1640, front=True, bell=False)
L = [
    ("My grandpa begged me to break him out of his nursing home,",
     shot("carehome", [C("walt", 330, 2000, 1.0, expr="scared", pose="down", look=1, talking=True), C("me", 790, 2000, 1.0, expr="shock", look=-1, flip=True)], [walker(WALT)],
          {"from": [560, 1420, 1.02], "to": [540, 1410, 1.12]}, tod="night", bgOpts={"door": False}), dict(mood="tense", hi=["break", "out"])),
    ("and he had a plan, drawn on a napkin.", shot("plain", props=[dict(kind="napkin", x=540, y=960, s=1.05)], cam={"from": [540, 980, 1.0], "to": [540, 950, 1.14]}, bgOpts={"wall": "#cfe0d0"}),
     dict(mood="build", hi=["napkin."])),
    ("Subscribe, because nobody believed him.", shot("plain", props=[dict(kind="subscribe", x=500, y=930, s=1.0, at=0.8)], cam={"from": [540, 980, 1.0], "to": [540, 960, 1.08]}, bgOpts={"wall": "#e9e3d6"}),
     dict(mood="calm", hi=["subscribe,"])),
    ("Things kept vanishing in that place,",
     shot("hallway", [C("walt", 540, 2000, 1.0, expr="angry", look=0.6)], [walker(C("walt", 540, 2000, 1.0))], {"from": [540, 1350, 1.05], "to": [540, 1330, 1.16]}, bgOpts={"wall": "#dfe6d6", "nums": ["10", "11", "12"]}),
     dict(mood="tense", hi=["vanishing"])),
    ("a brooch, a gold watch, a string of pearls,",
     shot("carehome", [C("ruiz", 560, 2000, 1.1, expr="sad", pose="face")], cam=face_cam(C("ruiz", 560, 2000, 1.1), 1.6, 0.1), bgOpts={"door": False}),
     dict(mood="build", hi=["brooch,", "watch,", "pearls,"])),
    ("and every time, the night aide said the same thing.",
     shot("hallway", [C("derek", 560, 2000, 1.05, expr="smug", pose="crossed", look=-0.4)], cam={"from": [540, 1380, 1.1], "to": [540, 1360, 1.2]}, tod="night", bgOpts={"wall": "#dfe6d6", "nums": ["10", "11", "12"]}),
     dict(mood="smug", hi=["night", "aide"])),
    ("Relax. They're just confused.",
     shot("carehome", [C("derek", 640, 2060, 1.3, expr="smug", pose="shrug", look=-1, talking=True)], [dict(kind="otsHead", x=190, y=1760, s=1.4, front=True)], {"from": [600, 1300, 1.12], "to": [610, 1290, 1.22]}, tod="night", bgOpts={"door": False}),
     dict(who="d", hi=["confused."])),
    ("Then Grandma's wedding ring vanished from his nightstand.",
     shot("plain", props=[dict(kind="ringbox", x=540, y=1080, s=3.2, empty=True)], cam={"from": [540, 980, 1.0], "to": [540, 960, 1.12]}, bgOpts={"wall": "#b98255"}),
     dict(mood="sad", hi=["wedding", "ring"])),
    ("So on Sunday, we snuck out the laundry door,",
     shot("street", [C("walt", 380, 2000, 0.95, expr="happy", look=1), C("me", 760, 2000, 0.95, expr="scared", look=-1, flip=True)], [walker(C("walt", 380, 2000, 0.95))],
          {"from": [540, 1420, 1.0], "to": [580, 1400, 1.1]}), dict(mood="tense", hi=["snuck", "laundry"])),
    ("and he had me drive to the only pawn shop in town.",
     shot("pawnshop", [C("walt", 250, 2000, 0.8, expr="angry", look=1), C("me", 900, 2000, 0.8, expr="neutral", look=-1, flip=True)], [walker(C("walt", 250, 2000, 0.8))],
          {"from": [540, 1250, 1.0], "to": [540, 1230, 1.08]}, **SHOP), dict(mood="build", hi=["pawn", "shop"])),
    ("And there it was, in the window.", shot("plain", props=[dict(kind="ringtray", x=540, y=980, s=1.05)], cam={"from": [540, 1000, 0.95], "to": [500, 960, 1.2]}, bgOpts={"wall": "#2a3346"}),
     dict(mood="reveal", hi=["window."])),
    ("Grandma's ring, for three hundred dollars.",
     shot("pawnshop", [C("walt", 540, 2000, 1.1, expr="angry", look=0.5)], [walker(C("walt", 540, 2000, 1.1))], cam=face_cam(C("walt", 540, 2000, 1.1), 1.7, 0.12), **SHOP),
     dict(mood="build", hi=["three", "hundred"])),
    ("The owner shrugged. Prove it's yours.",
     shot("plain", [C("owner", 560, 1960, 1.1, expr="smug", pose="shrug", talking=True)], [COUNTER], {"from": [560, 1380, 1.1], "to": [560, 1360, 1.2]}, bgOpts={"wall": "#c9b48e"}),
     dict(mood="smug", hi=["prove"])),
    ("Read the inside, son.",
     shot("plain", [C("walt", 620, 2080, 1.3, expr="smug", look=-1, talking=True)], [dict(kind="otsHead", x=190, y=1760, s=1.4, front=True)], {"from": [600, 1320, 1.12], "to": [610, 1300, 1.22]}, bgOpts={"wall": "#c9b48e"}),
     dict(who="g", hi=["inside,"])),
    ("Engraved inside, it said, Stolen from Walter, room twelve.",
     shot("plain", props=[dict(kind="engraved", x=540, y=1000, s=1.12, at=0.9, dur=1.6)], cam={"from": [540, 980, 1.0], "to": [540, 900, 1.2]}, bgOpts={"wall": "#e9e3d6"}, fx=["shake"]),
     dict(mood="reveal", hi=["stolen", "walter,", "twelve."], sfx=[{"type": "hit", "at": 0.9, "gain": 0.9}])),
    ("He'd scratched it in himself, and left it out, as bait.",
     shot("pawnshop", [C("walt", 330, 2000, 1.0, expr="smug", pose="crossed", look=1), C("me", 790, 2000, 1.0, expr="shock", look=-1, flip=True)], cam={"from": [540, 1420, 1.02], "to": [540, 1410, 1.12]}, **SHOP),
     dict(mood="smug", hi=["bait."])),
    ("The pawn ticket said, Derek. The night aide.",
     shot("plain", props=[dict(kind="receipt", x=520, y=960, s=1.5, title="PAWN TICKET #0412", rows=[["Item", "Gold ring"], ["Paid", "$40.00"], ["Seller", "DEREK M."]], total="$40.00")], cam={"from": [540, 980, 1.0], "to": [540, 1000, 1.14]}, bgOpts={"wall": "#c9b48e"}),
     dict(mood="build", hi=["derek."])),
    ("Police found a drawer of stolen jewelry in his locker.",
     shot("lockers", [C("cop", 820, 1900, 0.85, expr="angry", look=-1, pose="point"), C("derek", 260, 1900, 0.85, expr="scared", look=1)], [dict(kind="loot", x=540, y=1790, s=0.85, front=True)],
          {"from": [540, 1380, 1.0], "to": [540, 1370, 1.1]}), dict(mood="build", hi=["stolen", "jewelry"], sfx=[HIT])),
    ("Everyone said Grandpa was confused.",
     shot("carehome", [C("walt", 330, 2000, 1.0, expr="happy", look=1), C("me", 790, 2000, 1.0, expr="happy", look=-1, flip=True, blush=True)], [walker(WALT)], cam={"from": [540, 1420, 1.02], "to": [540, 1410, 1.1]}),
     dict(mood="calm", hi=["confused."])),
    ("He was the only one paying attention.",
     shot("carehome", [C("walt", 540, 2000, 1.1, expr="smug", pose="hold")], [dict(kind="ringbox", x=540, y=1830, s=1.1, front=True)], cam=face_cam(C("walt", 540, 2000, 1.1), 1.55, 0.12)),
     dict(mood="calm", hi=["only", "one"])),
]

STORY = {
    "slug": "pawn_ring", "engine": "ink", "style": "stick", "title": "Grandpa begged me to break him out of his nursing home… #shorts",
    "voices": {"n": {"af_heart": 0.5, "af_nicole": 0.5}, "g": {"am_onyx": 0.6, "am_michael": 0.4}, "d": {"am_liam": 0.6, "am_puck": 0.4}},
    "speed": {"n": 1.24, "g": 1.2, "d": 1.2}, "pitch": {"n": -0.6, "g": -1.2, "d": 0.0}, "directed": True,
    "brand": {"name": "Do The Do", "handle": "dothado"}, "cast": CAST, "music_style": "cine", "music_seed": 71,
    "captionColor": "#ffe7a3", "accent": "#e86a5a", "lines": [],
}
for text, sh, extra in L:
    extra = dict(extra); extra.setdefault("gap", 0.26 if text.endswith((".", "?", "!")) else 0.14)
    STORY["lines"].append(dict(text=text, shot=sh, **extra))

if __name__ == "__main__":
    build(STORY)
