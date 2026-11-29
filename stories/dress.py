"""Original story (fiction, written for Do The Do): 'The Wedding Dress'. Illustrated verdict Short, first person."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from sf.build import build  # noqa: E402

CAST = {
    "me": dict(skin="#e8b48c", hair="long", hairColor="#5a3522", outfit="hoodie", outfitColor="#3f8f8a", eyeColor="#5a3a1a", seed=61),
    "sis": dict(skin="#f2c6a0", hair="wavy", hairColor="#e3b45a", outfit="blouse", outfitColor="#e58fb0", earrings=True, seed=62),
    "mom": dict(skin="#f0c09c", hair="bob", hairColor="#7a5a48", outfit="blouse", outfitColor="#7d5ba6", earrings=True, glasses=False, seed=63),
    "gran": dict(skin="#f2c8a8", hair="bun", hairColor="#e6e6e6", outfit="shirt", outfitColor="#b5838d", glasses=True, age="old", seed=64),
    "dad": dict(skin="#e0ac7e", hair="short", hairColor="#4a3a30", outfit="shirt", outfitColor="#5f7f9f", mustache=True, seed=65),
}


def C(id, x=540, y=2000, s=1.15, **kw):
    return dict(id=id, x=x, y=y, s=s, **kw)


def face_cam(c, zoom=1.8, drift=0.08, dy=0):
    hy = c["y"] - 610 * c["s"] + dy
    return {"from": [c["x"], hy + 40, zoom], "to": [c["x"], hy + 30, zoom * (1 + drift)]}


def shot(bg, tod="golden", chars=(), props=(), cam=None, **kw):
    return dict(bg=bg, tod=tod, chars=list(chars), props=list(props), cam=cam or {"from": [540, 980, 1.0], "to": [540, 960, 1.07]}, **kw)


me, sis, mom, gran = C("me"), C("sis"), C("mom"), C("gran")
GOWN = dict(outfit="gown", outfitColor="#fbf7ef", hair="bun", veil=True)
L = [
    ("My mom sold my wedding dress...", shot("plain", "dusk", props=[dict(kind="dress", x=540, y=1050, s=1.25)], bgOpts={"wall": "#5b3f6e"},
                                          cam={"from": [540, 900, 1.25], "to": [540, 920, 1.05]}), dict(mood="tense", stress=["sold"])),
    ("to my sister.", shot("church", "golden", [C("sis", expr="smug", look=0.4, **GOWN)], cam=face_cam(sis, 1.6)), dict(mood="reveal", stress=["sister"], hi=["sister."])),
    ("My grandma made that dress by hand.", shot("living", "golden", [C("gran", 360, 2000, 1.05, expr="happy", look=1)], props=[dict(kind="dress", x=820, y=1250, s=0.7)],
                                                 cam={"from": [560, 1250, 1.0], "to": [540, 1240, 1.08]}, lightFrom="left"), dict(mood="calm", stress=["hand"])),
    ("It took her a whole year.", shot("living", "golden", [C("gran", expr="happy", look=0.3)], cam=face_cam(gran, 1.7), lightFrom="left"), dict(mood="calm", stress=["year"])),
    ("She told me, this one is yours.", shot("living", "golden", [C("gran", 320, 2000, 1.0, expr="happy", look=1, talking=True), C("me", 780, 2050, 1.0, expr="happy", look=-1, flip=True)],
                                           cam={"from": [540, 1300, 1.05], "to": [540, 1290, 1.12]}, lightFrom="left"), dict(mood="sad", stress=["yours"])),
    ("Then last month, I open Instagram.", shot("bedroom", "night", [C("me", expr="neutral", pose="phone", look=0.3)], cam={"from": [540, 1350, 1.2], "to": [540, 1330, 1.28]}), dict(mood="calm")),
    ("And there it is.", shot("phone", "night", props=[dict(kind="phoneHand", x=540, y=1000, s=1.3, skin="#e8b48c", hairColor="#e3b45a")],
                              cam={"from": [540, 950, 1.0], "to": [540, 950, 1.18]}), dict(mood="tense")),
    ("My little sister, walking down the aisle.", shot("church", "golden", [C("sis", 540, 1750, 0.7, expr="happy", **GOWN), C("dad", 760, 1760, 0.68, expr="happy", flip=True)],
                                                     cam={"from": [540, 1150, 1.0], "to": [540, 1180, 1.1]}), dict(mood="build", stress=["aisle"])),
    ("In MY dress.", shot("bedroom", "night", [C("me", expr="shock")], cam=face_cam(me, 3.1, 0.12, dy=-5), fx=["shake"]),
     dict(mood="reveal", stress=["MY"], hi=["MY"], flag="dress.", sfx=[{"type": "hit", "at": 0.0, "gain": 0.9}])),
    ("So I text the family group chat.", shot("bedroom", "night", [C("me", expr="angry", pose="phone", look=0.3)], cam={"from": [540, 1350, 1.15], "to": [540, 1340, 1.22]}),
     dict(mood="tense", gap=4.0)),
    ("A hundred dollars.", shot("plain", "dusk", props=[dict(kind="money", x=540, y=1000, s=1.6)], bgOpts={"wall": "#6b4a7a"}, cam={"from": [540, 1000, 1.2], "to": [540, 1000, 1.05]}),
     dict(mood="reveal", stress=["hundred"], hi=["hundred"])),
    ("For a dress my grandma spent a year on.", shot("bedroom", "night", [C("me", expr="cry")], cam=face_cam(me, 1.7)), dict(mood="sad", stress=["year"])),
    ("So I skip Sunday dinner.", shot("dining", "dusk", [C("mom", 300, 1700, 0.75, expr="angry", look=1), C("sis", 560, 1720, 0.75, expr="smug"), C("dad", 820, 1700, 0.75, expr="sad", look=-1, flip=True)],
                                      cam={"from": [540, 1150, 1.0], "to": [540, 1170, 1.08]}), dict(mood="calm", stress=["skip"])),
    ("Now everyone says I'm ruining Christmas,", shot("dining", "dusk", [C("mom", expr="angry", talking=True)], cam=face_cam(mom, 1.6), lightFrom="left"), dict(mood="build", stress=["Christmas"])),
    ("over a piece of cloth.", shot("dining", "dusk", [C("sis", expr="smug", look=-0.4)], cam=face_cam(sis, 1.7)), dict(mood="smug", stress=["cloth"], flag="cloth.")),
    ("Am I wrong for cutting them off", shot("bedroom", "night", [C("me", expr="sad", look=0)], cam=face_cam(me, 1.5)), dict(mood="calm")),
    ("until they apologize?", shot("bedroom", "night", [C("me", expr="neutral", look=0)], cam=face_cam(me, 2.2, 0.06)), dict(mood="question", stress=["apologize"])),
]

STORY = {
    "slug": "dress", "engine": "ink", "style": "stick", "title": "My mom SOLD my wedding dress… to my sister 😳 #shorts",
    "voices": {"n": {"af_heart": 0.5, "af_nicole": 0.5}, "h": {"af_bella": 0.7, "af_sarah": 0.3}}, "speed": {"n": 1.24, "h": 1.2},
    "pitch": {"n": -0.6, "h": 0.8}, "directed": True,
    "brand": {"name": "Do The Do", "handle": "dothado"}, "cast": CAST, "music_style": "cine", "music_seed": 9,
    "captionColor": "#ffe7a3", "accent": "#e86a5a", "lines": [],
    "thread": {"title": "👨‍👩‍👧 Family", "start_line": 9, "end_line": 9, "first": 1.6, "every": 1.0, "hold": 0.8, "msgs": [
        {"from": "me", "text": "Is that GRANDMA'S dress?? 😳"},
        {"from": "them", "name": "Mom", "text": "You weren't using it 🙂", "flag": True},
        {"from": "them", "name": "Sister", "text": "it's just fabric. relax", "flag": True},
    ]},
    "verdict": {"question": "WHO'S WRONG?", "options": ["👩 MOM", "👰 SISTER", "🙋 ME"], "cta": "COMMENT YOUR VERDICT 👇", "dur": 2.8,
                "line": {"who": "n", "text": "You tell me. Who's wrong?", "mood": "question"}},
}
for text, sh, extra in L:
    extra = dict(extra); extra.setdefault("gap", 0.26 if text.endswith((".", "?")) else 0.14)
    STORY["lines"].append(dict(text=text, shot=sh, **extra))

if __name__ == "__main__":
    build(STORY)
