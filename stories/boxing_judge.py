"""Original story (fiction, written for Do The Do): 'The Envelope at Ringside'. Illustrated verdict Short, third person, sports / a dad who tried to fix his own son's fight."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from sf.build import build  # noqa: E402

CAST = {
    "dale": dict(hair="short", hairColor="#3b2a20", mustache="#3b2a20", eyeColor="#3e2a1e", seed=101),
    "marcus": dict(hair="spiky", hairColor="#1f1612", gloves="#e53935", seed=102),
    "owen": dict(hair="curly", hairColor="#7a4a28", gloves="#3f7fd6", glasses=False, seed=103),
    "mom": dict(hair="bald", hairColor="#5a4636", headscarf="#ee6fa0", earrings=True, seed=104),
    "judge": dict(hair="grey", hairColor="#9a9a9a", stickHair="#a8a8a8", glasses=True, tie=True, outfitColor="#2b2f36", age="old", seed=105),
    "ref": dict(hair="short", hairColor="#222222", tie=True, outfitColor="#222222", seed=106),
}


def C(id, x=540, y=2000, s=1.15, **kw):
    return dict(id=id, x=x, y=y, s=s, **kw)


def face_cam(c, zoom=1.8, drift=0.08, dy=0):
    hy = c["y"] - 610 * c["s"] + dy
    return {"from": [c["x"], hy + 40, zoom], "to": [c["x"], hy + 30, zoom * (1 + drift)]}


def shot(bg, chars=(), props=(), cam=None, **kw):
    return dict(bg=bg, tod="day", chars=list(chars), props=list(props), cam=cam or {"from": [540, 980, 1.0], "to": [540, 960, 1.07]}, **kw)


def chair(x, y, s):
    return [dict(kind="wheelchair", x=x, y=y, s=s), dict(kind="wheelchair", x=x, y=y, s=s, blanket=True, front=True)]


BARE = dict(gloves=None)
dale, marcus, owen, mom, judge = C("dale"), C("marcus"), C("owen"), C("mom"), C("judge")
HIT = {"type": "hit", "at": 0.0, "gain": 0.9}
L = [
    ("A dad paid a boxing judge five hundred dollars,",
     shot("ring", [C("dale", 270, 2000, 1.0, expr="scared", pose="point", look=1), C("judge", 800, 2000, 1.0, expr="shock", look=-1)],
          [dict(kind="money", x=560, y=1510, s=0.75, front=True)], {"from": [540, 1480, 1.12], "to": [540, 1480, 1.24]}), dict(mood="tense", hi=["five", "hundred"])),
    ("to make his own son lose.", shot("ring", [C("marcus", expr="happy", pose="guard")], cam=face_cam(marcus, 1.35, 0.14, 80)), dict(mood="build", hi=["own", "son"], sfx=[HIT])),
    ("Marcus was seventeen, and he'd never lost a fight.",
     shot("ring", [C("marcus", 540, 1900, 1.0, expr="smug", pose="victory")], cam={"from": [540, 1300, 1.0], "to": [540, 1280, 1.12]}), dict(mood="calm", hi=["never"])),
    ("That night he faced a skinny kid named Owen,",
     shot("ring", [C("owen", 540, 1960, 0.85, expr="scared", pose="guard")], cam={"from": [540, 1540, 1.3], "to": [540, 1510, 1.42]}), dict(mood="calm", hi=["owen"])),
    ("who'd never won one.", shot("lockers", props=[dict(kind="hungGloves", x=540, y=960, s=1.05, col="#3f7fd6")], cam={"from": [540, 930, 1.0], "to": [540, 930, 1.12]}), dict(mood="build", hi=["never"])),
    ("But before the fight, Dale met Owen's mom,",
     shot("gymfront", [C("dale", 250, 1950, 0.95, expr="happy", look=1), C("mom", 760, 1990, 0.9, expr="happy", look=-1)], chair(760, 1990, 0.9), {"from": [540, 1560, 1.0], "to": [550, 1560, 1.08]}), dict(mood="calm", hi=["mom"])),
    ("and she told him,", shot("gymfront", [C("mom", 620, 2000, 1.15, expr="sad", look=-1)], chair(620, 2000, 1.15) + [dict(kind="otsHead", x=170, y=1640, s=1.4, front=True)],
                               {"from": [570, 1400, 1.1], "to": [580, 1390, 1.18]}), dict(mood="whisper")),
    ("I've only got a few weeks left. I just want to see him win once.", shot("gymfront", [C("mom", expr="cry", talking=True)], cam=face_cam(mom, 1.75, 0.14)), dict(who="h", hi=["once"])),
    ("So Dale slipped the judge an envelope,",
     shot("plain", props=[dict(kind="envelope", x=540, y=950, s=1.25, skin="#ffffff")], cam={"from": [540, 980, 1.0], "to": [540, 960, 1.14]}), dict(mood="tense", hi=["envelope"])),
    ("and sat down feeling sick.", shot("ring", [C("dale", expr="scared", pose="face")], cam=face_cam(dale, 1.7)), dict(mood="build", hi=["sick"])),
    ("Three rounds later, the referee raised a hand,",
     shot("ring", [C("marcus", 250, 1960, 0.85, expr="angry", pose="punch"), C("owen", 840, 1960, 0.85, expr="angry", pose="guard", flip=True)],
          cam={"from": [540, 1480, 1.05], "to": [540, 1470, 1.16]}), dict(mood="build", sfx=[{"type": "bell", "at": 0.0, "gain": 0.6}])),
    ("and it was Owen's.",
     shot("ring", [C("ref", 590, 1990, 0.9, expr="happy", look=-1), C("owen", 330, 1990, 0.9, expr="shock", pose="raise"), C("marcus", 880, 1990, 0.9, expr="shock", look=-1)],
          cam={"from": [560, 1430, 1.05], "to": [540, 1400, 1.13]}), dict(mood="reveal", hi=["owen's"], sfx=[HIT, {"type": "cheer", "at": 0.1, "gain": 0.8}])),
    ("His mom screamed so loud, she lost her voice.",
     shot("ring", [C("mom", 540, 1950, 1.05, expr="happy", pose="victory", blush=True)], chair(540, 1950, 1.05), {"from": [540, 1430, 1.05], "to": [540, 1400, 1.2]}), dict(mood="calm", hi=["screamed"])),
    ("But Marcus cried all night,", shot("lockers", [C("marcus", expr="cry")], cam=face_cam(marcus, 1.6)), dict(mood="build", hi=["cried"])),
    ("until Dale finally told him why.",
     shot("living", [C("dale", 280, 2020, 1.0, expr="sad", pose="shrug", look=1, talking=True), C("marcus", 830, 2020, 0.95, expr="shock", look=-1, **BARE)], cam={"from": [540, 1500, 1.02], "to": [540, 1480, 1.1]}), dict(mood="tense")),
    ("You paid them to beat me?", shot("living", [C("marcus", expr="angry", talking=True, **BARE)], cam=face_cam(marcus, 2.2, 0.12), fx=["shake"]), dict(who="m", hi=["paid"])),
    ("Next morning, the judge brought the envelope back, still sealed,",
     shot("house", [C("judge", 540, 1960, 1.0, expr="neutral", pose="hold")], [dict(kind="envelope", x=540, y=1770, s=0.42, front=True, skin="#ffffff")], {"from": [540, 1500, 1.1], "to": [540, 1500, 1.25]}), dict(mood="calm", hi=["sealed"])),
    ("and his scorecard.", shot("plain", props=[dict(kind="scorecard", x=540, y=930, s=0.95, rows=[["Marcus", "29"], ["Owen", "28"]])], cam={"from": [540, 980, 1.0], "to": [540, 960, 1.08]}), dict(mood="tense")),
    ("He'd picked Marcus.", shot("plain", props=[dict(kind="scorecard", x=540, y=930, s=0.95, rows=[["Marcus", "29"], ["Owen", "28"]], circle=0)], cam={"from": [540, 930, 1.1], "to": [540, 890, 1.25]}),
     dict(mood="reveal", hi=["marcus"], sfx=[HIT])),
    ("The other two judges gave it to Owen, fair and square.",
     shot("ring", [C("owen", 540, 1980, 1.1, expr="happy", pose="victory", blush=True)], cam={"from": [540, 1320, 1.0], "to": [540, 1290, 1.1]}), dict(mood="calm", hi=["fair", "square"])),
    ("But Marcus still won't speak to his dad.",
     shot("living", [C("dale", 270, 2020, 0.98, expr="sad", look=1), C("marcus", 820, 2020, 0.98, expr="angry", pose="crossed", look=1, **BARE)], cam={"from": [540, 1480, 1.05], "to": [540, 1470, 1.14]}), dict(mood="build", hi=["still"])),
]

STORY = {
    "slug": "boxing_judge", "engine": "ink", "style": "stick", "title": "He paid a judge $500 to make his own son LOSE… #shorts",
    "voices": {"n": {"af_heart": 0.5, "af_nicole": 0.5}, "h": {"af_bella": 0.7, "af_sarah": 0.3}, "m": {"am_michael": 0.6, "am_puck": 0.4}}, "speed": {"n": 1.24, "h": 1.2, "m": 1.2},
    "pitch": {"n": -0.6, "h": 0.8, "m": 0.6}, "directed": True,
    "brand": {"name": "Do The Do", "handle": "dothado"}, "cast": CAST, "music_style": "cine", "music_seed": 41,
    "captionColor": "#ffe7a3", "accent": "#e86a5a", "lines": [],
    "verdict": {"question": "WAS DALE WRONG?", "options": ["😡 YES, HE CHEATED", "❤️ NO, HE WAS KIND", "🤷 BOTH"], "cta": "COMMENT YOUR VERDICT 👇", "dur": 2.4,
                "line": {"who": "n", "text": "So, was Dale wrong?", "mood": "question"}},
}
for text, sh, extra in L:
    extra = dict(extra); extra.setdefault("gap", 0.26 if text.endswith((".", "?")) else 0.14)
    STORY["lines"].append(dict(text=text, shot=sh, **extra))

if __name__ == "__main__":
    build(STORY)
