"""Original story (fiction, written for Do The Do): 'The Oak Tree'. Stick-style verdict Short, third person. Neighbours / revenge."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from sf.build import build  # noqa: E402

CAST = {
    "maya": dict(hair="ponytail", hairColor="#3a2418", seed=81),
    "greg": dict(hair="bald", hairColor="#3a2a20", mustache=True, seed=82),
    "dad": dict(hair="short", hairColor="#4a3a30", beard=True, seed=83),
    "nb1": dict(hair="curly", hairColor="#1d1512", earrings=True, seed=84),
    "nb2": dict(hair="grey", hairColor="#cfcfcf", glasses=True, age="old", seed=85),
}


def C(id, x=540, y=2000, s=1.15, **kw):
    return dict(id=id, x=x, y=y, s=s, **kw)


def face_cam(c, zoom=1.8, drift=0.08, dy=0):
    hy = c["y"] - 610 * c["s"] + dy
    return {"from": [c["x"], hy + 40, zoom], "to": [c["x"], hy + 30, zoom * (1 + drift)]}


def shot(bg, tod="day", chars=(), props=(), cam=None, **kw):
    return dict(bg=bg, tod=tod, chars=list(chars), props=list(props), cam=cam or {"from": [540, 980, 1.0], "to": [540, 960, 1.07]}, **kw)


maya, greg = C("maya"), C("greg")
NOTE = dict(kind="note", x=540, y=1000, s=1.0, lines=["Your leaves keep", "clogging my pool.", "Tree service:", "$1,200", "Pay by Friday. -G"])
STUMP = {"tree": "stump"}

L = [
    ("Her neighbor cut down her eighty-year-old oak tree,", shot("backyard", bgOpts={"tree": "oak", "treeX": 540, "treeS": 1.0},
                                                               cam={"from": [540, 820, 0.95], "to": [540, 850, 1.05]}, fx=["shake"]),
     dict(mood="tense", hi=["oak", "tree,"], sfx=[{"type": "hit", "at": 0.0, "gain": 0.7}])),
    ("while she was on vacation.", shot("backyard", bgOpts={"tree": "stump", "treeX": 540}, cam={"from": [540, 1120, 1.5], "to": [540, 1130, 1.65]}),
     dict(mood="build", hi=["vacation."])),
    ("Maya came home to a stump,", shot("backyard", chars=[C("maya", 760, 2000, 1.05, expr="shock", look=-1, flip=True)], bgOpts={"tree": "stump", "treeX": 300},
                                        cam={"from": [540, 1300, 1.0], "to": [540, 1290, 1.08]}), dict(mood="calm", hi=["stump,"])),
    ("and a note taped to her door.", shot("house", chars=[C("maya", 540, 2000, 1.0, expr="neutral", look=0.5)], props=[dict(kind="note", x=540, y=1080, s=0.18, hand=False, lines=["", "", "$1,200"])],
                                           cam={"from": [540, 1200, 1.2], "to": [540, 1180, 1.35]}), dict(mood="calm")),
    ("Your leaves keep clogging my pool.", shot("plain", props=[NOTE], bgOpts={"wall": "#f3e2c0"}, cam={"from": [540, 860, 1.5], "to": [540, 860, 1.62]}),
     dict(who="g", mood="smug")),
    ("Tree service, twelve hundred dollars.", shot("plain", props=[NOTE], bgOpts={"wall": "#f3e2c0"}, cam={"from": [540, 1140, 1.7], "to": [540, 1140, 1.9]}),
     dict(who="g", mood="smug", hi=["twelve", "hundred"])),
    ("Pay by Friday.", shot("pool", chars=[C("greg", 330, 2100, 1.0, expr="smug", look=0.6)], bgOpts={"leaves": True}, cam={"from": [500, 1380, 1.2], "to": [480, 1360, 1.3]}),
     dict(who="g", mood="smug")),
    ("Her dad planted that tree the year she was born.", shot("backyard", chars=[C("dad", 380, 2000, 1.0, expr="happy", look=1), C("maya", 640, 2050, 0.55, expr="happy", look=-1, flip=True)],
                                                             bgOpts={"tree": "oak", "treeX": 820, "treeS": 0.9}, cam={"from": [560, 1280, 1.0], "to": [540, 1270, 1.07]}),
     dict(mood="sad", hi=["dad"])),
    ("So she marched next door,", shot("street", chars=[C("maya", expr="angry", pose="fist")], cam={"from": [540, 1350, 1.05], "to": [540, 1330, 1.15]}), dict(mood="build")),
    ("and Greg just smiled.", shot("house", chars=[C("greg", expr="smug", pose="crossed")], bgOpts={"house": "#dfd3c0"}, cam=face_cam(greg, 1.6)), dict(mood="smug", hi=["smiled."])),
    ("It was leaning onto my side, sweetheart.", shot("house", chars=[C("greg", expr="smug", talking=True, pose="shrug")], bgOpts={"house": "#dfd3c0"}, cam=face_cam(greg, 2.0)),
     dict(who="g", mood="smug", hi=["my", "side,"])),
    ("Maya didn't pay a cent.", shot("living", chars=[C("maya", expr="angry", look=0)], cam=face_cam(maya, 1.8)), dict(mood="calm", hi=["cent."])),
    ("Instead, that Saturday, a truck pulled up,", shot("street", props=[dict(kind="truck", x=560, y=1560, s=1.0)], cam={"from": [540, 1250, 1.0], "to": [540, 1250, 1.1]}),
     dict(mood="tense")),
    ("with twelve brand-new trees.", shot("street", props=[dict(kind="truck", x=640, y=1560, s=1.4)], cam={"from": [400, 1250, 1.5], "to": [400, 1250, 1.7]}),
     dict(mood="build", hi=["twelve"])),
    ("She planted every single one, right along his fence.", shot("backyard", chars=[C("maya", 380, 2050, 0.9, expr="smug", look=1)], bgOpts={"tree": "row"},
                                                                cam={"from": [520, 1400, 1.2], "to": [500, 1390, 1.3]}), dict(mood="smug", hi=["fence."])),
    ("The fastest-growing kind there is.", shot("backyard", chars=[C("maya", expr="smug", look=0.4)], bgOpts={"tree": "row"}, cam=face_cam(maya, 1.9)), dict(mood="smug")),
    ("In two years,", shot("backyard", bgOpts={"tree": "grown", "neighbor": False}, cam={"from": [540, 900, 1.0], "to": [540, 880, 1.1]}), dict(mood="reveal")),
    ("his pool will never see the sun again.", shot("pool", chars=[C("greg", 330, 2100, 1.0, expr="shock", look=0.6)], bgOpts={"shade": True}, cam={"from": [480, 1300, 1.25], "to": [420, 1280, 1.45]}, fx=["shake"]),
     dict(mood="smug", hi=["sun"], sfx=[{"type": "hit", "at": 0.0, "gain": 0.9}])),
    ("Now Greg is telling the whole street", shot("street", chars=[C("greg", 300, 2000, 0.95, expr="angry", talking=True, pose="point", look=1), C("nb1", 620, 1950, 0.8, expr="neutral", look=-1, flip=True), C("nb2", 860, 1950, 0.8, expr="disgust", look=-1, flip=True)],
                                              cam={"from": [560, 1300, 1.0], "to": [540, 1290, 1.08]}), dict(mood="build")),
    ("that SHE is the petty one.", shot("street", chars=[C("greg", expr="angry", talking=True, pose="point")], cam=face_cam(greg, 1.9, 0.1)), dict(mood="question", hi=["SHE"])),
]

STORY = {
    "slug": "oak_tree", "engine": "ink", "style": "stick", "title": "He cut down her 80-year-old tree… so she planted TWELVE #shorts",
    "voices": {"n": {"af_heart": 0.5, "af_nicole": 0.5}, "g": {"am_michael": 0.6, "am_onyx": 0.4}}, "speed": {"n": 1.24, "g": 1.2},
    "pitch": {"n": -0.6, "g": 0.0}, "directed": True,
    "brand": {"name": "Do The Do", "handle": "dothado"}, "cast": CAST, "music_style": "cine", "music_seed": 21,
    "captionColor": "#ffe7a3", "accent": "#e86a5a", "lines": [],
    "verdict": {"question": "WHO'S WRONG?", "options": ["🪓 GREG", "🌳 MAYA", "🤝 BOTH"], "cta": "COMMENT YOUR VERDICT 👇", "dur": 2.8,
                "line": {"who": "n", "text": "So who's wrong here?", "mood": "question"}},
}
for text, sh, extra in L:
    extra = dict(extra); extra.setdefault("gap", 0.26 if text.endswith((".", "?")) else 0.14)
    STORY["lines"].append(dict(text=text, shot=sh, **extra))

if __name__ == "__main__":
    build(STORY)
