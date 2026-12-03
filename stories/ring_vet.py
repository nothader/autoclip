"""Original story (fiction, written for Do The Do): 'The Ring in the Beagle'. Stick-style twist Short, first person. Pets & vets / proposal."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from sf.build import build  # noqa: E402

CAST = {
    "me": dict(hair="long", hairColor="#3a2418", earrings=True, seed=121),
    "sam": dict(hair="short", hairColor="#4a3a30", beard=True, seed=122),
    "vet": dict(hair="bun", hairColor="#7a4a30", glasses=True, seed=123),
}


def C(id, x=540, y=2000, s=1.15, **kw):
    return dict(id=id, x=x, y=y, s=s, **kw)


def face_cam(c, zoom=1.8, drift=0.08, dy=0):
    hy = c["y"] - 610 * c["s"] + dy
    return {"from": [c["x"], hy + 40, zoom], "to": [c["x"], hy + 30, zoom * (1 + drift)]}


def shot(bg, tod="day", chars=(), props=(), cam=None, **kw):
    return dict(bg=bg, tod=tod, chars=list(chars), props=list(props), cam=cam or {"from": [540, 980, 1.0], "to": [540, 960, 1.07]}, **kw)


me, sam, vet = C("me"), C("sam"), C("vet")
BAG = dict(kind="ringBag", x=540, y=1000, s=1.2)
SICK = dict(kind="dog", x=420, y=1190, s=0.75, lying=True, sad=True)
NOXRAY = {"xray": False}

L = [
    ("The vet pulled a diamond ring out of my dog,", shot("vet", props=[BAG], cam={"from": [540, 980, 1.3], "to": [540, 990, 1.12]}, fx=["shake"]),
     dict(mood="tense", hi=["diamond", "ring"], sfx=[{"type": "hit", "at": 0.0, "gain": 0.7}])),
    ("and it wasn't mine.", shot("vet", chars=[C("me", expr="shock")], bgOpts=NOXRAY, cam=face_cam(me, 2.6, 0.12, dy=-5), fx=["shake"]),
     dict(mood="reveal", hi=["wasn't", "mine."])),
    ("My beagle, Biscuit, eats everything.", shot("living", chars=[C("me", 760, 2000, 1.0, expr="happy", look=-1, flip=True)], props=[dict(kind="dog", x=330, y=1560, s=0.9, happy=True)],
                                                cam={"from": [540, 1330, 1.0], "to": [540, 1320, 1.08]}), dict(mood="calm", hi=["Biscuit,"])),
    ("Socks, crayons, once a whole birthday cake.", shot("plain", props=[dict(kind="sock", x=250, y=900, s=1.0), dict(kind="cake", x=600, y=1150, s=1.1), dict(kind="dog", x=640, y=1560, s=0.8, happy=True, flip=True)],
                                                       bgOpts={"wall": "#f3e2c0"}, cam={"from": [520, 1100, 1.0], "to": [540, 1110, 1.1]}), dict(mood="calm", hi=["cake."])),
    ("But that Tuesday, she wouldn't get up.", shot("living", props=[dict(kind="dog", x=600, y=1600, s=1.0, lying=True, sad=True)], cam={"from": [480, 1480, 1.25], "to": [470, 1480, 1.38]}),
     dict(mood="sad", hi=["wouldn't"])),
    ("So me and my boyfriend, Sam, rushed her in.", shot("vet", chars=[C("me", 640, 2050, 0.95, expr="scared", look=-1, flip=True), C("sam", 900, 2000, 1.0, expr="sad", look=-1, flip=True)], props=[SICK],
                                                         cam={"from": [560, 1350, 0.95], "to": [560, 1340, 1.02]}), dict(mood="tense", hi=["Sam,"])),
    ("The X-ray showed a perfect little circle.", shot("plain", props=[dict(kind="xray", x=540, y=1000, s=1.05, circle=True)], bgOpts={"wall": "#4a5866"},
                                                     cam={"from": [540, 1000, 1.0], "to": [580, 1020, 1.25]}), dict(mood="build", hi=["circle."])),
    ("An hour later, the vet came out,", shot("vet", chars=[C("vet", 560, 2000, 1.05, expr="neutral", pose="hold")], cam={"from": [540, 1300, 1.05], "to": [540, 1290, 1.12]}),
     dict(mood="tense")),
    ("holding a tiny plastic bag.", shot("vet", props=[dict(BAG, s=0.9)], cam={"from": [540, 1000, 1.0], "to": [540, 1000, 1.12]}), dict(mood="tense", hi=["bag."])),
    ("Inside, a real diamond ring.", shot("vet", props=[BAG], cam={"from": [540, 950, 1.5], "to": [540, 940, 1.75]}), dict(mood="build", hi=["diamond"])),
    ("I don't own a single diamond.", shot("vet", chars=[C("me", expr="disgust", look=0)], bgOpts=NOXRAY, cam=face_cam(me, 1.8)), dict(mood="calm", hi=["single"])),
    ("So I turned to Sam,", shot("vet", chars=[C("me", 330, 2000, 1.05, expr="angry", look=1), C("sam", 770, 2000, 1.05, expr="neutral", look=-1, flip=True)], bgOpts=NOXRAY,
                                 cam={"from": [540, 1350, 1.05], "to": [540, 1340, 1.12]}), dict(mood="build")),
    ("and he was white as a sheet.", shot("vet", chars=[C("sam", expr="scared", look=0)], bgOpts=NOXRAY, cam=face_cam(sam, 1.9, 0.1)), dict(mood="tense", hi=["white"])),
    ("Whose ring is this, Sam?", shot("vet", chars=[C("me", 680, 2080, 1.3, expr="angry", look=-1, talking=True, flip=True)], bgOpts=NOXRAY,
                                      props=[dict(kind="otsHead", x=200, y=1780, s=1.5, front=True)], cam={"from": [600, 1320, 1.15], "to": [620, 1300, 1.22]}), dict(who="h", mood="tense")),
    ("He didn't answer.", shot("vet", chars=[C("sam", expr="sad", look=0.3)], bgOpts=NOXRAY, cam=face_cam(sam, 1.6)), dict(mood="calm")),
    ("He just took the bag,", shot("vet", props=[dict(BAG, s=1.0, rot=0.1)], bgOpts=NOXRAY, cam={"from": [540, 1000, 1.2], "to": [520, 980, 1.3]}), dict(mood="calm")),
    ("and got down on one knee.", shot("vet", chars=[C("sam", 360, 1800, 1.0, expr="happy", pose="hold", legs="kneel", look=1), C("me", 790, 1800, 1.0, expr="shock", pose="mouth", look=-1, flip=True)],
                                       props=[dict(kind="ringbox", x=372, y=1745, s=0.9, front=True)],
                                       bgOpts=NOXRAY, cam={"from": [560, 1380, 1.05], "to": [560, 1370, 1.12]}, fx=["shake"]),
     dict(mood="reveal", hi=["knee."], sfx=[{"type": "hit", "at": 0.0, "gain": 0.9}])),
    ("He'd hidden it in her toy box, three weeks ago,", shot("living", props=[dict(kind="toybox", x=540, y=1500, s=1.2, ringbox=True)], cam={"from": [540, 1300, 1.2], "to": [540, 1290, 1.35]}),
     dict(mood="calm", hi=["toy", "box,"])),
    ("waiting for the perfect moment.", shot("living", chars=[C("sam", expr="happy", look=0.3)], cam=face_cam(sam, 1.7)), dict(mood="calm", hi=["perfect"])),
    ("Biscuit found it first.", shot("vet", props=[dict(kind="dog", x=440, y=1190, s=0.85, happy=True)], bgOpts=NOXRAY, cam={"from": [380, 1060, 1.5], "to": [370, 1050, 1.7]}),
     dict(mood="smug", hi=["first."])),
    ("So technically, my dog proposed before he did.", shot("vet", chars=[C("me", 760, 2000, 1.05, expr="cry", look=-1, flip=True)], props=[dict(kind="dog", x=330, y=1190, s=0.8, happy=True)],
                                                           bgOpts=NOXRAY, cam={"from": [560, 1320, 1.0], "to": [560, 1300, 1.08]}), dict(mood="smug", hi=["dog", "proposed"])),
    ("And yes, I said yes.", shot("vet", chars=[C("me", expr="happy", look=0)], bgOpts=NOXRAY, cam=face_cam(me, 1.8)), dict(mood="calm", hi=["yes."])),
]

STORY = {
    "slug": "ring_vet", "engine": "ink", "style": "stick", "title": "The vet pulled a diamond ring out of my dog… and it wasn't mine #shorts",
    "voices": {"n": {"af_heart": 0.5, "af_nicole": 0.5}, "h": {"af_bella": 0.7, "af_sarah": 0.3}}, "speed": {"n": 1.24, "h": 1.2},
    "pitch": {"n": -0.6, "h": 0.8}, "directed": True,
    "brand": {"name": "Do The Do", "handle": "dothado"}, "cast": CAST, "music_style": "cine", "music_seed": 33,
    "captionColor": "#ffe7a3", "accent": "#e86a5a", "lines": [],
}
for text, sh, extra in L:
    extra = dict(extra); extra.setdefault("gap", 0.26 if text.endswith((".", "?")) else 0.14)
    STORY["lines"].append(dict(text=text, shot=sh, **extra))

if __name__ == "__main__":
    build(STORY)
