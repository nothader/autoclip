"""Original story (fiction, written for Do The Do): 'The Diary'. Illustrated verdict Short, third person, school & teachers."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from sf.build import build  # noqa: E402

CAST = {
    "hale": dict(skin="#f0c3a0", hair="bob", hairColor="#8a6a50", outfit="blouse", outfitColor="#6d8fb0", glasses=True, earrings=True, seed=71),
    "leo": dict(skin="#d9a27a", hair="spiky", hairColor="#3b2a20", outfit="hoodie", outfitColor="#4a78c2", eyeColor="#3e2a1e", seed=72),
    "mom": dict(skin="#d9a27a", hair="ponytail", hairColor="#3b2a20", outfit="hoodie", outfitColor="#8d7a6a", seed=73),
    "k1": dict(skin="#f2c6a0", hair="curly", hairColor="#e3b45a", outfit="tshirt", outfitColor="#e58fb0", seed=74),
    "k2": dict(skin="#8d5a3b", hair="short", hairColor="#1f1612", outfit="tshirt", outfitColor="#5aa86a", seed=75),
    "k3": dict(skin="#f0c09c", hair="long", hairColor="#7a4a2a", outfit="tshirt", outfitColor="#e0a83a", seed=76),
}


def C(id, x=540, y=2000, s=1.15, **kw):
    return dict(id=id, x=x, y=y, s=s, **kw)


def face_cam(c, zoom=1.8, drift=0.08, dy=0):
    hy = c["y"] - 610 * c["s"] + dy
    return {"from": [c["x"], hy + 40, zoom], "to": [c["x"], hy + 30, zoom * (1 + drift)]}


def shot(bg, tod="day", chars=(), props=(), cam=None, **kw):
    return dict(bg=bg, tod=tod, chars=list(chars), props=list(props), cam=cam or {"from": [540, 980, 1.0], "to": [540, 960, 1.07]}, **kw)


hale, leo, mom = C("hale"), C("leo", s=0.95), C("mom")
KIDS = lambda e: [C("k1", 170, 1900, 0.62, expr=e, look=1), C("k2", 420, 1930, 0.62, expr=e, look=1), C("k3", 690, 1900, 0.62, expr=e, look=-1, flip=True)]
DIARY = dict(kind="diary", front=True)
PAGE = ["Mom says we", "can't tell anyone", "we sleep", "in the car."]
L = [
    ("A teacher read a little boy's diary,", shot("classroom", chars=[C("hale", 540, 2000, 1.15, expr="smug", pose="hold", look=0.2)], props=[dict(DIARY, x=640, y=1640, s=0.34)],
                                                   cam={"from": [540, 1350, 1.3], "to": [540, 1330, 1.42]}), dict(mood="tense", hi=["diary,"])),
    ("out loud, to the whole class.", shot("classroom", chars=KIDS("happy") + [C("hale", 930, 1950, 0.85, expr="smug", pose="hold", look=-1, flip=True)],
                                           props=[dict(DIARY, x=960, y=1680, s=0.24)], cam={"from": [540, 1250, 1.0], "to": [560, 1240, 1.08]}), dict(mood="build")),
    ("It was a Tuesday in Mrs. Hale's fourth grade,", shot("classroom", chars=[C("hale", 860, 1950, 0.9, expr="neutral", pose="point", look=-1, flip=True)],
                                                           cam={"from": [660, 1200, 1.0], "to": [680, 1210, 1.08]}), dict(mood="calm")),
    ("and Leo was writing during math, again.", shot("classroom", chars=[C("leo", 540, 2000, 0.95, expr="sad", pose="hold", look=0.3)], props=[dict(DIARY, x=560, y=1700, s=0.3, rot=0.2)],
                                                     cam={"from": [540, 1500, 1.35], "to": [540, 1490, 1.45]}, bgOpts={"desks": False}), dict(mood="calm", hi=["again."])),
    ("She marched over and took his notebook,", shot("classroom", chars=[C("leo", 330, 2000, 0.9, expr="scared", look=1), C("hale", 770, 2000, 1.15, expr="angry", pose="hold", look=-1, flip=True)],
                                                     props=[dict(DIARY, x=860, y=1620, s=0.3)], cam={"from": [540, 1350, 1.05], "to": [540, 1330, 1.13]}, bgOpts={"desks": False}), dict(mood="tense")),
    ("held it up, and smiled at the room.", shot("classroom", chars=[C("hale", expr="smug", pose="wave", look=0.3)], cam=face_cam(hale, 1.7)), dict(mood="smug")),
    ("Let's see what's more important than fractions.", shot("classroom", chars=[C("hale", 660, 2080, 1.3, expr="smug", look=-1, talking=True)],
                                                            props=[dict(kind="otsHead", x=200, y=1780, s=1.5, front=True)], cam={"from": [600, 1320, 1.15], "to": [610, 1300, 1.22]}),
     dict(who="h", mood="smug", hi=["fractions."])),
    ("The kids laughed.", shot("classroom", chars=KIDS("happy"), cam={"from": [430, 1500, 1.25], "to": [440, 1490, 1.33]}), dict(mood="build")),
    ("Leo went white.", shot("classroom", chars=[C("leo", expr="scared", look=0)], cam=face_cam(leo, 2.4, 0.1), bgOpts={"desks": False}), dict(mood="tense", hi=["white."])),
    ("She flipped to the last page, and read,", shot("plain", props=[dict(kind="diary", x=540, y=1000, s=0.95, open=True, write=True, hand=True)], bgOpts={"wall": "#efe3c8"},
                                                    cam={"from": [540, 1000, 1.0], "to": [540, 990, 1.1]}), dict(mood="tense")),
    ("Mom says we can't tell anyone we sleep in the car.", shot("plain", props=[dict(kind="diary", x=540, y=1000, s=0.95, open=True)], bgOpts={"wall": "#e0d2b4"},
                                                                   cam={"from": [400, 960, 1.35], "to": [420, 950, 1.55]}, fx=["shake"]),
     dict(who="h", mood="reveal", hi=["car."], sfx=[{"type": "hit", "at": 0.0, "gain": 0.9}])),
    ("Nobody laughed after that.", shot("classroom", chars=KIDS("sad"), cam={"from": [430, 1450, 1.15], "to": [440, 1440, 1.22]}), dict(mood="sad", new_take=False)),
    ("Mrs. Hale closed it, and quietly gave it back.", shot("classroom", chars=[C("hale", expr="sad", look=0)], cam=face_cam(hale, 1.8)), dict(mood="sad")),
    ("That night, she found their car behind the grocery store,", shot("street", "night", chars=[C("hale", 860, 2000, 0.9, expr="sad", look=-1, flip=True)],
                                                                      props=[dict(kind="car", x=380, y=1650, s=0.95, col="#8a8f99")], cam={"from": [560, 1350, 1.0], "to": [560, 1340, 1.08]}),
     dict(mood="calm")),
    ("and by Friday, Leo's mom had a room at a shelter,", shot("house", chars=[C("mom", 420, 2000, 1.0, expr="cry", look=1), C("leo", 700, 2000, 0.8, expr="neutral", look=-1, flip=True)],
                                                             cam={"from": [540, 1350, 1.0], "to": [540, 1340, 1.08]}), dict(mood="calm")),
    ("and a job in the school cafeteria.", shot("kitchen", chars=[C("mom", expr="happy", outfit="apron", outfitColor="#f4f1ea", look=0.3)], cam=face_cam(mom, 1.6)), dict(mood="calm", hi=["job"])),
    ("But Leo hasn't spoken to Mrs. Hale since.", shot("classroom", chars=[C("leo", 380, 2000, 0.95, expr="angry", pose="crossed", look=-1, flip=True), C("hale", 820, 2000, 1.1, expr="sad", look=-1, flip=True)],
                                                       cam={"from": [560, 1380, 1.05], "to": [560, 1360, 1.12]}, bgOpts={"desks": False}), dict(mood="build")),
    ("He says she told the whole class his secret.", shot("classroom", chars=[C("leo", expr="angry", pose="crossed", look=0)], cam=face_cam(leo, 1.9), bgOpts={"desks": False}), dict(mood="tense", hi=["secret."])),
    ("His mom says she saved them.", shot("kitchen", chars=[C("mom", expr="cry", outfit="apron", outfitColor="#f4f1ea", look=0)], cam=face_cam(mom, 1.8)), dict(mood="sad", hi=["saved"])),
]

STORY = {
    "slug": "the_diary", "engine": "ink", "style": "stick", "title": "A teacher read his diary to the whole class… then went silent #shorts",
    "voices": {"n": {"af_heart": 0.5, "af_nicole": 0.5}, "h": {"af_bella": 0.7, "af_sarah": 0.3}}, "speed": {"n": 1.24, "h": 1.2},
    "pitch": {"n": -0.6, "h": 0.8}, "directed": True,
    "brand": {"name": "Do The Do", "handle": "dothado"}, "cast": CAST, "music_style": "cine", "music_seed": 14,
    "captionColor": "#ffe7a3", "accent": "#e86a5a", "lines": [],
    "verdict": {"question": "WHO'S WRONG?", "options": ["👩‍🏫 MRS. HALE", "👦 LEO", "🤷 NOBODY"], "cta": "COMMENT YOUR VERDICT 👇", "dur": 2.8,
                "line": {"who": "n", "text": "So who's wrong here?", "mood": "question"}},
}
for text, sh, extra in L:
    extra = dict(extra); extra.setdefault("gap", 0.26 if text.endswith((".", "?")) else 0.14)
    extra.pop("new_take", None)
    STORY["lines"].append(dict(text=text, shot=sh, **extra))

if __name__ == "__main__":
    build(STORY)
