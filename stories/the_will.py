"""Original story (fiction, written for Do The Do): 'The One Dollar Will'. Illustrated cinematic Short."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from sf.build import build  # noqa: E402

CAST = {
    "ben": dict(skin="#e0ac7e", hair="short", hairColor="#3b2a20", outfit="hoodie", outfitColor="#4f7a5a", eyeColor="#3e2a1e", seed=11),
    "carol": dict(skin="#f2c6a0", hair="bob", hairColor="#e0b25a", outfit="blouse", outfitColor="#c0392b", earrings=True, seed=22),
    "rick": dict(skin="#f0bc98", hair="grey", hairColor="#9aa0a6", outfit="suit", outfitColor="#2f3e5c", mustache="#8d8d8d", seed=33),
    "grandpa": dict(skin="#f0c3a0", hair="grey", hairColor="#eeeeee", outfit="shirt", outfitColor="#8d6e4f", beard="#f5f5f5", age="old", glasses=True, seed=44),
    "lawyer": dict(skin="#8d5a3b", hair="short", hairColor="#1f1612", outfit="suit", outfitColor="#22252b", glasses=True, seed=55),
}


def C(id, x=540, y=2000, s=1.15, **kw):
    return dict(id=id, x=x, y=y, s=s, **kw)


def face_cam(c, zoom=1.8, drift=0.08, dy=0):   # camera on a character's face
    hy = c["y"] - 610 * c["s"] + dy
    return {"from": [c["x"], hy + 40, zoom], "to": [c["x"], hy + 30, zoom * (1 + drift)]}


def shot(bg, tod="golden", chars=(), props=(), cam=None, **kw):
    return dict(bg=bg, tod=tod, chars=list(chars), props=list(props), cam=cam or {"from": [540, 980, 1.0], "to": [540, 960, 1.07]}, **kw)


ben, carol, rick, law = C("ben"), C("carol"), C("rick", expr="smug"), C("lawyer", expr="neutral")
LINES = [
    # hook: open mid-scene, no title card
    ("At the reading of the will,", shot("lawoffice", "dusk", [C("lawyer", 540, 1700, 0.8), C("carol", 230, 2100, 0.95, expr="smug", look=1), C("rick", 860, 2100, 0.95, expr="smug", look=-1, flip=True)],
                                          cam={"from": [540, 1150, 1.0], "to": [540, 1200, 1.1]})),
    ("the whole family is smiling.", shot("lawoffice", "dusk", [C("carol", 330, 2000, 1.0, expr="happy", look=1), C("rick", 780, 2050, 1.0, expr="smug", look=-1, flip=True)],
                                           cam={"from": [560, 1250, 1.05], "to": [520, 1230, 1.12]}, lightFrom="left")),
    ("Except Ben.", shot("lawoffice", "dusk", [C("ben", expr="sad", look=-0.6)], cam=face_cam(ben, 1.7))),
    ("He's the only one who visited Grandpa.", shot("living", "golden", [C("grandpa", 330, 2000, 1.0, expr="happy", look=1), C("ben", 790, 2000, 1.0, expr="happy", look=-1, flip=True)],
                                                     cam={"from": [540, 1300, 1.02], "to": [540, 1280, 1.1]}, lightFrom="left")),
    ("Every Sunday. For six years.", shot("plain", "golden", props=[dict(kind="clock", x=540, y=900, s=1.6, hour=2)], bgOpts={"wall": "#e9b872"},
                                          cam={"from": [540, 900, 1.0], "to": [540, 900, 1.15]})),
    ("The lawyer opens the envelope.", shot("lawoffice", "dusk", props=[dict(kind="envelope", x=540, y=1150, s=1.3, front=True, skin="#8d5a3b")],
                                            cam={"from": [540, 1100, 1.0], "to": [540, 1090, 1.12]})),
    ("The house goes to Carol.", shot("lawoffice", "dusk", [C("carol", expr="happy", look=0.5)], cam=face_cam(carol, 1.55), lightFrom="left")),
    ("The car, to Rick.", shot("lawoffice", "dusk", [C("rick", expr="smug", look=-0.5, flip=True)], cam=face_cam(rick, 1.55))),
    ("And Ben...", shot("lawoffice", "dusk", [C("ben", expr="neutral", look=0)], cam=face_cam(ben, 3.2, 0.1, dy=-5))),
    ("gets one dollar.", shot("plain", "dusk", props=[dict(kind="bill", x=540, y=1000, s=1.2, skin="#e0ac7e")], bgOpts={"wall": "#6b4a7a"},
                              cam={"from": [540, 1000, 1.25], "to": [540, 1000, 1.05]}), {"hi": ["dollar."], "sfx": [{"type": "hit", "at": 0.1, "gain": 0.8}]}),
    ("Carol laughs.", shot("lawoffice", "dusk", [C("carol", expr="happy", talking=True)], cam=face_cam(carol, 1.4), fx=[])),
    ("Guess you visited for nothing.", shot("lawoffice", "dusk", [C("carol", 660, 2080, 1.3, expr="smug", look=-1, talking=True)],
                                            props=[dict(kind="otsHead", x=200, y=1780, s=1.5, front=True, hair="#3b2a20", col="#4f7a5a")],
                                            cam={"from": [580, 1320, 1.15], "to": [600, 1300, 1.22]}, lightFrom="left"), {"who": "h"}),
    ("Ben doesn't say a word.", shot("lawoffice", "dusk", [C("ben", expr="neutral", look=-0.3)], cam=face_cam(ben, 1.5))),
    ("He just turns the dollar over.", shot("plain", "dusk", props=[dict(kind="bill", x=540, y=1000, s=1.2, back=True, text="", skin="#e0ac7e", rot=0.08)], bgOpts={"wall": "#5a3f6a"},
                                            cam={"from": [540, 1000, 1.05], "to": [540, 1000, 1.18]})),
    ("On the back, in Grandpa's handwriting,", shot("plain", "dusk", props=[dict(kind="bill", x=540, y=1000, s=1.2, back=True, text="Box 1147", skin="#e0ac7e", rot=0.08)], bgOpts={"wall": "#5a3f6a"},
                                                    cam={"from": [540, 1000, 1.3], "to": [540, 1000, 1.5]})),
    ("a bank box number.", shot("vault", "day", cam={"from": [540, 800, 1.0], "to": [540, 760, 1.1]})),
    ("Inside? The real will.", shot("vault", "day", bgOpts={"open": True}, props=[dict(kind="envelope", x=550, y=1200, s=1.0, open=True, front=True, skin="#e0ac7e")],
                                    cam={"from": [540, 1150, 1.1], "to": [540, 1130, 1.25]})),
    ("Signed one week later.", shot("plain", "golden", props=[dict(kind="envelope", x=540, y=1100, s=1.4, open=True, front=True, skin="#e0ac7e", rot=0.05)], bgOpts={"wall": "#e9b872"},
                                    cam={"from": [540, 800, 1.4], "to": [540, 820, 1.55]}), {"hi": ["later."]}),
    ("The house. The car. Everything.", shot("house", "golden", cam={"from": [540, 900, 1.0], "to": [540, 920, 1.12]})),
    ("And one last line.", shot("lawoffice", "night", [C("ben", expr="smug", look=0)], cam=face_cam(ben, 1.6), lightFrom="left")),
    ("Carol gets one dollar.", shot("lawoffice", "night", [C("carol", expr="shock")], cam=face_cam(carol, 1.9, 0.12), fx=["shake"]),
     {"hi": ["dollar."], "sfx": [{"type": "hit", "at": 0.0, "gain": 1.0}]}),
]

DIRECTION = {   # acting notes: mood + words to land on
    "At the reading of the will,": dict(mood="tense"),
    "the whole family is smiling.": dict(mood="calm", stress=["smiling"]),
    "Except Ben.": dict(mood="reveal", stress=["Ben"]),
    "He's the only one who visited Grandpa.": dict(mood="sad", stress=["only"]),
    "Every Sunday. For six years.": dict(mood="calm", stress=["six"]),
    "The lawyer opens the envelope.": dict(mood="tense"),
    "The house goes to Carol.": dict(mood="build", stress=["house"]),
    "The car, to Rick.": dict(mood="build", stress=["car"]),
    "And Ben...": dict(mood="tense"),
    "gets one dollar.": dict(mood="reveal", stress=["one"]),
    "Carol laughs.": dict(mood="smug"),
    "Guess you visited for nothing.": dict(mood="smug", stress=["nothing"]),
    "Ben doesn't say a word.": dict(mood="calm"),
    "He just turns the dollar over.": dict(mood="tense", stress=["over"]),
    "On the back, in Grandpa's handwriting,": dict(mood="build"),
    "a bank box number.": dict(mood="excited", stress=["box"]),
    "Inside? The real will.": dict(mood="reveal", stress=["real"]),
    "Signed one week later.": dict(mood="build", stress=["later"]),
    "The house. The car. Everything.": dict(mood="excited", stress=["Everything"]),
    "And one last line.": dict(mood="whisper"),
    "Carol gets one dollar.": dict(mood="reveal", stress=["Carol"]),
}

STORY = {
    "slug": "the_will", "engine": "ink", "style": "stick", "title": "Grandpa left him ONE dollar… then he flipped it over 😳 #shorts",
    "voices": {"n": {"af_heart": 0.5, "af_nicole": 0.5}, "h": {"af_bella": 0.7, "af_sarah": 0.3}}, "speed": {"n": 1.24, "h": 1.2},
    "pitch": {"n": -0.6, "h": 0.8}, "directed": True,
    "brand": {"name": "Do The Do", "handle": "dothado"}, "cast": CAST, "music_style": "cine", "music_seed": 7,
    "captionColor": "#ffe7a3", "accent": "#e86a5a", "host": "CAROL",
    "lines": [],
}
for item in LINES:
    text, sh = item[0], item[1]
    extra = item[2] if len(item) > 2 else {}
    STORY["lines"].append(dict(text=text, shot=sh, gap=0.26 if text.endswith((".", "?")) else 0.14, **DIRECTION.get(text, {}), **extra))

if __name__ == "__main__":
    build(STORY)
