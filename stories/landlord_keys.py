"""Original story (fiction, written for Do The Do): 'The Spare Key'. Illustrated verdict Short, third person, landlords & tenants."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from sf.build import build  # noqa: E402

CAST = {
    "maya": dict(skin="#c68a5c", hair="curly", hairColor="#2b1c13", outfit="hoodie", outfitColor="#5b7fa6", earrings=True, seed=91),
    "maya_t": dict(skin="#c68a5c", hair="bun", hairColor="#2b1c13", outfit="tshirt", outfitColor="#f4f1ea", seed=91),
    "pike": dict(skin="#f0bc98", hair="grey", hairColor="#9aa0a6", outfit="shirt", outfitColor="#8d6e4f", mustache="#8d8d8d", seed=92),
    "ruth": dict(skin="#f2c8a8", hair="bun", hairColor="#e6e6e6", outfit="blouse", outfitColor="#b5838d", glasses=True, age="old", seed=93),
    "mom": dict(skin="#b97a52", hair="bob", hairColor="#3a2a20", outfit="blouse", outfitColor="#7d5ba6", earrings=True, seed=94),
}


def C(id, x=540, y=2000, s=1.15, **kw):
    return dict(id=id, x=x, y=y, s=s, **kw)


def face_cam(c, zoom=1.8, drift=0.08, dy=0):
    hy = c["y"] - 610 * c["s"] + dy
    return {"from": [c["x"], hy + 40, zoom], "to": [c["x"], hy + 30, zoom * (1 + drift)]}


def shot(bg, tod="day", chars=(), props=(), cam=None, **kw):
    return dict(bg=bg, tod=tod, chars=list(chars), props=list(props), cam=cam or {"from": [540, 980, 1.0], "to": [540, 960, 1.07]}, **kw)


maya, mayat, pike, ruth, mom = C("maya"), C("maya_t"), C("pike"), C("ruth"), C("mom")
L = [
    ("Maya's landlord let himself into her apartment,",
     shot("hallway", chars=[C("pike", 540, 1900, 0.95, expr="smug", pose="hold", look=0.3)], props=[dict(kind="keys", n=5, x=470, y=1760, s=0.2, front=True)],
          bgOpts={"door": "open"}, cam={"from": [540, 1250, 1.05], "to": [540, 1260, 1.15]}), dict(mood="tense", hi=["landlord"])),
    ("while she was still in the shower.", shot("bathroom", chars=[C("maya_t", 640, 1950, 1.1, expr="shock", look=1)], props=[],
                                                 cam={"from": [600, 1300, 1.25], "to": [600, 1290, 1.35]}, fx=["shake"]),
     dict(mood="tense", hi=["shower."], sfx=[{"type": "hit", "at": 0.05, "gain": 0.8}])),
    ("She stepped out. And there he was.", shot("kitchen", chars=[C("maya_t", 280, 2050, 1.0, expr="scared", look=1), C("pike", 800, 2050, 1.0, expr="neutral", look=-1, flip=True)],
                                                 cam={"from": [540, 1380, 1.0], "to": [540, 1360, 1.09]}), dict(mood="build")),
    ("Mr. Pike, standing in her kitchen.", shot("kitchen", chars=[C("pike", expr="smug", pose="hips", look=0)], cam=face_cam(pike, 1.7)), dict(mood="build", hi=["kitchen."])),
    ("Relax. Just checking the smoke alarm.",
     shot("kitchen", chars=[C("pike", 660, 2080, 1.3, expr="smug", look=-1, flip=True, talking=True)],
          props=[dict(kind="otsHead", x=200, y=1780, s=1.5, front=True)], cam={"from": [600, 1320, 1.15], "to": [610, 1300, 1.22]}),
     dict(who="m", mood="smug", hi=["smoke"])),
    ("The smoke alarm was fine.", shot("plain", props=[dict(kind="smokealarm", x=540, y=1000, s=1.0)], bgOpts={"wall": "#e8e2d4"},
                                       cam={"from": [540, 960, 1.0], "to": [540, 960, 1.12]}), dict(mood="calm", hi=["fine."])),
    ("And it was the third time that month.", shot("plain", props=[dict(kind="calendar", x=540, y=1000, s=1.0, month="MARCH", marks=[4, 11, 19])], bgOpts={"wall": "#e9d7a8"},
                                                    cam={"from": [540, 1000, 1.0], "to": [540, 990, 1.12]}), dict(mood="build", hi=["third"])),
    ("So that Saturday, Maya changed the locks.", shot("hallway", chars=[C("maya", 540, 2000, 1.05, expr="angry", pose="fist", look=0.2)],
                                                       cam={"from": [540, 1300, 1.05], "to": [540, 1290, 1.14]}), dict(mood="build", hi=["locks."])),
    ("Forty bucks. One shiny key, just for her.", shot("plain", props=[dict(kind="keys", n=1, shiny=True, x=540, y=1050, s=1.25)], bgOpts={"wall": "#cfe0ea"},
                                                            cam={"from": [540, 1000, 1.0], "to": [540, 990, 1.14]}), dict(mood="smug", hi=["shiny"])),
    ("On Monday, there was a note taped to her door.", shot("hallway", bgOpts={"note": True}, cam={"from": [540, 900, 1.25], "to": [540, 760, 1.6]}), dict(mood="tense")),
    ("Changing the locks breaks your lease.", shot("plain", props=[dict(kind="note", x=540, y=1000, s=0.95, lines=["Changing the", "locks BREAKS", "your lease.", "", "- Pike"], hand=False)],
                                                   bgOpts={"wall": "#8b5a3c"}, cam={"from": [540, 950, 1.0], "to": [540, 940, 1.12]}),
     dict(who="m", mood="angry", hi=["breaks"])),
    ("Give me a key, or you're out in thirty days.", shot("plain", props=[dict(kind="note", x=540, y=1000, s=0.95, lines=["Give me a key", "or you're OUT", "", "!30 DAYS", ""], hand=False)],
                                                          bgOpts={"wall": "#7a4a30"}, cam={"from": [540, 1000, 1.5], "to": [540, 1000, 1.7]}, fx=["shake"]),
     dict(who="m", mood="angry", hi=["thirty"], sfx=[{"type": "hit", "at": 0.0, "gain": 0.8}])),
    ("Maya didn't give him a key.", shot("hallway", chars=[C("maya", expr="smug", pose="crossed", look=0)], cam=face_cam(maya, 1.6)), dict(mood="calm", new_take=True)),
    ("Instead, she knocked on every door.", shot("hallway", chars=[C("maya", 380, 2050, 0.95, expr="neutral", pose="fist", look=1)],
                                                                 bgOpts={"nums": ["2A", "2C", "2B"]}, cam={"from": [500, 1250, 1.0], "to": [540, 1240, 1.08]}), dict(mood="build")),
    ("The old lady in 2B went pale.", shot("hallway", chars=[C("ruth", expr="scared", look=-0.3)], cam=face_cam(ruth, 1.7)), dict(mood="tense")),
    ("He came in while I was asleep.", shot("hallway", chars=[C("ruth", 660, 2080, 1.3, expr="cry", look=-1, flip=True, talking=True)],
                                            props=[dict(kind="otsHead", x=200, y=1780, s=1.5, front=True)], cam={"from": [600, 1320, 1.15], "to": [610, 1300, 1.22]}),
     dict(who="h", mood="sad", hi=["asleep."])),
    ("By Friday, six tenants had changed their locks.", shot("plain", props=[dict(kind="keys", n=6, x=540, y=1050, s=1.1)], bgOpts={"wall": "#6b4a7a"},
                                                             cam={"from": [540, 1000, 1.3], "to": [540, 1000, 1.08]}),
     dict(mood="reveal", hi=["six"], sfx=[{"type": "hit", "at": 0.05, "gain": 0.9}], new_take=True)),
    ("Now Mr. Pike is evicting Maya,", shot("hallway", chars=[C("pike", expr="angry", pose="point", look=0.3)], cam=face_cam(pike, 1.5)), dict(mood="angry", hi=["evicting"])),
    ("for turning his whole building against him.", shot("hallway", chars=[C("pike", 300, 2050, 1.0, expr="angry", pose="point", look=1), C("maya", 800, 2050, 1.0, expr="sad", look=-1, flip=True)],
                                                          cam={"from": [540, 1380, 1.0], "to": [540, 1360, 1.09]}), dict(mood="build")),
    ("Even her mom says, just give him the key.", shot("living", "golden", chars=[C("mom", expr="disgust", pose="shrug", look=0.2, talking=True)], cam=face_cam(mom, 1.5)),
     dict(mood="sad", hi=["key,"])),
    ("So, was Maya wrong?", shot("living", "golden", chars=[C("maya", expr="sad", look=0)], cam=face_cam(maya, 2.0, 0.08)), dict(mood="question", hi=["wrong?"])),
]

STORY = {
    "slug": "landlord_keys", "engine": "ink", "style": "stick", "title": "Her landlord walked in while she was in the shower… so she changed the locks #shorts",
    "voices": {"n": {"af_heart": 0.5, "af_nicole": 0.5}, "m": {"am_michael": 0.6, "am_onyx": 0.4}, "h": {"af_bella": 0.7, "af_sarah": 0.3}},
    "speed": {"n": 1.24, "m": 1.2, "h": 1.2}, "pitch": {"n": -0.6, "m": 0.0, "h": 0.8}, "directed": True,
    "brand": {"name": "Do The Do", "handle": "dothado"}, "cast": CAST, "music_style": "cine", "music_seed": 33,
    "captionColor": "#ffe7a3", "accent": "#e86a5a", "lines": [],
    "verdict": {"question": "WHO'S WRONG?", "options": ["🔑 MAYA", "🏠 MR. PIKE", "👩 HER MOM"], "cta": "COMMENT YOUR VERDICT 👇", "dur": 2.8,
                "line": {"who": "n", "text": "You be the judge.", "mood": "question"}},
}
for text, sh, extra in L:
    extra = dict(extra); extra.setdefault("gap", 0.26 if text.endswith((".", "?")) else 0.14)
    STORY["lines"].append(dict(text=text, shot=sh, **extra))

if __name__ == "__main__":
    build(STORY)
