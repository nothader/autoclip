"""Original stories (fiction, written for Do The Do): 'Court Session' #2 — five verdict stories, landscape long-form, stick style."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from sf.build import build  # noqa: E402

CAST = {
    # case 1 — the steak
    "tess": dict(skin="#e8b48c", hair="long", hairColor="#5a3a24", earrings=True, outfit="apron", outfitColor="#f4f1ea", eyeColor="#3e2a1e", seed=81),
    "tess2": dict(skin="#e8b48c", hair="long", hairColor="#5a3a24", earrings=True, outfit="shirt", outfitColor="#5b7fa6", eyeColor="#3e2a1e", seed=81),
    "grant": dict(skin="#f0bc98", hair="short", hairColor="#6b4a2a", outfit="suit", outfitColor="#3a3f4a", mustache="#6b4a2a", seed=82),
    "f1": dict(skin="#c98e66", hair="bald", hairColor="#2b1c13", outfit="shirt", outfitColor="#8d6e4f", beard="#2b1c13", seed=83),
    "f2": dict(skin="#f2c6a0", hair="spiky", hairColor="#c9a04a", outfit="shirt", outfitColor="#6d8f6a", seed=84),
    "insp": dict(skin="#8d5a3b", hair="short", hairColor="#1f1612", outfit="shirt", outfitColor="#5b7fa6", glasses=True, seed=85),
    # case 2 — the one-hour babysit
    "ava": dict(skin="#f2c6a0", hair="ponytail", hairColor="#c9a04a", outfit="hoodie", outfitColor="#9fc7e0", seed=111),
    "kim": dict(skin="#f0c09c", hair="wavy", hairColor="#2a1a12", outfit="blouse", outfitColor="#d64f8a", earrings=True, seed=112),
    "avamom": dict(skin="#f0c3a0", hair="bob", hairColor="#c9a04a", outfit="shirt", outfitColor="#5f7f9f", glasses=True, seed=113),
    "t1": dict(skin="#f0c09c", hair="curly", hairColor="#2a1a12", outfit="tshirt", outfitColor="#e0a83a", seed=114),
    "t2": dict(skin="#f0c09c", hair="spiky", hairColor="#2a1a12", outfit="tshirt", outfitColor="#5aa86a", seed=115),
    "kimhus": dict(skin="#e0ac7e", hair="short", hairColor="#3b2a20", outfit="shirt", outfitColor="#6f8f4f", beard="#3b2a20", seed=116),
    # case 3 — the diary
    "hale": dict(skin="#f0c3a0", hair="bob", hairColor="#8a6a50", outfit="blouse", outfitColor="#6d8fb0", glasses=True, earrings=True, seed=71),
    "leo": dict(skin="#d9a27a", hair="spiky", hairColor="#3b2a20", outfit="hoodie", outfitColor="#4a78c2", eyeColor="#3e2a1e", seed=72),
    "lmom": dict(skin="#d9a27a", hair="ponytail", hairColor="#3b2a20", outfit="hoodie", outfitColor="#8d7a6a", seed=73),
    "lmom2": dict(skin="#d9a27a", hair="ponytail", hairColor="#3b2a20", outfit="apron", outfitColor="#f4f1ea", seed=73),
    "k1": dict(skin="#f2c6a0", hair="curly", hairColor="#e3b45a", outfit="tshirt", outfitColor="#e58fb0", seed=74),
    "k2": dict(skin="#8d5a3b", hair="short", hairColor="#1f1612", outfit="tshirt", outfitColor="#5aa86a", seed=75),
    "k3": dict(skin="#f0c09c", hair="long", hairColor="#7a4a2a", outfit="tshirt", outfitColor="#e0a83a", seed=76),
    "principal": dict(skin="#c68a5c", hair="grey", hairColor="#d8d8d8", outfit="suit", outfitColor="#2b3a55", glasses=True, seed=77),
    # case 4 — the gas money
    "sam": dict(skin="#c68a5c", hair="short", hairColor="#1f1612", outfit="hoodie", outfitColor="#4f7a5a", seed=121),
    "brooke": dict(skin="#f2c6a0", hair="long", hairColor="#e3b45a", outfit="blouse", outfitColor="#e58fb0", earrings=True, seed=122),
    "jo": dict(skin="#8d5a3b", hair="curly", hairColor="#1f1612", outfit="tshirt", outfitColor="#e0a83a", seed=123),
    "eli": dict(skin="#f0bc98", hair="spiky", hairColor="#7a4a2a", outfit="tshirt", outfitColor="#3f6fb5", glasses=True, seed=124),
    "bdad": dict(skin="#f0bc98", hair="grey", hairColor="#b0b0b0", outfit="shirt", outfitColor="#8d6e4f", mustache="#8d8d8d", seed=125),
    # case 5 — the landlord's key
    "maya": dict(skin="#c68a5c", hair="curly", hairColor="#2b1c13", outfit="hoodie", outfitColor="#5b7fa6", earrings=True, seed=91),
    "maya_t": dict(skin="#c68a5c", hair="bun", hairColor="#2b1c13", outfit="tshirt", outfitColor="#f4f1ea", seed=91),
    "pike": dict(skin="#f0bc98", hair="grey", hairColor="#9aa0a6", outfit="shirt", outfitColor="#8d6e4f", mustache="#8d8d8d", seed=92),
    "ruth": dict(skin="#f2c8a8", hair="bun", hairColor="#e6e6e6", outfit="blouse", outfitColor="#b5838d", glasses=True, age="old", seed=93),
    "mmom": dict(skin="#b97a52", hair="bob", hairColor="#3a2a20", outfit="blouse", outfitColor="#7d5ba6", earrings=True, seed=94),
    "judge": dict(skin="#c68a5c", hair="grey", hairColor="#d8d8d8", outfit="suit", outfitColor="#151518", glasses=True, seed=56),
}


def C(id, x=540, y=1800, s=0.8, **kw):
    return dict(id=id, x=x, y=y, s=s, **kw)


def _clamp(cam):   # keep the wide frame inside the painted world (no black edges in 16:9)
    out = {}
    for k in ("from", "to"):
        x, y, z = cam[k]; z = max(z, 1.06); hw = 750 / z
        lo, hi = (hw - 335 + 12) / 0.75, (1165 - hw - 12) / 0.75
        out[k] = [round(min(max(x, lo), hi), 1), y, round(z, 3)]
    return out


def shot(bg, tod="golden", chars=(), props=(), cam=None, **kw):
    return dict(bg=bg, tod=tod, chars=list(chars), props=list(props), cam=_clamp(cam or {"from": [540, 1290, 1.06], "to": [540, 1280, 1.12]}), **kw)


def _hy(chars):
    return sum(c["y"] - 610 * c["s"] for c in chars) / len(chars)


def W(bg, tod, chars=(), props=(), cy=1290, **kw):   # wide
    if chars:
        cy = _hy(chars) + 90
    if bg == "courtroom" and not chars:
        cy = 880
    return shot(bg, tod, chars, props, {"from": [540, cy, 1.06], "to": [540, cy - 10, 1.13]}, **kw)


def M(bg, tod, chars=(), props=(), cx=540, cy=1330, z=1.4, **kw):   # medium
    if chars:
        cy = _hy(chars) + 70
    return shot(bg, tod, chars, props, {"from": [cx - 20, cy, z], "to": [cx + 20, cy - 10, z * 1.08]}, **kw)


def F(bg, tod, c, z=1.8, side=110, drift=0.08, **kw):   # face close-up, face off-centre (rule of thirds)
    hy = c["y"] - 610 * c["s"]; z = z * 0.8
    return shot(bg, tod, [c], kw.pop("props", []), {"from": [c["x"] + side, hy + 75, z], "to": [c["x"] + side * 0.9, hy + 65, z * (1 + drift)]}, **kw)


def I(prop, wall="#5b3f6e", z=1.12, y=1000, push=0.12, **kw):   # insert shot of an object
    p = dict(prop); p.setdefault("x", 540); p.setdefault("y", y)
    return shot("plain", kw.pop("tod", "dusk"), [], [p], {"from": [540, y, z], "to": [540, y, z * (1 + push)]}, bgOpts={"wall": wall}, **kw)


HIT = {"sfx": [{"type": "hit", "at": 0.0, "gain": 0.9}]}
CLUNK = {"sfx": [{"type": "clunk", "at": 0.15, "gain": 1.0}]}
GAVEL = dict(props=[dict(kind="gavel", x=540, y=1050, s=1.4, front=True)], bgOpts={"nogavel": True})
DIARY = dict(kind="diary", front=True)
PAGE = ["Mom says we", "can't tell anyone", "we sleep", "in the car."]
KIDS = lambda e: [C("k1", 200, 1830, 0.55, expr=e, look=1), C("k2", 470, 1850, 0.55, expr=e, look=1), C("k3", 740, 1830, 0.55, expr=e, look=-1, flip=True)]
TWINS = lambda e, x=420: [C("t1", x, 1840, 0.5, expr=e, look=1), C("t2", x + 200, 1840, 0.5, expr=e, look=-1, flip=True)]
FUEL = dict(kind="receipt", s=1.0, title="GAS · ROUND TRIP", rows=[["Up", "60.00"], ["Back", "60.00"]], total="$120.00", skin="#c68a5c")
SITBILL = dict(kind="receipt", s=1.0, title="BABYSITTING · AVA", rows=[["9.5 hrs x $15", "142.50"], ["Paid", "-20.00"]], total="$122.50", totalCol="#b3261e", skin="#f0c3a0")

L = [
    # ───────── cold open: the hook ─────────
    ("A teacher grabbed a little boy's diary,", F("classroom", "day", C("hale", 560, 1820, 0.8, expr="smug", pose="hold", look=0.3), 1.7, 150, props=[dict(DIARY, x=640, y=1560, s=0.24)]), dict(mood="tense")),
    ("and read the last page, out loud, to the whole class.", W("classroom", "day", KIDS("happy") + [C("hale", 960, 1790, 0.78, expr="smug", pose="hold", look=-1, flip=True)])),
    ("Mom says we can't tell anyone, we sleep in the car.", I(dict(kind="diary", s=0.9, open=True, lines=PAGE), "#efe3c8", 1.1, 1000, 0.12, tod="day"), dict(mood="reveal", hi=["car."], **HIT)),
    ("And that's not even the worst one tonight.", W("courtroom", "dusk", cy=1120)),
    ("Welcome back to Court Session.", shot("courtroom", "dusk", cam={"from": [540, 900, 1.5], "to": [540, 880, 1.65]})),
    ("Five stories, five verdicts,", shot("courtroom", "dusk", cam={"from": [540, 1020, 1.35], "to": [560, 1000, 1.5]}, **GAVEL)),
    ("and tonight, you're the judge.", W("courtroom", "dusk", cy=1180, fx=["shake"]), dict(sfx=[{"type": "clunk", "at": 0.2, "gain": 1.0}])),
    ("We'll start with a man who threw his dinner on the floor.", I(dict(kind="steak", s=1.2, floor=True), "#7a3b33", 1.1, 1100, 0.1, tod="night")),

    # ───────── CASE 1 · THE STEAK ─────────
    ("It was my last night waiting tables, at a little place called Rosie's,", W("restaurant", "night", [C("tess", 540, 1800, 0.8, expr="happy", look=0.3)]),
     dict(new_take=True, flag_reset=True, case={"num": 1, "title": "The Steak"})),
    ("and table nine was a man in a very expensive suit.", M("restaurant", "night", [C("grant", 540, 1800, 0.8, expr="smug", pose="crossed", look=0.4)], cx=560)),
    ("He sent his steak back three times.", I(dict(kind="steak", s=1.3), "#7a3b33", 1.1, 1150, 0.12, tod="night")),
    ("First it was too cold, then too rare, then it took too long.", F("restaurant", "night", C("grant", 540, 1800, 0.8, expr="disgust", pose="crossed", look=0.3), 1.8, 140), dict(flag="long.")),
    ("His two buddies thought it was the funniest thing they'd ever seen.", W("restaurant", "night", [C("f1", 320, 1800, 0.78, expr="happy", look=1), C("f2", 760, 1800, 0.78, expr="happy", look=-1, flip=True)])),
    ("The fourth time, he looked me right in the eye,", F("restaurant", "night", C("grant", 540, 1800, 0.8, expr="smug", look=0.5), 2.0, 130)),
    ("tipped the plate, and let the steak slide onto the floor.", I(dict(kind="steak", s=1.3, floor=True), "#5a2a24", 1.15, 1150, 0.1, tod="night"), dict(flag="floor.", **HIT)),
    ("Go on, sweetheart. Pick it up. That's what you're paid for.", F("restaurant", "night", C("grant", 560, 1800, 0.8, expr="smug", look=-0.4, pose="point", talking=True), 1.8, -140), dict(who="m", label="GRANT", flag="sweetheart.")),
    ("The whole restaurant went quiet.", W("restaurant", "night", [C("f1", 320, 1800, 0.78, expr="shock", look=1), C("tess", 760, 1820, 0.78, expr="sad", look=-1, flip=True)])),
    ("So I knelt down, picked it up, and smiled.", M("restaurant", "night", [C("tess", 540, 1820, 0.8, expr="neutral", pose="hold", look=0.2)], [dict(kind="steak", x=560, y=1620, s=0.35, front=True)])),
    ("He left one penny, and a napkin that said,", I(dict(kind="note", s=0.9, lines=["", "", ""], hand=False), "#e8dcc4", 1.1, 1000, 0.1, tod="night")),
    ("get a real job, sweetheart.", I(dict(kind="note", s=0.9, lines=["", "Get a", "!REAL job.", ""], hand=False), "#e0d2b4", 1.3, 1000, 0.12, tod="night"), dict(hi=["real"], flag="job,")),
    ("What he didn't know was,", F("restaurant", "night", C("tess", 540, 1820, 0.8, expr="smug"), 2.2, 0, 0.1)),
    ("I'd passed my state exam that same morning.", I(dict(kind="badge", s=1.2, text="EXAM: PASSED", col="#3a6a4a"), "#e9d7a8", 1.1, 1000, 0.1, tod="day"), dict(hi=["exam"])),
    ("On Monday, I started my real job,", M("office", "day", [C("tess2", 540, 1820, 0.8, expr="happy", look=0.3)], cx=560)),
    ("as a county health inspector.", I(dict(kind="clipboard", s=0.95, marks=["", "", "", ""], skin="#e8b48c"), "#cfe0ea", 1.08, 1000, 0.1, tod="day"), dict(hi=["inspector."])),
    ("And my very first inspection,", W("street", "day", [C("tess2", 540, 1820, 0.8, expr="neutral", pose="hold", look=0.4)])),
    ("was a steakhouse on Main Street,", I(dict(kind="sign", s=1.1, text="GRANT'S", sub="STEAKHOUSE", col="#7a3b33"), "#c8b49a", 1.1, 1000, 0.1, tod="day")),
    ("called Grant's.", F("street", "day", C("tess2", 540, 1820, 0.8, expr="smug"), 2.2, 0, 0.1), dict(mood="reveal", hi=["grant's."])),
    ("The owner opened the kitchen door,", W("steakkitchen", "day", [C("grant", 700, 1800, 0.8, expr="smug", look=-1, flip=True)])),
    ("and froze, right there in the doorway.", F("steakkitchen", "day", C("grant", 560, 1800, 0.8, expr="shock"), 2.4, 0, 0.12, fx=["shake"]), HIT),
    ("I didn't say a word about the steak. I didn't have to.", F("steakkitchen", "day", C("tess2", 540, 1820, 0.8, expr="smug", look=0.2), 1.7, 130)),
    ("His walk-in fridge was at fifty-two degrees,", shot("steakkitchen", "day", bgOpts={"temp": "52°F"}, cam={"from": [860, 420, 1.6], "to": [880, 400, 1.75]}), dict(hi=["fifty-two"])),
    ("and his floor was dirtier than mine ever was.", shot("steakkitchen", "day", bgOpts={"temp": "52°F", "dirty": True}, props=[dict(kind="stain", x=320, y=1650, s=1.2), dict(kind="stain", x=760, y=1820, s=0.9)], cam={"from": [540, 1600, 1.3], "to": [540, 1620, 1.42]})),
    ("By noon, there was a big red sign on his front door.", I(dict(kind="closed", s=1.2), "#c8b49a", 1.1, 1000, 0.1, tod="day"), dict(hi=["red"])),
    ("I handed him the report, and said, get a real kitchen, sweetheart.", M("steakkitchen", "day", [C("tess2", 330, 1820, 0.8, expr="smug", look=1, pose="hold", talking=True), C("grant", 770, 1800, 0.8, expr="angry", look=-1, flip=True)])),
    ("So, who's wrong here?", F("steakkitchen", "day", C("tess2", 540, 1820, 0.8, expr="neutral"), 1.6, 330),
     dict(mood="question", vcard={"options": ["🥩 GRANT", "📋 ME", "😂 HIS BUDDIES"], "label": "CASE 1 · THE STEAK", "hold": 2.2})),
    ("Now, the update.", W("street", "day", cy=1250)),
    ("Grant filed a complaint, saying I had a personal grudge.", M("office", "day", [C("grant", 540, 1800, 0.8, expr="angry", pose="point", look=0.4)], cx=560), dict(flag="grudge.")),
    ("So the county sent a second inspector, the very next day,", W("steakkitchen", "day", [C("insp", 400, 1820, 0.8, expr="neutral", pose="hold", look=1)])),
    ("who found everything I found, plus mice in the flour.", F("steakkitchen", "day", C("insp", 540, 1820, 0.8, expr="disgust", pose="hold"), 1.8, 140), dict(hi=["mice"])),
    ("Grant's place stayed closed for three weeks.", I(dict(kind="calendar", s=0.95, month="MARCH", marks=[3, 10, 17, 24]), "#c8b49a", 1.08, 1000, 0.1, tod="day")),
    ("His buddies, though? They eat at Rosie's now,", W("restaurant", "night", [C("f1", 320, 1800, 0.78, expr="happy", look=1), C("f2", 760, 1800, 0.78, expr="happy", look=-1, flip=True)])),
    ("and they tip twenty-five percent.", I(dict(kind="money", s=1.4), "#5aa86a", 1.15, 1000, 0.08, tod="night")),

    # ───────── bridge ─────────
    ("Never mess with your waitress.", W("courtroom", "dusk", cy=1150)),
    ("You have no idea where she works on Monday.", shot("courtroom", "dusk", cam={"from": [540, 900, 1.5], "to": [540, 880, 1.65]})),
    ("Next, a babysitting job that was supposed to take one hour.", I(dict(kind="fridgeNote", s=0.8, lines=["Back in", "ONE hour!", "- Kim"]), "#e9c9a0", 1.1, 1000, 0.1, tod="day")),

    # ───────── CASE 2 · THE ONE-HOUR BABYSIT ─────────
    ("Ava is sixteen, and one Saturday morning, the neighbor knocks.", W("house", "day", [C("kim", 420, 1720, 0.62, expr="happy", look=1), C("ava", 680, 1730, 0.62, expr="neutral", look=-1, flip=True)], cy=1250),
     dict(new_take=True, flag_reset=True, case={"num": 2, "title": "The One-Hour Babysit"})),
    ("Can you watch the twins for one hour? Just one, I promise.", F("living", "day", C("kim", 540, 1800, 0.8, expr="happy", look=0.4, talking=True), 1.8, 140), dict(who="g", label="KIM")),
    ("Ava said sure. One hour, no big deal.", F("living", "day", C("ava", 540, 1820, 0.8, expr="happy", look=-0.3), 1.8, -130)),
    ("Kim stuck a little note on the fridge that said, back soon,", I(dict(kind="fridgeNote", s=0.8, lines=["Back in", "ONE hour!", "- Kim"]), "#e9c9a0", 1.1, 1000, 0.12, tod="day")),
    ("and then she drove off.", W("driveway", "day", [], [dict(kind="car", x=170, y=1640, s=0.7, col="#d64f8a")], cy=1300)),
    ("Noon came and went, then one o'clock,", I(dict(kind="clock", s=1.4, hour=1), "#e9c9a0", 1.08, 950, tod="day")),
    ("then a diaper, and a nap that nobody took.", W("living", "day", [C("ava", 760, 1820, 0.78, expr="scared", look=-1, flip=True)] + TWINS("happy", 220))),
    ("By dinner, Ava had made mac and cheese, twice,", M("kitchen", "dusk", [C("ava", 540, 1820, 0.8, expr="sad", look=0.3)], cx=560)),
    ("and there was still no sign of Kim.", W("driveway", "dusk", [C("ava", 380, 1830, 0.8, expr="sad", look=0.6)], cy=1300)),
    ("At nine thirty at night, the car finally pulls in.", W("driveway", "night", [], [dict(kind="car", x=170, y=1640, s=0.7, col="#d64f8a")], cy=1300)),
    ("Kim walks in with shopping bags from three different stores,", M("living", "night", [C("kim", 460, 1800, 0.8, expr="happy", look=0.4, pose="hold")], [dict(kind="bag", x=700, y=1650, s=0.4, cash=False, text="SPA", front=True)], cx=560), dict(flag="stores,")),
    ("hands Ava one twenty-dollar bill, and says,", I(dict(kind="money", s=1.3), "#4b3a5e", 1.15, 1000, 0.08, tod="night")),
    ("That's generous. You basically just watched TV.", F("living", "night", C("kim", 540, 1800, 0.8, expr="smug", look=0.4, talking=True), 1.8, 140), dict(who="g", label="KIM", flag="TV.")),
    ("Nine and a half hours, for twenty dollars.", I(dict(kind="fridgeNote", s=0.8, lines=["Back in", "!ONE hour!", "- Kim"]), "#4b3a5e", 1.3, 1000, 0.1, tod="night"), dict(hi=["twenty"])),
    ("So the next day, Ava's mom walked across the street with a bill.", M("house", "day", [C("avamom", 540, 1720, 0.66, expr="neutral", look=0.4, pose="hold")], cy=1250)),
    ("Fifteen an hour, minus the twenty. A hundred and twenty-two fifty.", I(SITBILL, "#6b4a7a", 1.1, 1000, 0.1, tod="day"), dict(hi=["fifteen"])),
    ("Kim laughed in her face, and said,", F("house", "day", C("kim", 540, 1720, 0.66, expr="happy", talking=True), 2.0, 130)),
    ("I'm not paying a teenager more than I make.", F("house", "day", C("kim", 540, 1720, 0.66, expr="smug", look=0.4, pose="crossed", talking=True), 2.2, 130), dict(who="g", label="KIM", flag="make.")),
    ("And she shut the door.", W("house", "day", [C("avamom", 380, 1720, 0.62, expr="shock", look=1)], cy=1250, fx=["shake"]), dict(flag="door.")),
    ("So, who's wrong here?", F("living", "day", C("ava", 540, 1820, 0.8, expr="sad"), 1.6, 330),
     dict(mood="question", vcard={"options": ["🛍️ KIM", "👩 AVA'S MOM", "🧒 AVA"], "label": "CASE 2 · THE ONE-HOUR BABYSIT", "hold": 2.2})),
    ("Now, the update.", W("street", "golden", cy=1250)),
    ("Two weeks later, it's the block party,", W("street", "golden", [C("avamom", 200, 1800, 0.7, expr="happy", look=1), C("kim", 540, 1800, 0.72, expr="happy"), C("kimhus", 880, 1800, 0.72, expr="happy", look=-1, flip=True)])),
    ("and Kim is telling everybody what a great neighbor she is,", F("street", "golden", C("kim", 540, 1800, 0.72, expr="happy", talking=True, pose="wave"), 1.8, 140), dict(flag="is,")),
    ("when one of the twins tugs her sleeve, and says, really loud,", M("street", "golden", [C("kim", 380, 1800, 0.78, expr="neutral", look=1), C("t1", 700, 1840, 0.5, expr="happy", look=-1, flip=True)])),
    ("Mommy, are you leaving us with Ava all day again?", F("street", "golden", C("t1", 540, 1840, 0.5, expr="happy", talking=True), 2.4, 110), dict(who="h", label="TWIN")),
    ("Like when you went to the spa?", F("street", "golden", C("t1", 540, 1840, 0.5, expr="happy", talking=True, look=0.4), 2.6, -110), dict(who="h", label="TWIN", hi=["spa?"])),
    ("Every single neighbor turned around.", W("street", "golden", [C("avamom", 200, 1800, 0.7, expr="shock", look=1), C("kim", 540, 1800, 0.72, expr="scared", sweat=True), C("kimhus", 880, 1800, 0.72, expr="shock", look=-1, flip=True)], fx=["shake"]), dict(mood="reveal", **HIT)),
    ("Including Kim's husband,", F("street", "golden", C("kimhus", 560, 1800, 0.72, expr="shock"), 2.2, 0, 0.1)),
    ("who thought she'd spent that Saturday helping her sister move.", F("street", "golden", C("kimhus", 560, 1800, 0.72, expr="angry", look=-0.5), 1.8, -130), dict(flag="move.")),
    ("Kim paid the full bill that night, in cash.", I(dict(kind="money", s=1.4), "#5aa86a", 1.15, 1000, 0.08, tod="night")),
    ("And Ava? She has a waiting list now,", F("living", "day", C("ava", 540, 1820, 0.8, expr="smug", look=0.3), 1.8, 130)),
    ("and a sign on her door. Fifteen an hour, paid up front.", I(dict(kind="sign", s=1.1, text="AVA SITS", sub="$15/hr · paid up front", col="#3a6a8a"), "#e9c9a0", 1.1, 1000, 0.1, tod="day"), dict(hi=["front."])),

    # ───────── bridge ─────────
    ("Twenty bucks, for a spa day. Come on, Kim.", W("courtroom", "dusk", cy=1150)),
    ("Okay. This next one is the diary from the start,", shot("courtroom", "dusk", cam={"from": [500, 1020, 1.4], "to": [560, 1000, 1.52]}, **GAVEL)),
    ("and it's a lot more complicated than you think.", I(dict(kind="diary", s=0.9), "#efe3c8", 1.1, 1000, 0.1, tod="day")),

    # ───────── CASE 3 · THE DIARY ─────────
    ("Mrs. Hale had taught fourth grade for twenty-two years,", W("classroom", "day", [C("hale", 760, 1800, 0.78, expr="neutral", pose="point", look=-1, flip=True)]),
     dict(new_take=True, flag_reset=True, case={"num": 3, "title": "The Diary"})),
    ("and she had one rule. No notes during math.", F("classroom", "day", C("hale", 560, 1800, 0.8, expr="neutral", look=0.3, talking=True), 1.8, 140)),
    ("Leo was the quiet kid, always writing in a little blue notebook.", M("classroom", "day", [C("leo", 540, 1830, 0.6, expr="sad", pose="hold", look=0.3)], [dict(DIARY, x=560, y=1600, s=0.2, rot=0.2)], z=1.7)),
    ("One Tuesday, she'd had enough.", F("classroom", "day", C("hale", 560, 1800, 0.8, expr="angry", look=-0.3), 2.0, -130)),
    ("She marched over, and took it right out of his hands,", M("classroom", "day", [C("leo", 360, 1830, 0.6, expr="scared", look=1), C("hale", 720, 1800, 0.8, expr="angry", pose="hold", look=-1, flip=True)])),
    ("and held it up, for the whole class.", W("classroom", "day", KIDS("happy") + [C("hale", 960, 1790, 0.78, expr="smug", pose="wave", look=-1, flip=True)])),
    ("Let's see what's more important than fractions.", F("classroom", "day", C("hale", 560, 1800, 0.8, expr="smug", look=0.3, pose="hold", talking=True), 1.8, 140), dict(who="g", label="MRS. HALE", flag="fractions.")),
    ("The kids laughed.", W("classroom", "day", KIDS("happy")), dict(flag="laughed.")),
    ("Leo went completely white.", F("classroom", "day", C("leo", 540, 1830, 0.6, expr="scared"), 2.6, 0, 0.1, bgOpts={"desks": False})),
    ("She flipped to the last page, and started reading.", I(dict(kind="diary", s=0.9, open=True, write=True, lines=PAGE), "#efe3c8", 1.1, 1000, 0.1, tod="day")),
    ("Mom says we can't tell anyone, we sleep in the car.", I(dict(kind="diary", s=0.9, open=True, lines=PAGE), "#e0d2b4", 1.3, 1000, 0.12, tod="day"), dict(mood="reveal", hi=["car."], **HIT)),
    ("Nobody laughed after that.", W("classroom", "day", KIDS("sad"))),
    ("Mrs. Hale closed the notebook, and gave it back, without a word.", F("classroom", "day", C("hale", 560, 1800, 0.8, expr="sad"), 1.8, 130)),
    ("That night, she drove around town for two hours,", W("street", "night", [C("hale", 760, 1820, 0.78, expr="sad", look=-1, flip=True)])),
    ("until she found their car, behind the grocery store,", W("street", "night", [], [dict(kind="car", x=420, y=1500, s=0.75, col="#7a7f88")], cy=1300)),
    ("with a blanket taped over the back window.", F("street", "night", C("hale", 540, 1820, 0.8, expr="cry"), 1.8, -130)),
    ("By Friday, Leo and his mom had a room at a family shelter,", W("house", "day", [C("lmom", 420, 1720, 0.66, expr="cry", look=1), C("leo", 660, 1740, 0.5, expr="neutral", look=-1, flip=True)], cy=1250)),
    ("and his mom had a job in the school cafeteria.", F("kitchen", "day", C("lmom2", 540, 1800, 0.8, expr="happy", look=0.3), 1.7, 140), dict(hi=["job"])),
    ("But Leo won't talk to Mrs. Hale anymore.", M("classroom", "day", [C("leo", 340, 1830, 0.6, expr="angry", pose="crossed", look=-1, flip=True), C("hale", 740, 1800, 0.8, expr="sad", look=-1, flip=True)])),
    ("He says she told the whole class his biggest secret.", F("classroom", "day", C("leo", 540, 1830, 0.6, expr="angry", pose="crossed"), 2.4, 110, bgOpts={"desks": False}), dict(flag="secret.")),
    ("And his mom says, she saved our lives.", F("kitchen", "day", C("lmom2", 540, 1800, 0.8, expr="cry"), 1.8, -130), dict(hi=["saved"])),
    ("So, who's wrong here?", F("classroom", "day", C("hale", 560, 1800, 0.8, expr="sad"), 1.6, 330),
     dict(mood="question", vcard={"options": ["👩‍🏫 MRS. HALE", "👦 LEO", "🤷 NOBODY"], "label": "CASE 3 · THE DIARY", "hold": 2.2})),
    ("Now, the update. And it's a big one.", W("classroom", "golden", cy=1250)),
    ("Some parents heard what happened, and went to the principal.", M("office", "day", [C("principal", 540, 1800, 0.8, expr="neutral", look=0.4)], cx=560)),
    ("They wanted Mrs. Hale suspended, for reading a child's diary.", F("office", "day", C("principal", 540, 1800, 0.8, expr="sad", look=0.3), 1.8, 140), dict(flag="suspended,")),
    ("At the school board meeting, she stood up, and said,", W("meeting", "day", [C("hale", 260, 1800, 0.78, expr="sad", look=1)], cy=1220, bgOpts={"slide": "SCHOOL BOARD"})),
    ("They're right. I never should have read it.", F("meeting", "day", C("hale", 420, 1800, 0.8, expr="sad", talking=True, look=0.4), 1.8, 140, bgOpts={"slide": "SCHOOL BOARD"}), dict(who="g", label="MRS. HALE")),
    ("But I'm not sorry that I know.", F("meeting", "day", C("hale", 420, 1800, 0.8, expr="cry", talking=True, look=0.4), 2.0, 140, bgOpts={"slide": "SCHOOL BOARD"}), dict(who="g", label="MRS. HALE", hi=["know."])),
    ("Then somebody in the back row stood up.", W("meeting", "day", [C("lmom", 760, 1800, 0.76, expr="neutral", look=-1, flip=True)], cy=1220, bgOpts={"slide": "SCHOOL BOARD"})),
    ("It was Leo.", F("meeting", "day", C("leo", 600, 1830, 0.6, expr="neutral"), 2.6, 0, 0.1, bgOpts={"slide": "SCHOOL BOARD"}), dict(mood="reveal")),
    ("He walked up front, and handed her the blue notebook.", I(dict(kind="diary", s=0.9), "#efe3c8", 1.1, 1000, 0.1, tod="day")),
    ("There was one new page.", I(dict(kind="diary", s=0.9, open=True, write=True, lines=["Mrs. Hale", "found us.", "I'm not mad", "anymore."]), "#efe3c8", 1.1, 1000, 0.1, tod="day")),
    ("Mrs. Hale found us. I'm not mad anymore.", I(dict(kind="diary", s=0.9, open=True, lines=["Mrs. Hale", "found us.", "I'm not mad", "anymore."]), "#e9d7a8", 1.3, 1000, 0.12, tod="golden"), dict(who="h", label="LEO", hi=["mad"])),
    ("They have their own apartment now,", W("house", "golden", [C("lmom", 420, 1720, 0.66, expr="happy", look=1), C("leo", 660, 1740, 0.5, expr="happy", look=-1, flip=True)], cy=1250)),
    ("and Mrs. Hale kept her job.", F("classroom", "golden", C("hale", 560, 1800, 0.8, expr="happy"), 1.8, 130)),

    # ───────── bridge ─────────
    ("Honestly? I go back and forth on that one.", W("courtroom", "dusk", cy=1150)),
    ("So let's lighten things up, with a road trip,", shot("courtroom", "dusk", cam={"from": [540, 900, 1.5], "to": [540, 880, 1.65]})),
    ("and the friend who wouldn't pay for gas.", W("gasstation", "golden", cy=1150)),

    # ───────── CASE 4 · THE GAS MONEY ─────────
    ("Sam drove four friends up to a lake cabin, five hours each way.", W("driveway", "golden", [C("sam", 700, 1830, 0.78, expr="happy", look=-1, flip=True)], [dict(kind="car", x=170, y=1640, s=0.7, col="#3f6fb5")]),
     dict(new_take=True, flag_reset=True, case={"num": 4, "title": "The Gas Money"})),
    ("Gas was about a hundred and twenty, round trip,", I(FUEL, "#8fb9d9", 1.1, 1000, 0.1, tod="day")),
    ("so they agreed to split it, twenty-four bucks each.", W("driveway", "golden", [C("jo", 200, 1820, 0.72, expr="happy", look=1), C("sam", 540, 1830, 0.74, expr="happy"), C("eli", 880, 1820, 0.72, expr="happy", look=-1, flip=True)])),
    ("Everybody paid, except Brooke.", F("driveway", "golden", C("brooke", 540, 1820, 0.8, expr="smug", look=0.4), 1.8, 140)),
    ("You were driving up there anyway. I'm basically luggage.", F("driveway", "golden", C("brooke", 540, 1820, 0.8, expr="smug", look=0.4, pose="crossed", talking=True), 1.9, 140), dict(who="h", label="BROOKE", flag="luggage.")),
    ("Sam let it go.", F("driveway", "golden", C("sam", 540, 1830, 0.8, expr="neutral", look=-0.3), 1.8, -130)),
    ("All weekend, Brooke ate everybody's snacks,", M("living", "golden", [C("brooke", 540, 1820, 0.8, expr="happy", look=0.3, pose="hold")], [dict(kind="bag", x=700, y=1650, s=0.35, cash=False, text="CHIPS", front=True)], cx=560), dict(flag="snacks,")),
    ("took the only bedroom with a lock,", W("bedroom", "night", [C("brooke", 540, 1820, 0.8, expr="smug", look=0.2)])),
    ("and complained the lake was too cold.", F("living", "day", C("brooke", 540, 1820, 0.8, expr="disgust", talking=True), 1.8, 140), dict(flag="cold.")),
    ("Then, on the drive home, she says,", W("street", "dusk", [], [dict(kind="car", x=540, y=1500, s=0.75, col="#3f6fb5")], cy=1300)),
    ("Can you drop me at my place? It's on the way.", F("street", "dusk", C("brooke", 540, 1820, 0.8, expr="happy", look=0.4, talking=True), 1.8, 140), dict(who="h", label="BROOKE")),
    ("It was not on the way. It was forty minutes the other direction.", I(dict(kind="badge", s=1.1, text="+40 MIN", col="#b3261e"), "#8fb9d9", 1.1, 1000, 0.1, tod="dusk"), dict(flag="direction.")),
    ("So Sam pulls into a gas station,", W("gasstation", "dusk", [], [dict(kind="car", x=760, y=1640, s=0.7, col="#3f6fb5", flip=True)], cy=1300)),
    ("turns around, and says,", F("gasstation", "dusk", C("sam", 540, 1830, 0.8, expr="neutral", look=0.4), 1.8, 140)),
    ("Gas money now, and I'll take you all the way to your door.", F("gasstation", "dusk", C("sam", 540, 1830, 0.8, expr="neutral", look=0.4, talking=True), 1.9, -140), dict(who="m", label="SAM")),
    ("Brooke just laughs.", F("gasstation", "dusk", C("brooke", 540, 1820, 0.8, expr="happy", talking=True), 1.8, 140)),
    ("Or what? You're gonna leave me here?", F("gasstation", "dusk", C("brooke", 540, 1820, 0.8, expr="smug", look=0.4, pose="crossed", talking=True), 2.0, 140), dict(who="h", label="BROOKE", flag="here?")),
    ("So he did.", W("gasstation", "dusk", [C("brooke", 300, 1820, 0.78, expr="shock", look=1, pose="hold")], [dict(kind="bag", x=420, y=1700, s=0.3, cash=False, text="CHIPS", front=True)], fx=["shake"]), dict(mood="reveal", **HIT)),
    ("He left her there, with her suitcase and a bag of chips,", F("gasstation", "dusk", C("brooke", 540, 1820, 0.8, expr="angry", pose="fist"), 1.8, -130)),
    ("twenty miles from home.", W("gasstation", "night", cy=1150), dict(hi=["twenty"])),
    ("So, who's wrong here?", F("street", "night", C("sam", 540, 1830, 0.8, expr="sad"), 1.6, 330),
     dict(mood="question", vcard={"options": ["💅 BROOKE", "🚗 SAM", "👥 THE FRIENDS"], "label": "CASE 4 · THE GAS MONEY", "hold": 2.2})),
    ("Now, the update.", W("house", "day", cy=1050)),
    ("The next morning, somebody knocks on Sam's door.", W("house", "day", [C("bdad", 540, 1720, 0.66, expr="neutral")], cy=1250)),
    ("It's Brooke's dad.", F("house", "day", C("bdad", 540, 1720, 0.66, expr="neutral"), 2.2, 120)),
    ("Sam figures he's about to get yelled at.", F("living", "day", C("sam", 540, 1830, 0.8, expr="scared", sweat=True), 1.8, -130)),
    ("Instead, her dad holds out sixty dollars, and says,", I(dict(kind="money", s=1.4), "#e9c9a0", 1.15, 1000, 0.08, tod="day")),
    ("She told me you made her pay for gas.", F("house", "day", C("bdad", 540, 1720, 0.66, expr="neutral", talking=True), 2.2, 120), dict(who="o", label="BROOKE'S DAD")),
    ("She didn't tell me she was the only one who didn't.", F("house", "day", C("bdad", 540, 1720, 0.66, expr="disgust", talking=True), 2.2, -120), dict(who="o", label="BROOKE'S DAD", flag="didn't.")),
    ("Then he made Brooke pay him back, for his gas.", M("living", "day", [C("bdad", 330, 1800, 0.8, expr="smug", look=1, pose="hips"), C("brooke", 770, 1820, 0.8, expr="sad", look=-1, flip=True)]), dict(hi=["his"])),
    ("Brooke wasn't invited on the next trip.", W("driveway", "golden", [C("jo", 200, 1820, 0.72, expr="happy", look=1), C("sam", 540, 1830, 0.74, expr="happy"), C("eli", 880, 1820, 0.72, expr="happy", look=-1, flip=True)])),
    ("But her dad was. He brought the snacks.", F("driveway", "golden", C("bdad", 540, 1800, 0.8, expr="happy", pose="hold"), 1.8, 130)),

    # ───────── bridge ─────────
    ("Twenty-four dollars. That's all it would have cost her.", W("courtroom", "dusk", cy=1150)),
    ("Okay, last case of the night,", shot("courtroom", "dusk", cam={"from": [500, 1020, 1.4], "to": [560, 1000, 1.52]}, **GAVEL)),
    ("and it starts in the shower.", W("bathroom", "day", cy=900)),

    # ───────── CASE 5 · THE LANDLORD'S KEY ─────────
    ("Maya was in the shower, on a Tuesday morning,", W("bathroom", "day", [C("maya_t", 860, 1800, 0.78, expr="neutral", look=-1, flip=True)], cy=1250),
     dict(new_take=True, flag_reset=True, case={"num": 5, "title": "The Landlord's Key"})),
    ("when she heard footsteps in her kitchen.", F("bathroom", "day", C("maya_t", 860, 1800, 0.8, expr="scared", look=-1, flip=True), 1.9, -130)),
    ("She stepped out, and there he was.", W("kitchen", "day", [C("maya_t", 300, 1820, 0.78, expr="scared", look=1), C("pike", 780, 1800, 0.8, expr="neutral", look=-1, flip=True)])),
    ("Mr. Pike, her landlord, standing by her fridge.", F("kitchen", "day", C("pike", 560, 1800, 0.8, expr="smug", pose="hips"), 1.8, 130), dict(flag="fridge.")),
    ("Relax. Just checking the smoke alarm.", F("kitchen", "day", C("pike", 560, 1800, 0.8, expr="smug", pose="hips", look=-0.4, talking=True), 1.9, -130), dict(who="m", label="MR. PIKE")),
    ("The smoke alarm was fine.", I(dict(kind="smokealarm", s=1.0), "#e8e2d4", 1.1, 1000, 0.1, tod="day")),
    ("And it was the third time that month.", I(dict(kind="calendar", s=0.95, month="MARCH", marks=[4, 11, 19]), "#e9d7a8", 1.08, 1000, 0.1, tod="day"), dict(flag="third")),
    ("So that Saturday, Maya changed the locks.", M("hallway", "day", [C("maya", 540, 1820, 0.8, expr="angry", pose="fist", look=0.2)], cx=560)),
    ("Forty bucks, and one shiny key, just for her.", I(dict(kind="keys", n=1, shiny=True, s=1.2), "#cfe0ea", 1.08, 1050, 0.1, tod="day"), dict(hi=["shiny"])),
    ("On Monday, there was a note taped to her door.", shot("hallway", "day", bgOpts={"note": True}, cam={"from": [540, 800, 1.3], "to": [540, 700, 1.6]})),
    ("Changing the locks breaks your lease.", I(dict(kind="note", s=0.95, lines=["Changing the", "locks BREAKS", "your lease.", "", "- Pike"], hand=False), "#e8dcc4", 1.1, 1000, 0.1, tod="day")),
    ("Give me a key, or you're out in thirty days.", I(dict(kind="note", s=0.95, lines=["Give me a key", "or you're OUT", "", "!30 DAYS", ""], hand=False), "#e0d2b4", 1.3, 1000, 0.12, tod="day"), dict(flag="days.", hi=["thirty"])),
    ("Maya didn't give him a key.", F("hallway", "day", C("maya", 540, 1820, 0.8, expr="smug", pose="crossed"), 1.8, 130)),
    ("Instead, she knocked on every door in the building.", W("hallway", "day", [C("maya", 400, 1820, 0.78, expr="neutral", pose="fist", look=1)])),
    ("And the old lady in 2B went pale.", F("hallway", "day", C("ruth", 760, 1800, 0.78, expr="scared", look=-0.4), 1.8, -130)),
    ("He came in while I was asleep.", F("hallway", "day", C("ruth", 760, 1800, 0.78, expr="cry", look=-0.5, talking=True), 2.0, -130), dict(who="g", label="RUTH", flag="asleep.")),
    ("By Friday, six tenants had changed their locks.", I(dict(kind="keys", n=6, s=1.05), "#6b4a7a", 1.08, 1050, 0.1, tod="day"), dict(hi=["six"])),
    ("So Mr. Pike filed to evict Maya, for turning his building against him.", M("hallway", "day", [C("pike", 540, 1800, 0.8, expr="angry", pose="point", look=0.4)], cx=560), dict(flag="evict")),
    ("Even her own mom told her, just give the man a key.", F("living", "golden", C("mmom", 540, 1800, 0.8, expr="disgust", pose="shrug", talking=True), 1.8, 130)),
    ("So, who's wrong here?", F("living", "golden", C("maya", 540, 1820, 0.8, expr="sad"), 1.6, 330),
     dict(mood="question", vcard={"options": ["🔑 MR. PIKE", "🚿 MAYA", "👩 HER MOM"], "label": "CASE 5 · THE LANDLORD'S KEY", "hold": 2.2})),
    ("Now, the update.", W("courtroom", "day", [C("judge", 540, 1500, 0.55, expr="neutral")], cy=1150)),
    ("Maya brought one thing to the eviction hearing.", M("courtroom", "day", [C("maya", 400, 1900, 0.8, expr="neutral", pose="hold", look=1)], cx=520, cy=1400)),
    ("Ruth's kitchen calendar.", I(dict(kind="calendar", s=0.95, month="MARCH", marks=[2, 4, 9, 11, 15, 19, 23, 27]), "#e9d7a8", 1.1, 1000, 0.1, tod="day")),
    ("Every time Mr. Pike walked in without knocking,", I(dict(kind="calendar", s=0.95, month="APRIL", marks=[1, 5, 8, 12, 14, 20, 22, 26, 29]), "#e0d2b4", 1.2, 1000, 0.1, tod="day")),
    ("Ruth had circled the day, for two whole years.", F("courtroom", "day", C("ruth", 540, 1900, 0.8, expr="smug"), 1.7, 130)),
    ("Forty-one times.", F("courtroom", "day", C("pike", 540, 1900, 0.8, expr="shock", sweat=True), 2.4, 0, 0.12, fx=["shake"]), dict(mood="reveal", hi=["forty-one"], **HIT)),
    ("In their state, a landlord has to give twenty-four hours' notice.", I(dict(kind="badge", s=1.1, text="24 HRS NOTICE", col="#2f4f7f"), "#8fb9d9", 1.1, 1000, 0.1, tod="day")),
    ("The judge threw out the eviction in four minutes,", shot("courtroom", "day", props=[dict(kind="gavel", x=540, y=1050, s=1.4, front=True, rot=-0.2)], bgOpts={"nogavel": True}, cam={"from": [540, 1020, 1.35], "to": [540, 1000, 1.5]}, fx=["shake"]), CLUNK),
    ("and fined Mr. Pike for every one of those visits.", F("courtroom", "day", C("pike", 540, 1900, 0.8, expr="cry"), 1.8, -130)),
    ("He sold the building that summer.", W("street", "golden", cy=1250)),
    ("And the new owner's very first letter to the tenants said,", M("hallway", "golden", [C("maya", 400, 1820, 0.8, expr="happy", pose="hold", look=1), C("ruth", 740, 1800, 0.78, expr="happy", look=-1, flip=True)])),
    ("We will always knock first.", I(dict(kind="note", s=0.95, lines=["We will", "ALWAYS", "knock first.", "", "- Management"], hand=False), "#cfe0ea", 1.2, 1000, 0.1, tod="golden"), dict(hi=["knock"])),

    # ───────── closing ─────────
    ("So that's tonight's docket.", W("courtroom", "dusk", cy=1150)),
    ("Five cases, five people who should have known better.", shot("courtroom", "dusk", cam={"from": [540, 1020, 1.35], "to": [540, 1000, 1.5]}, **GAVEL)),
    ("Now it's your turn.", shot("courtroom", "dusk", cam={"from": [540, 900, 1.5], "to": [540, 880, 1.7]})),
]

STORY = {
    "slug": "court_2026-12-06", "engine": "ink", "landscape": True, "style": "stick", "title": "Court Session",
    "voices": {"n": {"af_heart": 0.5, "af_nicole": 0.5}, "h": {"af_bella": 0.7, "af_sarah": 0.3}, "g": {"af_sarah": 0.6, "bf_emma": 0.4},
               "m": {"am_michael": 0.6, "am_onyx": 0.4}, "o": {"bm_george": 0.7, "am_onyx": 0.3}},
    "speed": {"n": 1.24, "h": 1.2, "g": 1.2, "m": 1.2, "o": 1.2},
    "pitch": {"n": -0.6, "h": 0.8, "g": 0.0, "m": -0.3, "o": -0.8}, "directed": True,
    "brand": {"name": "Do The Do", "handle": "dothado"}, "cast": CAST, "music_style": "cine", "music_seed": 26,
    "captionColor": "#ffe7a3", "accent": "#e86a5a", "lines": [], "threads": [],
    "verdict": {"question": "WHO WAS WORST?", "options": ["1 · GRANT", "2 · KIM", "3 · MRS. HALE", "4 · BROOKE", "5 · MR. PIKE"], "cta": "COMMENT YOUR VERDICT 👇", "dur": 4.0,
                "line": {"who": "n", "text": "Who was the worst? Tell me in the comments.", "mood": "question"}},
}
for text, sh, *rest in L:
    extra = dict(rest[0]) if rest else {}
    extra.setdefault("gap", 0.26 if text.endswith((".", "?")) else 0.14)
    STORY["lines"].append(dict(text=text, shot=sh, **extra))

if __name__ == "__main__":
    build(STORY)
