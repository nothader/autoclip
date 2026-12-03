"""Original story (fiction, written for Do The Do): 'The Saga' — 'The Recipe'. One long story in chapters, landscape long-form, stick style.
Small-town bakery: the owner's nephew takes over while he's in hospital, frames the baker for theft to get the secret recipe."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from sf.build import build  # noqa: E402

CAST = {
    "rosie": dict(skin="#e8b48c", hair="ponytail", hairColor="#5a3522", outfit="apron", outfitColor="#3f8f8a", seed=201),
    "walt": dict(skin="#f0c3a0", hair="grey", hairColor="#eeeeee", outfit="apron", outfitColor="#8d6e4f", mustache="#f5f5f5", age="old", glasses=True, seed=202),
    "derek": dict(skin="#f0bc98", hair="short", hairColor="#3b2a20", outfit="suit", outfitColor="#2f3e5c", seed=203),
    "june": dict(skin="#c68a5c", hair="bun", hairColor="#d8d8d8", outfit="blouse", outfitColor="#b5838d", glasses=True, earrings=True, seed=204),
    "ruiz": dict(skin="#b97a4f", hair="ponytail", hairColor="#1d1412", outfit="shirt", outfitColor="#2b3a55", hat="cap", hatColor="#22252b", seed=205),
    "kessler": dict(skin="#e0ac7e", hair="bald", hairColor="#8a6a50", outfit="suit", outfitColor="#4a4a52", beard="#6b5b4b", seed=206),
    "c1": dict(skin="#f2c6a0", hair="curly", hairColor="#b8442c", outfit="hoodie", outfitColor="#6c8ebf", seed=207),
    "c2": dict(skin="#8d5a3b", hair="short", hairColor="#1f1612", outfit="shirt", outfitColor="#6f8f4f", hat="cap", hatColor="#e86a5a", seed=208),
    "c3": dict(skin="#ffd9bf", hair="bob", hairColor="#3a2418", outfit="blouse", outfitColor="#d64f8a", seed=209),
}

Y, S0 = 1650, 0.8


def C(id, x=540, y=Y, s=S0, **kw):
    return dict(id=id, x=x, y=y, s=s, **kw)


def _clamp(cam):   # keep the wide frame inside the painted world (no black edges in 16:9)
    out = {}
    for k in ("from", "to"):
        x, y, z = cam[k]; z = max(z, 1.06); hw = 750 / z
        lo, hi = (hw - 335 + 12) / 0.75, (1165 - hw - 12) / 0.75
        out[k] = [round(min(max(x, lo), hi), 1), y, round(z, 3)]
    return out


def shot(bg, tod="day", chars=(), props=(), cam=None, **kw):
    return dict(bg=bg, tod=tod, chars=list(chars), props=list(props), cam=_clamp(cam or {"from": [540, 1200, 1.06], "to": [540, 1190, 1.12]}), **kw)


def _hy(chars):
    return sum(c["y"] - 745 * c["s"] for c in chars) / len(chars)


def W(bg, chars=(), props=(), cy=1200, tod="day", **kw):   # wide
    if chars:
        cy = _hy(chars) + 110
    return shot(bg, tod, chars, props, {"from": [540, cy, 1.06], "to": [540, cy - 10, 1.13]}, **kw)


def M(bg, chars=(), props=(), cx=540, z=1.4, tod="day", **kw):   # medium
    cy = _hy(chars) + 90
    return shot(bg, tod, chars, props, {"from": [cx - 20, cy, z], "to": [cx + 20, cy - 10, z * 1.08]}, **kw)


def F(bg, c, z=1.8, side=110, drift=0.08, tod="day", **kw):   # face close-up, face off-centre
    hy = c["y"] - 745 * c["s"] + max(0, z - 1.9) * 120; z = z * 0.8
    return shot(bg, tod, [c], kw.pop("props", []), {"from": [c["x"] + side, hy + 50, z], "to": [c["x"] + side * 0.9, hy + 40, z * (1 + drift)]}, **kw)


def I(prop, wall="#5b3f6e", z=1.12, y=1000, push=0.12, **kw):   # insert shot of an object
    p = dict(prop); p.setdefault("x", 540); p.setdefault("y", y)
    return shot("plain", kw.pop("tod", "dusk"), [], [p], {"from": [540, y, z], "to": [540, y, z * (1 + push)]}, bgOpts={"wall": wall}, **kw)


HIT = {"sfx": [{"type": "hit", "at": 0.0, "gain": 0.9}]}
CTR = dict(kind="counter", front=True, x=540, y=1390, rx=-640)              # staff behind the display case
CTR_OPEN = dict(CTR, open=True)
BED = dict(kind="bedfront", front=True, x=540, y=1400)
WALT_BED = dict(id="walt", x=540, y=1600, s=0.8)
ROLLS = dict(kind="rolls", s=0.95)
CH = lambda n, title: dict(new_take=True, case={"num": n, "title": title, "kicker": f"CHAPTER {n}", "dur": 3.6})
LINE = [C("c1", 300, 1700, 0.72, expr="neutral", look=1), C("c2", 520, 1690, 0.74, expr="neutral", look=1), C("c3", 740, 1700, 0.72, expr="neutral", look=1)]


def crowd(expr="neutral", look=1):
    return [dict(c, expr=expr, look=look) for c in LINE]


L = [
    # ───────── cold open ─────────
    ("The cop walked in at nine fifteen,", W("bakery", [C("ruiz", 1000, 1660, 0.78, expr="neutral", look=-1, flip=True)] + crowd("neutral", 0.6)), dict(mood="tense")),
    ("on the busiest Saturday before Christmas,", W("bakery", crowd("happy", 1), cy=1200)),
    ("with a line of customers out the door.", M("bakery", crowd("neutral", -0.5), cx=520, z=1.3)),
    ("And my boss pointed straight at me.", M("bakery", [C("derek", 420, expr="angry", pose="point"), C("rosie", 820, expr="shock", look=-1, flip=True)], [CTR], cx=600, z=1.3)),
    ("That's her. She's been stealing from the register.", F("bakery", C("derek", 500, expr="angry", pose="point", talking=True), 1.8, 120), dict(who="m", label="DEREK", flag="stealing")),
    ("The whole bakery went silent.", W("bakery", crowd("shock", 1)), dict(**HIT)),
    ("June dropped a whole tray of cinnamon rolls.", I(dict(ROLLS, rot=0.35), "#e9b872", 1.1, 1000, 0.12, tod="day", fx=["shake"])),
    ("And the one man who could have stood up for me,", W("hospital", [WALT_BED], [BED])),
    ("was lying in a hospital bed, three miles away,", F("hospital", dict(WALT_BED, expr="sad", look=0.3), 1.7, 120, props=[BED])),
    ("with no idea what his nephew was doing to us.", F("bakery", C("derek", 520, expr="smug", look=0.4), 1.9, -120)),
    ("So to understand how I ended up in the back of a police car,", M("street", [C("rosie", 460, expr="sad", look=0.4)], [dict(kind="car", x=820, y=1700, s=0.8, col="#2b3a55")], cx=600)),
    ("let me go back.", F("street", C("rosie", 460, expr="sad", look=0), 2.0, 0), dict(mood="calm")),

    # ───────── chapter 1 · Hartley's ─────────
    ("I was eighteen when I walked into Hartley's Bakery,", W("bakery", [C("rosie", 760, expr="scared", look=-1, flip=True), C("walt", 330, expr="happy", look=1)], [CTR]), CH(1, "Hartley's")),
    ("looking for a summer job.", F("bakery", C("rosie", 760, expr="neutral", look=-1, flip=True), 1.7, -120)),
    ("Millbrook is a town of about four thousand people,", W("street", cy=1180)),
    ("and every single one of them knows Hartley's.", I(dict(kind="sign", s=0.9), "#e9b872", 1.08, 950, tod="day")),
    ("Walt Hartley opened it in nineteen seventy one,", W("bakery", [C("walt", 540, expr="happy")], [CTR])),
    ("and fifty years later, he was still there every morning,", I(dict(kind="clock", s=1.4, hour=4), "#e9b872", 1.08, 950, tod="day")),
    ("with flour on his glasses.", F("bakery", C("walt", 540, expr="happy", look=0.2), 2.0, 120)),
    ("He looked at me and asked one question.", M("bakery", [C("walt", 330, expr="neutral", look=1), C("rosie", 760, expr="neutral", look=-1, flip=True)], [CTR])),
    ("Can you get up at four in the morning?", F("bakery", C("walt", 380, expr="smug", look=0.8, talking=True), 1.8, 130), dict(who="o", label="WALT")),
    ("And I said, honestly, no way.", F("bakery", C("rosie", 760, expr="scared", look=-1, flip=True), 1.8, -130)),
    ("He laughed so hard he had to sit down,", M("bakery", [C("walt", 420, expr="happy", look=0.5)], cx=460, z=1.5)),
    ("and he hired me anyway.", W("bakery", [C("walt", 330, expr="happy", look=1, pose="wave"), C("rosie", 760, expr="happy", look=-1, flip=True)], [CTR])),
    ("That was eight years ago.", I(dict(kind="sign", s=0.8, sub="since 1971"), "#d8b98f", 1.1, 960, tod="day")),
    ("Walt taught me everything.", W("backroom", [C("walt", 330, expr="happy", look=1), C("rosie", 760, expr="happy", look=-1, flip=True)])),
    ("How to feed a sourdough starter,", M("backroom", [C("rosie", 600, expr="neutral", pose="hold", look=0.3)], cx=600)),
    ("how to tell when bread is done just by knocking on it,", F("backroom", C("walt", 420, expr="smug", pose="fist", look=0.5), 1.6, 120)),
    ("and his famous Sunday cinnamon rolls.", I(ROLLS, "#e9b872", 1.08, 1000, 0.14, tod="day"), dict(hi=["cinnamon", "rolls."])),
    ("People drove in from three towns over for those rolls.", W("bakery", crowd("happy", 1))),
    ("And here's the thing.", F("backroom", C("rosie", 540, expr="neutral", look=0), 1.7, 120)),
    ("Walt never wrote the recipe down.", M("backroom", [C("walt", 540, expr="smug", pose="crossed")], cx=560)),
    ("Not once, in fifty years.", F("backroom", C("walt", 540, expr="smug", pose="crossed", look=0.3), 2.0, -120)),
    ("He used to tell me,", M("backroom", [C("walt", 330, expr="happy", look=1), C("rosie", 760, expr="neutral", look=-1, flip=True)])),
    ("A recipe on paper can be stolen, kid.", F("backroom", C("walt", 330, expr="neutral", look=1, talking=True, pose="point"), 1.8, 140), dict(who="o", label="WALT")),
    ("A recipe in your hands can't.", F("backroom", C("walt", 330, expr="happy", look=1, talking=True), 2.0, 140), dict(who="o", label="WALT")),
    ("So he taught it to my hands.", F("backroom", C("rosie", 760, expr="happy", look=-1, flip=True, pose="hold"), 1.6, -130)),
    ("And then there was June.", W("bakery", [C("june", 540, expr="happy")], [CTR])),
    ("June ran the front counter for thirty years.", M("bakery", [C("june", 460, expr="happy", look=0.6)], [CTR], cx=500)),
    ("She knew every order in town by heart,", M("bakery", [C("june", 330, expr="happy", look=1, talking=True)] + [C("c2", 820, 1690, 0.74, expr="happy", look=-1, flip=True)], cx=560)),
    ("and she called everybody honey, even the mayor.", F("bakery", C("june", 460, expr="smug", look=0.5), 1.9, 120)),
    ("She was basically my second mom.", W("bakery", [C("june", 380, expr="happy", look=1), C("rosie", 700, expr="happy", look=-1, flip=True)], [CTR])),
    ("Walt never married, and he had no kids.", F("bakery", C("walt", 540, expr="neutral", look=0.3), 1.6, -120)),
    ("Just one nephew. Derek.", F("street", C("derek", 540, expr="smug", look=0), 1.8, 120), dict(hi=["derek."])),
    ("Derek lived in the city,", W("street", [C("derek", 640, expr="smug", look=-0.4)], [dict(kind="car", x=260, y=1700, s=0.75, col="#22252b")])),
    ("did something in consulting,", M("street", [C("derek", 640, expr="smug", pose="crossed")], cx=640)),
    ("and he visited exactly once a year, at Christmas.", W("bakery", [C("derek", 760, expr="smug", look=-1, flip=True), C("walt", 330, expr="happy", look=1)], [CTR])),
    ("And every single year, he asked Walt the same question.", M("bakery", [C("derek", 760, expr="smug", look=-1, flip=True)], cx=720)),
    ("So, what's this place worth now, Uncle Walt?", F("bakery", C("derek", 760, expr="smug", look=-0.8, flip=True, talking=True, pose="shrug"), 1.8, -130), dict(who="m", label="DEREK", flag="worth")),
    ("Walt would just hand him a cinnamon roll,", F("bakery", C("walt", 330, expr="neutral", look=1), 1.7, 130)),
    ("and change the subject.", W("bakery", [C("derek", 760, expr="disgust", look=-1, flip=True), C("walt", 330, expr="smug", look=1)], [CTR])),

    # ───────── chapter 2 · The Nephew ─────────
    ("Then, this October,", W("backroom", [C("walt", 540, expr="neutral", pose="hold")]), CH(2, "The Nephew")),
    ("Walt slipped on the back steps, carrying a sack of flour.", M("backroom", [C("walt", 540, expr="scared", pose="shrug", tilt=1)], cx=540, fx=["shake"]), dict(**HIT)),
    ("He broke his hip.", F("hospital", dict(WALT_BED, expr="sad"), 1.7, 120, props=[BED])),
    ("He was seventy eight, so it was serious.", W("hospital", [WALT_BED | {"expr": "sad"}], [BED])),
    ("Surgery, and then weeks in the hospital.", I(dict(kind="clock", s=1.4, hour=9), "#cfe3ea", 1.08, 950, tod="day")),
    ("June and I kept the bakery running,", W("bakery", [C("june", 330, expr="neutral", look=1), C("rosie", 700, expr="neutral", look=-1, flip=True, pose="hold")], [CTR])),
    ("and I visited him every single evening,", W("hospital", [WALT_BED | {"expr": "happy", "look": 1}, C("rosie", 980, 1660, 0.78, expr="happy", look=-1, flip=True)], [BED])),
    ("with a cinnamon roll hidden in my coat.", F("hospital", C("rosie", 980, 1660, 0.78, expr="smug", look=-1, flip=True, pose="hold"), 1.7, -120)),
    ("Two days after the surgery,", W("street", cy=1180)),
    ("a shiny black car parked out front,", I(dict(kind="car", s=1.0, col="#22252b"), "#d8d8d0", 1.08, 1150, tod="day")),
    ("and Derek stepped out with a briefcase.", M("street", [C("derek", 540, expr="smug", pose="hold")], [dict(kind="car", x=180, y=1700, s=0.75, col="#22252b")])),
    ("He walked straight past all the customers in line,", W("bakery", [C("derek", 900, 1650, 0.8, expr="smug", look=-1, flip=True)] + crowd("disgust", 1))),
    ("marched into the back and slapped a paper on the table.", M("backroom", [C("derek", 420, expr="smug", pose="point"), C("rosie", 800, expr="neutral", look=-1, flip=True)], cx=600)),
    ("Uncle Walt signed this.", F("backroom", C("derek", 420, expr="smug", look=0.8, talking=True), 1.8, 120), dict(who="m", label="DEREK")),
    ("I'm in charge now.", F("backroom", C("derek", 420, expr="smug", look=0.5, talking=True, pose="crossed"), 2.1, 120, 0.05), dict(who="m", label="DEREK")),
    ("It was a power of attorney.", I(dict(kind="note", s=0.85, lines=["POWER OF", "ATTORNEY", "", "W. Hartley"], rot=-0.03), "#cfc6b8", 1.08, 1000, tod="day"), dict(hi=["attorney."])),
    ("Walt's signature, all shaky, at the bottom.", I(dict(kind="note", s=0.85, lines=["POWER OF", "ATTORNEY", "", "W. Hartley"], rot=-0.03), "#cfc6b8", 1.6, 1260, 0.1, tod="day")),
    ("And Derek wasted no time.", F("backroom", C("derek", 540, expr="smug", look=0), 1.8, -120)),
    ("Day one, he switched the real butter to margarine.", M("backroom", [C("derek", 400, expr="smug", pose="hold", look=0.8), C("rosie", 800, expr="disgust", look=-1, flip=True)], cx=600), dict(flag="margarine.")),
    ("To save on costs, he said.", F("backroom", C("rosie", 800, expr="disgust", look=-1, flip=True), 1.8, -120)),
    ("Day two, he cut June's hours to zero.", M("bakery", [C("derek", 760, expr="smug", look=-1, flip=True, pose="point"), C("june", 330, expr="shock", look=1)], [CTR], cx=560), dict(flag="zero.")),
    ("The counter doesn't need a sixty year old, sweetheart.", F("bakery", C("derek", 760, expr="smug", look=-1, flip=True, talking=True), 1.8, -130), dict(who="m", label="DEREK")),
    ("June had worked there since before he was born.", F("bakery", C("june", 330, expr="sad", look=1), 1.8, 130)),
    ("She took off her apron,", M("bakery", [C("june", 460, expr="sad", pose="hold", look=0.3)], [CTR], cx=480)),
    ("folded it, and walked out without a word.", W("street", [C("june", 380, expr="sad", look=-1)], cy=1180)),
    ("I cried in the walk-in fridge for twenty minutes.", F("backroom", C("rosie", 540, expr="cry", look=0), 1.8, 120)),
    ("And on day three,", W("backroom", [C("derek", 330, expr="smug", look=1, pose="crossed"), C("rosie", 760, expr="neutral", look=-1, flip=True)])),
    ("he came for the rolls.", I(ROLLS, "#5b3f6e", 1.25, 1000, -0.08), dict(mood="reveal", hi=["rolls."])),
    ("I need the cinnamon roll recipe.", F("backroom", C("derek", 330, expr="smug", look=1, talking=True), 1.8, 130), dict(who="m", label="DEREK")),
    ("Written down. Every step. By Friday.", F("backroom", C("derek", 330, expr="angry", look=1, talking=True, pose="point"), 2.1, 130, 0.05), dict(who="m", label="DEREK")),
    ("I told him that Walt never wrote it down,", M("backroom", [C("rosie", 760, expr="neutral", look=-1, flip=True)], cx=720)),
    ("and Walt wouldn't want me to either.", F("backroom", C("rosie", 760, expr="angry", look=-1, flip=True, pose="crossed"), 1.7, -120)),
    ("He just smiled at me, and said,", F("backroom", C("derek", 330, expr="smug", look=1), 2.0, 130)),
    ("Walt isn't here.", F("backroom", C("derek", 330, expr="smug", look=0.6, talking=True), 2.6, 60, 0.1), dict(who="m", label="DEREK", flag="here.")),
    ("That evening, I told Walt everything.", W("hospital", [WALT_BED | {"expr": "neutral", "look": 1}, C("rosie", 980, 1660, 0.78, expr="sad", look=-1, flip=True)], [BED])),
    ("He was groggy from the pain medicine,", F("hospital", WALT_BED | {"expr": "sad", "look": 0.5}, 1.7, 120, props=[BED])),
    ("but he grabbed my hand, hard,", M("hospital", [WALT_BED | {"expr": "angry", "look": 1, "pose": "point"}, C("rosie", 900, 1660, 0.78, expr="shock", look=-1, flip=True)], [BED], cx=720)),
    ("and he said five words.", F("hospital", WALT_BED | {"expr": "neutral", "look": 0.8}, 2.2, 120, props=[BED])),
    ("Don't give him the rolls.", F("hospital", WALT_BED | {"expr": "angry", "look": 0.8, "talking": True}, 2.0, 100, props=[BED]), dict(who="o", label="WALT")),

    # ───────── chapter 3 · The Back Office ─────────
    ("So I stalled, and I didn't write a single thing.", F("backroom", C("rosie", 540, expr="smug", pose="crossed"), 1.6, 120), CH(3, "The Back Office")),
    ("Thursday night, I closed up alone,", W("bakery", [C("rosie", 540, expr="neutral", look=0.5)], [CTR], tod="night")),
    ("and I was halfway home when I realized I'd left my scarf.", M("street", [C("rosie", 540, expr="shock", pose="face")], tod="night")),
    ("So I drove back to the bakery.", W("street", [], [dict(kind="car", x=540, y=1600, s=0.8, col="#c46a7a")], cy=1180, tod="night")),
    ("The front was dark,", W("bakery", [], cy=1150, tod="night")),
    ("but there was a light on, in the back office.", W("backroom", [], cy=1100, bgOpts={"office": True}, tod="night")),
    ("I came in through the side door, really quietly,", M("backroom", [C("rosie", 300, expr="scared", look=1)], cx=420, tod="night")),
    ("and I heard two voices.", F("backroom", C("rosie", 300, expr="scared", look=1), 2.0, 120, tod="night")),
    ("Derek, and a man I had never seen before.", W("backroom", [C("derek", 420, expr="smug", look=1), C("kessler", 800, expr="neutral", look=-1, flip=True)], bgOpts={"office": True})),
    ("He had a grey suit and really expensive shoes.", F("backroom", C("kessler", 800, expr="smug", look=-1, flip=True), 1.8, -130, bgOpts={"office": True})),
    ("His name was Mr. Kessler.", M("backroom", [C("kessler", 800, expr="neutral", look=-1, flip=True, pose="crossed")], cx=760, bgOpts={"office": True})),
    ("And spread out across Walt's desk,", M("backroom", [C("derek", 420, expr="smug", look=1, pose="point"), C("kessler", 800, expr="happy", look=-1, flip=True)], cx=600, bgOpts={"office": True})),
    ("were blueprints.", I(dict(kind="blueprint", s=0.85), "#4b3a5e", 1.25, 1000, -0.1), dict(mood="reveal")),
    ("Millbrook Lofts.", I(dict(kind="blueprint", s=0.85), "#4b3a5e", 1.4, 800, 0.12), dict(hi=["lofts."])),
    ("Twenty four apartments,", I(dict(kind="blueprint", s=0.85), "#4b3a5e", 1.3, 1000, 0.1)),
    ("right where Hartley's Bakery is standing.", W("bakery", [], cy=1100, bgOpts={"sold": False})),
    ("I ducked down behind the bread rack, and I listened.", M("backroom", [C("rosie", -60, 1700, 0.8, expr="scared", look=1)], [dict(kind="rolls", x=-60, y=1550, s=0.5, front=True, steam=False)], cx=60)),
    ("The building closes in January,", F("backroom", C("derek", 420, expr="smug", look=1, talking=True), 1.8, 120, bgOpts={"office": True}), dict(who="m", label="DEREK")),
    ("and the grocery chain wants the rolls.", F("backroom", C("derek", 420, expr="smug", look=1, talking=True, pose="shrug"), 1.6, 120, bgOpts={"office": True}), dict(who="m", label="DEREK")),
    ("Four hundred stores, with Hartley's name on every box.", M("backroom", [C("derek", 420, expr="happy", look=1, talking=True, pose="point"), C("kessler", 800, expr="smug", look=-1, flip=True)], cx=600, bgOpts={"office": True}), dict(who="m", label="DEREK")),
    ("Once I have that recipe,", F("backroom", C("derek", 420, expr="smug", look=1, talking=True), 2.0, 120, bgOpts={"office": True}), dict(who="m", label="DEREK")),
    ("the old man's bakery is just bricks.", F("backroom", C("derek", 420, expr="smug", look=0.5, talking=True, pose="crossed"), 2.3, 120, 0.05, bgOpts={"office": True}), dict(who="m", label="DEREK", flag="bricks.")),
    ("Then Kessler asked a question that made my blood go cold.", F("backroom", C("kessler", 800, expr="neutral", look=-1, flip=True), 1.8, -130, bgOpts={"office": True})),
    ("And your uncle actually signed all of this?", F("backroom", C("kessler", 800, expr="neutral", look=-1, flip=True, talking=True), 2.0, -130, bgOpts={"office": True}), dict(who="k", label="KESSLER")),
    ("Derek laughed.", F("backroom", C("derek", 420, expr="happy", look=1), 1.9, 120, bgOpts={"office": True})),
    ("He signed whatever I put in front of him.", F("backroom", C("derek", 420, expr="smug", look=1, talking=True, pose="shrug"), 1.8, 120, bgOpts={"office": True}), dict(who="m", label="DEREK")),
    ("He was so drugged up,", F("backroom", C("derek", 420, expr="smug", look=0.6, talking=True), 2.1, 120, bgOpts={"office": True}), dict(who="m", label="DEREK")),
    ("he thought I was his brother.", F("backroom", C("derek", 420, expr="happy", look=0.6, talking=True), 2.5, 100, 0.1, bgOpts={"office": True}), dict(who="m", label="DEREK", flag="brother.")),
    ("Walt never agreed to any of it.", F("backroom", C("rosie", 540, expr="shock"), 2.6, 0, 0.12, fx=["shake"]), dict(mood="reveal", hi=["never"], **HIT)),
    ("Derek got those papers signed,", I(dict(kind="note", s=0.85, lines=["POWER OF", "ATTORNEY", "", "W. Hartley"], rot=0.04), "#5b3f6e", 1.1, 1000, 0.1)),
    ("while Walt was on morphine,", F("hospital", WALT_BED | {"expr": "sad", "look": 0}, 1.8, 120, props=[BED])),
    ("two days after surgery.", W("hospital", [WALT_BED | {"expr": "sad", "look": 0.5}], [BED])),
    ("He wasn't saving the bakery.", F("backroom", C("derek", 420, expr="smug", look=0.3), 1.8, 120, bgOpts={"office": True})),
    ("He was selling it, right out from under him,", I(dict(kind="sign", s=0.9, text="SOLD", col="#c0392b"), "#5b3f6e", 1.08, 950, 0.1)),
    ("and the recipe was the cherry on top.", I(ROLLS, "#5b3f6e", 1.15, 1000, 0.1)),
    ("I got out of there without the scarf.", M("street", [C("rosie", 540, expr="scared", look=-1)], tod="night")),
    ("And that was my mistake.", F("street", C("rosie", 540, expr="scared", look=-0.6), 2.2, 120, 0.06, tod="night"), dict(mood="reveal")),

    # ───────── chapter 4 · The Setup ─────────
    ("I called June that night,", W("living", [C("rosie", 540, expr="sad", pose="phone", look=0.3)]), CH(4, "The Setup")),
    ("and we made a plan.", W("living", [C("june", 330, expr="angry", look=1), C("rosie", 760, expr="neutral", look=-1, flip=True)])),
    ("First thing Saturday, right after the morning rush,", I(dict(kind="clock", s=1.4, hour=10), "#e9b872", 1.08, 950, tod="day")),
    ("we'd go to the hospital, and tell Walt everything.", F("living", C("june", 330, expr="angry", look=1, pose="fist"), 1.7, 130)),
    ("We never made it.", F("living", C("rosie", 760, expr="sad", look=-1, flip=True), 2.0, -120), dict(mood="reveal")),
    ("Saturday morning, the line was out the door.", W("bakery", crowd("happy", 1))),
    ("Derek came out from the back,", M("bakery", [C("derek", 540, expr="smug", look=0)], [CTR])),
    ("opened the register in front of everyone,", I(dict(kind="register", s=1.2, open=True, amount="$1,240.00"), "#d8b98f", 1.1, 1150, tod="day")),
    ("and started counting.", F("bakery", C("derek", 540, expr="neutral", look=0.2), 1.8, 120, props=[CTR_OPEN])),
    ("Then he said, loud enough for the whole room,", W("bakery", [C("derek", 330, expr="angry", look=1)] + [C("c2", 820, 1690, 0.74, expr="shock", look=-1, flip=True)], [CTR_OPEN])),
    ("We're four hundred dollars short.", F("bakery", C("derek", 540, expr="angry", look=0.6, talking=True), 1.8, 120), dict(who="m", label="DEREK")),
    ("Who closed last night?", F("bakery", C("derek", 540, expr="angry", look=0.6, talking=True, pose="point"), 2.1, 120, 0.05), dict(who="m", label="DEREK")),
    ("Everybody knew it was me.", F("bakery", C("rosie", 760, expr="scared", look=-1, flip=True), 2.0, -120)),
    ("Twenty minutes later, Officer Ruiz walked in.", W("bakery", [C("ruiz", 1000, 1660, 0.78, expr="neutral", look=-1, flip=True)] + crowd("shock", 0.6))),
    ("She's known me since I was in pigtails.", F("bakery", C("ruiz", 760, expr="sad", look=-0.5, flip=True), 1.8, -120)),
    ("And she looked so tired.", F("bakery", C("ruiz", 760, expr="sad", look=-0.2, flip=True), 2.2, -120, 0.05)),
    ("Rosie, can I see your bag, honey?", F("bakery", C("ruiz", 760, expr="sad", look=-1, flip=True, talking=True), 1.8, -130), dict(who="h", label="OFFICER RUIZ")),
    ("I handed it over, because I had nothing to hide.", M("bakery", [C("rosie", 380, expr="neutral", look=1, pose="hold"), C("ruiz", 760, expr="neutral", look=-1, flip=True)], cx=560)),
    ("And she pulled out an envelope.", I(dict(kind="bag", s=0.8), "#4b3a5e", 1.12, 960, 0.12)),
    ("Four hundred dollars, in twenties.", I(dict(kind="money", s=1.4), "#4b3a5e", 1.2, 1000, -0.08), dict(hi=["four", "hundred"])),
    ("I had never seen that envelope in my life.", F("bakery", C("rosie", 540, expr="shock"), 2.5, 0, 0.12, fx=["shake"]), dict(**HIT)),
    ("But my name was on the bag,", I(dict(kind="bag", s=0.9, cash=False), "#4b3a5e", 1.5, 1100, 0.1)),
    ("the bag was in my locker,", M("backroom", [C("rosie", 540, expr="sad", look=0)])),
    ("and Derek had the only other key.", F("bakery", C("derek", 540, expr="smug", look=0.3, pose="crossed"), 2.0, -120), dict(flag="key.")),
    ("I'm sorry, Rosie. I have to take you in.", F("bakery", C("ruiz", 760, expr="sad", look=-1, flip=True, talking=True), 2.0, -130), dict(who="h", label="OFFICER RUIZ")),
    ("I walked out past the line,", W("bakery", [C("rosie", 900, 1650, 0.8, expr="cry", look=1), C("ruiz", 1080, 1660, 0.78, expr="sad", look=-1, flip=True)] + crowd("disgust", 1)[:2])),
    ("past people I'd served coffee to for eight years,", M("bakery", crowd("disgust", 1), cx=520, z=1.3)),
    ("and most of them looked away.", M("bakery", crowd("sad", -1), cx=520, z=1.5)),
    ("They let me go that afternoon,", W("street", [C("rosie", 540, expr="sad", look=0)], [dict(kind="car", x=950, y=1700, s=0.8, col="#2b3a55")])),
    ("but I was charged with theft,", I(dict(kind="badge", s=1.0, text="CHARGED: THEFT", col="#7a2a2a"), "#4b3a5e", 1.15, 1000, 0.1), dict(hi=["theft,"])),
    ("fired, and banned from the bakery.", F("street", C("rosie", 540, expr="cry", look=0), 1.8, 120)),
    ("By Monday, the whole town was talking.", W("street", cy=1180)),
    ("At the diner, people went quiet when I walked in.", W("restaurant", [C("c1", 330, expr="disgust", look=1), C("c3", 620, expr="disgust", look=1), C("rosie", 960, expr="sad", look=-1, flip=True)])),
    ("Then on Tuesday, I found a note in my mailbox.", W("house", [C("rosie", 540, 1700, 0.7, expr="neutral", pose="hold")], cy=1180)),
    ("No name, but I knew that handwriting.", F("house", C("rosie", 540, 1700, 0.7, expr="angry", pose="hold"), 2.0, 120)),
    ("Recipe for the charges.", I(dict(kind="note", s=0.85, lines=["Recipe", "for the", "charges."], rot=0.03), "#4b3a5e", 1.12, 1000, 0.12), dict(flag="charges.")),
    ("You have until Friday.", I(dict(kind="note", s=0.85, lines=["Recipe", "for the", "charges.", "Friday."], rot=0.03), "#4b3a5e", 1.4, 1100, 0.1)),
    ("I sat in my car outside Hartley's that night,", M("street", [C("rosie", 540, expr="sad", look=0.5)], [dict(kind="car", x=540, y=1780, s=0.9, col="#c46a7a", front=True)], tod="night")),
    ("and I watched a man hang a sold sign in the window.", I(dict(kind="sign", s=0.9, text="SOLD", col="#c0392b", sub="Kessler Development"), "#3a3f5a", 1.08, 950, 0.12, tod="night"), dict(hi=["sold"])),
    ("For the first time in eight years,", F("bedroom", C("rosie", 540, expr="sad", look=0), 1.6, 120, tod="night")),
    ("I didn't set my alarm for four a.m.", I(dict(kind="clock", s=1.4, hour=4), "#3a3f5a", 1.1, 950, 0.1, tod="night")),

    # ───────── chapter 5 · The Raccoon Camera ─────────
    ("Thursday night, somebody knocked on my door.", W("house", cy=1150, tod="night"), CH(5, "The Raccoon Camera")),
    ("It was June, in her slippers,", W("living", [C("june", 380, expr="smug", look=1, pose="hold"), C("rosie", 760, expr="shock", look=-1, flip=True)])),
    ("holding an old shoebox.", F("living", C("june", 380, expr="smug", look=1, pose="hold"), 1.8, 130)),
    ("Honey, did Walt ever tell you about the raccoons?", F("living", C("june", 380, expr="smug", look=1, talking=True), 2.0, 130), dict(who="g", label="JUNE")),
    ("Years ago, raccoons kept breaking into the back room,", W("backroom", [], cy=1100, tod="night")),
    ("so Walt put a little camera up, over the office door.", shot("backroom", "night", [], [], {"from": [480, 640, 1.8], "to": [480, 630, 2.0]}, bgOpts={"rec": True})),
    ("It still recorded, onto a box up in the attic.", I(dict(kind="cctv", s=0.85, fig=False, stamp="DEC 19  09:00 PM"), "#3a3f5a", 1.1, 1000, 0.1)),
    ("Derek had no idea it even existed.", F("bakery", C("derek", 540, expr="smug", look=0.4), 1.8, 120)),
    ("And June still had the key.", F("living", C("june", 380, expr="smug", look=1, pose="point"), 2.0, 130)),
    ("We plugged it into my old TV,", W("living", [C("june", 330, expr="neutral", look=1), C("rosie", 760, expr="neutral", look=-1, flip=True)], [dict(kind="cctv", x=540, y=1560, s=0.32, fig=False, front=True)])),
    ("and we found Friday night.", I(dict(kind="cctv", s=0.85, fig=False, stamp="DEC 19  11:40 PM"), "#3a3f5a", 1.1, 1000, 0.1)),
    ("Eleven forty two p.m.", I(dict(kind="cctv", s=0.85, fig=False, stamp="DEC 19  11:42 PM"), "#3a3f5a", 1.2, 1030, 0.08), dict(hi=["eleven", "forty", "two"])),
    ("Someone opens the register,", I(dict(kind="cctv", s=0.85, stamp="DEC 19  11:42 PM"), "#3a3f5a", 1.15, 1000, 0.08)),
    ("counts out a stack of twenties,", I(dict(kind="cctv", s=0.85, stamp="DEC 19  11:43 PM"), "#3a3f5a", 1.3, 980, 0.06)),
    ("and walks straight over to my locker.", I(dict(kind="cctv", s=0.85, walk=True, stamp="DEC 19  11:44 PM"), "#3a3f5a", 1.15, 1000, 0.06)),
    ("The face was grainy,", I(dict(kind="cctv", s=0.85, stamp="DEC 19  11:44 PM"), "#3a3f5a", 1.35, 1010, 0.06)),
    ("but the shiny black car out back wasn't.", I(dict(kind="car", s=1.0, col="#22252b"), "#3a3f5a", 1.08, 1150, tod="night"), dict(mood="reveal", **HIT)),
    ("It was Derek, the whole time.", F("living", C("rosie", 760, expr="angry", look=-1, flip=True), 2.0, -120, fx=["shake"]), dict(hi=["derek,"])),
    ("The next morning, we drove to the hospital.", W("hospital", [WALT_BED | {"expr": "neutral", "look": 1}, C("rosie", 920, 1660, 0.78, expr="neutral", look=-1, flip=True), C("june", 1120, 1660, 0.78, expr="neutral", look=-1, flip=True)], [BED])),
    ("Walt was off the heavy medicine by then,", F("hospital", WALT_BED | {"expr": "neutral", "look": 0.6}, 1.7, 120, props=[BED])),
    ("and he was sharp as a tack again.", F("hospital", WALT_BED | {"expr": "smug", "look": 0.6}, 1.9, 120, props=[BED])),
    ("We showed him everything.", M("hospital", [WALT_BED | {"expr": "neutral", "look": 1}, C("rosie", 900, 1660, 0.78, expr="neutral", look=-1, flip=True, pose="hold")], [BED], cx=700)),
    ("The blueprints, the note, the video.", I(dict(kind="blueprint", s=0.75, rot=0.05), "#cfe3ea", 1.1, 1000, 0.1, tod="day")),
    ("He didn't say anything for a long time.", F("hospital", WALT_BED | {"expr": "sad", "look": 0}, 2.0, 120, 0.05, props=[BED])),
    ("Then he took off his glasses, and said,", F("hospital", WALT_BED | {"expr": "angry", "look": 0.3, "glasses": False}, 1.9, 120, props=[BED])),
    ("June, honey, call my lawyer.", F("hospital", WALT_BED | {"expr": "angry", "look": 1, "talking": True, "glasses": False}, 1.9, 120, props=[BED]), dict(who="o", label="WALT")),
    ("And somebody bring me my shoes.", F("hospital", WALT_BED | {"expr": "smug", "look": 1, "talking": True, "glasses": False, "pose": "point"}, 1.7, 120, props=[BED]), dict(who="o", label="WALT")),
    ("On Friday, Derek's big deadline,", W("bakery", [C("derek", 540, expr="smug", pose="crossed")], [CTR]), dict(new_take=True)),
    ("he was waiting at the counter for me and that recipe.", F("bakery", C("derek", 540, expr="smug", pose="crossed", look=0.6), 1.8, 120)),
    ("Then the bell over the door rang.", W("bakery", [], cy=1100)),
    ("And in walked Walt Hartley, on a cane,", W("bakery", [C("walt", 900, 1650, 0.8, expr="angry", look=-1, flip=True), C("ruiz", 1110, 1660, 0.78, expr="neutral", look=-1, flip=True)] + [C("rosie", 700, 1660, 0.78, expr="smug", look=-1, flip=True)])),
    ("with his lawyer on one side, and Officer Ruiz on the other.", M("bakery", [C("walt", 700, expr="angry", look=-1, flip=True), C("ruiz", 980, 1660, 0.78, expr="neutral", look=-1, flip=True)], cx=820)),
    ("Derek went white.", F("bakery", C("derek", 400, expr="shock", look=1), 2.2, 120, fx=["shake"]), dict(**HIT)),
    ("Uncle Walt, you should be resting!", F("bakery", C("derek", 400, expr="scared", look=1, talking=True, pose="shrug"), 1.8, 120), dict(who="m", label="DEREK")),
    ("Walt didn't even look at him.", F("bakery", C("walt", 700, expr="angry", look=0, flip=True), 1.8, -120)),
    ("He looked at the whole room, and said,", W("bakery", [C("walt", 540, expr="angry", look=0)] + crowd("shock", 1)[:1] + [C("c3", 900, 1700, 0.72, expr="shock", look=-1, flip=True)])),
    ("I signed that paper on morphine, two days after surgery.", F("bakery", C("walt", 540, expr="angry", look=0.4, talking=True), 1.8, 120), dict(who="o", label="WALT")),
    ("My doctor says I couldn't have told you my own name.", F("bakery", C("walt", 540, expr="angry", look=0.6, talking=True, pose="point"), 1.7, 120), dict(who="o", label="WALT")),
    ("It's revoked. All of it.", F("bakery", C("walt", 540, expr="angry", look=0.6, talking=True, pose="fist"), 2.1, 100, 0.06), dict(who="o", label="WALT", hi=["revoked."])),
    ("And then his lawyer added something,", M("bakery", [C("derek", 330, expr="scared", look=1), C("walt", 760, expr="smug", look=-1, flip=True)], cx=560)),
    ("that even I didn't know.", F("bakery", C("rosie", 760, expr="shock", look=-1, flip=True), 1.8, -120)),
    ("Two years ago, Walt had quietly put the bakery into a trust.", I(dict(kind="envelope", s=1.2, front=True, skin="#f0c3a0"), "#5b4636", 1.1, 1080), dict(mood="reveal")),
    ("Which meant the building was never Derek's to sell.", W("bakery", [C("derek", 540, expr="shock")], cy=1150, bgOpts={"sold": True}), dict(hi=["never"])),
    ("Not even with that paper.", F("bakery", C("derek", 540, expr="scared", look=0), 2.3, 0, 0.1)),
    ("Kessler had already paid him a fifty thousand dollar deposit,", I(dict(kind="money", s=1.4), "#4a4a52", 1.15, 1000, 0.1), dict(hi=["fifty", "thousand"])),
    ("and Derek had already spent it.", F("bakery", C("derek", 540, expr="cry", look=0.3), 1.9, 120), dict(flag="spent")),
    ("Then Officer Ruiz stepped forward.", M("bakery", [C("ruiz", 760, expr="angry", look=-1, flip=True), C("derek", 330, expr="scared", look=1)], cx=560)),
    ("I arrested Rosie because of you, Derek.", F("bakery", C("ruiz", 760, expr="angry", look=-1, flip=True, talking=True), 1.8, -130), dict(who="h", label="OFFICER RUIZ")),
    ("Now it's your turn.", F("bakery", C("ruiz", 760, expr="smug", look=-1, flip=True, talking=True, pose="point"), 2.1, -130, 0.06), dict(who="h", label="OFFICER RUIZ")),
    ("She put the handcuffs on him,", M("bakery", [C("derek", 400, expr="cry", look=1, pose="crossed"), C("ruiz", 720, expr="neutral", look=-1, flip=True, pose="hold")], cx=560)),
    ("right there, in front of the morning line.", W("bakery", crowd("happy", 1))),
    ("And Walt just leaned on his cane and said,", F("bakery", C("walt", 540, expr="smug", look=0), 1.7, 120)),
    ("You wanted the recipe, son?", F("bakery", C("walt", 540, expr="smug", look=-0.6, talking=True), 1.9, 120), dict(who="o", label="WALT")),
    ("Here's the secret. You don't steal from the people who feed you.", F("bakery", C("walt", 540, expr="angry", look=-0.6, talking=True, pose="point"), 1.7, 120), dict(who="o", label="WALT", hi=["feed"])),

    # ───────── chapter 6 · The Update ─────────
    ("So, here's the update.", W("bakery", [C("rosie", 540, expr="happy")], [CTR]), CH(6, "The Update")),
    ("It's been six weeks.", I(dict(kind="clock", s=1.4, hour=7), "#e9b872", 1.08, 950, tod="day")),
    ("The theft charge against me was dropped the very same day.", F("bakery", C("rosie", 540, expr="happy", look=0), 1.7, 120, props=[CTR])),
    ("Derek was charged with theft, and with filing a false report,", F("street", C("derek", 540, expr="sad", look=-0.3), 1.8, 120)),
    ("and Kessler is suing him for every cent of that deposit.", M("street", [C("kessler", 700, expr="angry", look=-1, flip=True, pose="point"), C("derek", 330, expr="cry", look=1)], cx=520)),
    ("Last I heard, he sold the shiny black car.", I(dict(kind="car", s=1.0, col="#22252b"), "#d8d8d0", 1.08, 1150, tod="day")),
    ("Walt is back behind the counter, three mornings a week,", W("bakery", [C("walt", 540, expr="happy")], [CTR])),
    ("on a stool, because his hip still isn't great.", F("bakery", C("walt", 540, expr="happy", look=0.3), 1.8, 120, props=[CTR])),
    ("June got her hours back, and a raise.", M("bakery", [C("june", 460, expr="happy", look=0.6, pose="wave")], [CTR], cx=500)),
    ("And the sign over the door is new.", I(dict(kind="sign", s=0.9, text="HARTLEY'S"), "#e9b872", 1.08, 950, tod="day")),
    ("It still says Hartley's,", I(dict(kind="sign", s=0.9, text="HARTLEY'S"), "#e9b872", 1.3, 900, 0.08, tod="day")),
    ("but underneath, in small letters,", I(dict(kind="sign", s=0.9, text="HARTLEY'S", sub="June & Rosie"), "#e9b872", 1.2, 1000, 0.08, tod="day")),
    ("it says, June and Rosie.", I(dict(kind="sign", s=0.9, text="HARTLEY'S", sub="June & Rosie"), "#e9b872", 1.7, 1080, 0.1, tod="day"), dict(hi=["june", "rosie."])),
    ("Walt made us partners.", W("bakery", [C("june", 300, expr="happy", look=1), C("walt", 560, expr="happy", look=0), C("rosie", 820, expr="cry", look=-1, flip=True)], [CTR])),
    ("Oh, and he finally wrote the recipe down.", F("bakery", C("walt", 560, expr="smug", look=0.5, pose="hold"), 1.8, 120)),
    ("One card, in his shaky handwriting,", I(dict(kind="card", s=0.9, lines=["Sunday Rolls", "real butter!", "cardamom", "orange zest"]), "#e9b872", 1.08, 1000, 0.1, tod="day")),
    ("and he gave it to me.", F("bakery", C("rosie", 820, expr="cry", look=-1, flip=True, pose="hold"), 1.8, -120)),
    ("And the very last line says,", I(dict(kind="card", s=0.9, lines=["Sunday Rolls", "real butter!", "cardamom", "orange zest", "first dozen", "free"]), "#e9b872", 1.3, 1150, 0.1, tod="day")),
    ("First dozen every Sunday is free, for whoever needs it.", I(ROLLS, "#e9b872", 1.1, 1000, 0.12, tod="day"), dict(hi=["free,"])),
    ("Officer Ruiz comes in for one every Sunday.", W("bakery", [C("ruiz", 760, expr="happy", look=-1, flip=True), C("rosie", 330, expr="happy", look=1)], [CTR])),
    ("And she still apologizes, every single time.", F("bakery", C("ruiz", 760, expr="sad", look=-1, flip=True), 1.8, -120)),
    ("So, tell me honestly.", F("bakery", C("rosie", 540, expr="neutral", look=0), 1.7, 120), dict(new_take=True)),
    ("If you were me, with a theft charge hanging over your head,", F("bakery", C("rosie", 540, expr="sad", look=0), 1.9, 100, 0.05)),
    ("would you have handed over the recipe?", F("bakery", C("rosie", 540, expr="neutral", look=0), 2.2, 60, 0.06), dict(mood="question")),
]

STORY = {
    "slug": "saga_2026-12-03", "engine": "ink", "style": "stick", "landscape": True, "title": "The Saga: The Recipe",
    "voices": {"n": {"af_heart": 0.5, "af_nicole": 0.5}, "h": {"af_bella": 0.7, "af_sarah": 0.3}, "g": {"af_sarah": 0.6, "bf_emma": 0.4},
               "m": {"am_michael": 0.6, "am_onyx": 0.4}, "o": {"bm_george": 0.7, "am_onyx": 0.3}, "k": {"am_eric": 0.6, "bm_daniel": 0.4}},
    "speed": {"n": 1.24, "h": 1.2, "g": 1.2, "m": 1.2, "o": 1.2, "k": 1.2},
    "pitch": {"n": -0.6, "h": 0.8, "g": 0.0, "m": -0.3, "o": -0.8, "k": -0.5}, "directed": True,
    "brand": {"name": "Do The Do", "handle": "dothado"}, "cast": CAST, "music_style": "cine", "music_seed": 21,
    "captionColor": "#ffe7a3", "accent": "#e86a5a", "lines": [],
    "verdict": {"question": "WOULD YOU HAVE…", "options": ["📜 GIVEN HIM THE RECIPE", "🙅 RISKED THE CHARGES"], "cta": "TELL ME IN THE COMMENTS 👇", "dur": 4.0,
                "line": {"who": "n", "text": "Tell me in the comments.", "mood": "question"}},
}
for text, sh, *rest in L:
    extra = dict(rest[0]) if rest else {}
    extra.setdefault("gap", 0.26 if text.endswith((".", "?", "!")) else 0.14)
    STORY["lines"].append(dict(text=text, shot=sh, **extra))

if __name__ == "__main__":
    build(STORY)
