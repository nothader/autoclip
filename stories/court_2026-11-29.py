"""Original stories (fiction, written for Do The Do): 'Court Session' #1 — five verdict stories, landscape long-form."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from sf.build import build  # noqa: E402

CAST = {
    # case 1 — the wedding dress
    "me": dict(skin="#e8b48c", hair="long", hairColor="#5a3522", outfit="hoodie", outfitColor="#3f8f8a", eyeColor="#5a3a1a", seed=61),
    "sis": dict(skin="#f2c6a0", hair="wavy", hairColor="#e3b45a", outfit="blouse", outfitColor="#e58fb0", earrings=True, seed=62),
    "mom": dict(skin="#f0c09c", hair="bob", hairColor="#7a5a48", outfit="blouse", outfitColor="#7d5ba6", earrings=True, seed=63),
    "gran": dict(skin="#f2c8a8", hair="bun", hairColor="#e6e6e6", outfit="shirt", outfitColor="#b5838d", glasses=True, age="old", seed=64),
    "dad": dict(skin="#e0ac7e", hair="short", hairColor="#4a3a30", outfit="shirt", outfitColor="#5f7f9f", mustache=True, seed=65),
    # case 2 — the one dollar will
    "ben": dict(skin="#e0ac7e", hair="short", hairColor="#3b2a20", outfit="hoodie", outfitColor="#4f7a5a", eyeColor="#3e2a1e", seed=11),
    "carol": dict(skin="#f2c6a0", hair="bob", hairColor="#e0b25a", outfit="blouse", outfitColor="#c0392b", earrings=True, seed=22),
    "rick": dict(skin="#f0bc98", hair="grey", hairColor="#9aa0a6", outfit="suit", outfitColor="#2f3e5c", mustache="#8d8d8d", seed=33),
    "grandpa": dict(skin="#f0c3a0", hair="grey", hairColor="#eeeeee", outfit="shirt", outfitColor="#8d6e4f", beard="#f5f5f5", age="old", glasses=True, seed=44),
    "lawyer": dict(skin="#8d5a3b", hair="short", hairColor="#1f1612", outfit="suit", outfitColor="#22252b", glasses=True, seed=55),
    "judge": dict(skin="#c68a5c", hair="grey", hairColor="#d8d8d8", outfit="suit", outfitColor="#151518", glasses=True, seed=56),
    # case 3 — the cones
    "nina": dict(skin="#c68a5c", hair="curly", hairColor="#2a1a12", outfit="tshirt", outfitColor="#d9774b", seed=71),
    "gary": dict(skin="#f0bc98", hair="bald", hairColor="#8a6a50", outfit="shirt", outfitColor="#6f8f4f", mustache="#8a6a50", hat="cap", hatColor="#2f4f7f", seed=72),
    "driver": dict(skin="#8d5a3b", hair="short", hairColor="#1f1612", outfit="overalls", outfitColor="#f2b134", hat="cap", hatColor="#e86a5a", beard="#1f1612", seed=73),
    # case 4 — the presentation
    "priya": dict(skin="#b97a4f", hair="ponytail", hairColor="#1d1412", outfit="blouse", outfitColor="#3f6fb5", earrings=True, seed=81),
    "dana": dict(skin="#f2c6a0", hair="bob", hairColor="#d9b46a", outfit="suit", outfitColor="#4a4a52", seed=82),
    "director": dict(skin="#e0ac7e", hair="grey", hairColor="#b0b0b0", outfit="suit", outfitColor="#2b3a55", glasses=True, seed=83),
    # case 6 — the spare key
    "lena": dict(skin="#e8b48c", hair="long", hairColor="#2a1a12", outfit="shirt", outfitColor="#c46a7a", earrings=True, seed=101),
    "tyler": dict(skin="#f0bc98", hair="spiky", hairColor="#c9a054", outfit="tshirt", outfitColor="#3f8f4f", seed=102),
    "husband": dict(skin="#c68a5c", hair="short", hairColor="#1f1612", outfit="hoodie", outfitColor="#5f6f8f", beard="#1f1612", seed=103),
    # case 5 — the birthday bill
    "maya": dict(skin="#ffd9bf", hair="bun", hairColor="#3a2418", outfit="blouse", outfitColor="#2f8f6f", earrings=True, seed=91),
    "jess": dict(skin="#f2c6a0", hair="wavy", hairColor="#b8442c", outfit="blouse", outfitColor="#d64f8a", earrings=True, seed=92),
    "mia": dict(skin="#8d5a3b", hair="bob", hairColor="#1f1612", outfit="tshirt", outfitColor="#e0a83a", seed=93),
    "waiter": dict(skin="#e0ac7e", hair="short", hairColor="#2a1a12", outfit="apron", outfitColor="#222", seed=94),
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
GOWN = dict(outfit="gown", outfitColor="#fbf7ef", hair="bun", veil=True)
CHAIR = dict(kind="gavel", x=880, y=1000, s=0.8)

L = [
    # ───────── cold open: the hook ─────────
    ("She sold my grandma's handmade wedding dress,", I(dict(kind="dress", s=0.78), "#5b3f6e", 1.08, 990, -0.06), dict(mood="tense")),
    ("to my little sister,", F("church", "golden", C("sis", 560, 1900, 0.9, expr="smug", look=0.4, **GOWN), 1.7, 160)),
    ("for a hundred dollars.", I(dict(kind="money", s=1.5), "#6b4a7a", 1.25, 1000, -0.1), dict(hi=["hundred"])),
    ("And that's not even the worst one tonight.", W("courtroom", "dusk", cy=1120), dict(mood="reveal")),
    ("Welcome to Court Session.", shot("courtroom", "dusk", cam={"from": [540, 900, 1.5], "to": [540, 880, 1.65]})),
    ("Six stories, and six verdicts.", shot("courtroom", "dusk", props=[dict(kind="gavel", x=540, y=1050, s=1.4, front=True)], bgOpts={"nogavel": True}, cam={"from": [540, 1020, 1.35], "to": [560, 1000, 1.5]})),
    ("And tonight, you're the judge.", W("courtroom", "dusk", cy=1180, fx=["shake"]), dict(sfx=[{"type": "clunk", "at": 0.2, "gain": 1.0}])),
    ("Let's start with that dress.", I(dict(kind="dress", s=0.78), "#7a5a8a", 1.08, 990)),

    # ───────── CASE 1 · THE WEDDING DRESS ─────────
    ("My grandma sewed for a living, for fifty years.", W("living", "golden", [C("gran", 380, 1800, 0.8, expr="happy", look=1)], [dict(kind="dress", x=820, y=1360, s=0.55)], lightFrom="left"),
     dict(new_take=True, flag_reset=True, case={"num": 1, "title": "The Wedding Dress"})),
    ("And when I got engaged, she told me,", M("living", "golden", [C("gran", 330, 1800, 0.8, expr="happy", look=1), C("me", 760, 1830, 0.8, expr="happy", look=-1, flip=True)], lightFrom="left")),
    ("Don't you dare buy a dress. I'm making yours.", F("living", "golden", C("gran", 420, 1800, 0.8, expr="happy", look=0.6, talking=True), 1.75, 140, lightFrom="left"), dict(who="g", label="GRANDMA")),
    ("It took her a whole year,", I(dict(kind="clock", s=1.4, hour=2), "#e9b872", 1.08, 950, tod="golden")),
    ("and she sewed the lace from her own wedding into the sleeves.", I(dict(kind="dress", s=1.0), "#e0a96d", 1.3, 760, 0.15, tod="golden")),
    ("Then my fiancé got a job overseas,", M("bedroom", "day", [C("me", 540, 1830, 0.8, expr="neutral", pose="phone", look=0.3)])),
    ("so we pushed the wedding back a year,", F("bedroom", "day", C("me", 520, 1830, 0.8, expr="sad", look=-0.3), 1.6, -120)),
    ("and I left the dress at my mom's place, because she had the bigger closet.", W("living", "day", [C("mom", 420, 1800, 0.8, expr="happy", look=1), C("me", 780, 1830, 0.78, expr="neutral", look=-1, flip=True)], [dict(kind="dress", x=620, y=1380, s=0.5)])),
    ("Big mistake.", F("living", "dusk", C("mom", 520, 1800, 0.8, expr="smug", look=-0.5), 1.9, -120)),
    ("Because my sister had tried it on once, as a joke,", W("living", "dusk", [C("sis", 420, 1800, 0.8, expr="happy", look=0.8, **GOWN), C("mom", 780, 1800, 0.78, expr="happy", look=-1, flip=True)])),
    ("and my mom had said, it fits you better anyway.", F("living", "dusk", C("mom", 780, 1800, 0.78, expr="smug", look=-1, flip=True, talking=True), 1.8, -140), dict(flag="anyway.")),
    ("Last month, I'm scrolling at midnight,", M("bedroom", "night", [C("me", 460, 1830, 0.8, expr="neutral", pose="phone", look=0.3)], cx=520)),
    ("and there it is.", I(dict(kind="phoneHand", s=0.72, skin="#e8b48c", hairColor="#e3b45a"), "#4b3a5e", 1.1, 1000, 0.15, tod="night")),
    ("My little sister, walking down the aisle,", W("church", "golden", [C("sis", 500, 1760, 0.62, expr="happy", **GOWN), C("dad", 700, 1770, 0.6, expr="happy", flip=True)], cy=1250)),
    ("in my dress.", F("bedroom", "night", C("me", 540, 1830, 0.8, expr="shock"), 2.6, 0, 0.12, fx=["shake"]), dict(mood="reveal", hi=["my"], flag="dress.", **HIT)),
    ("And they'd cut off the lace sleeves.", I(dict(kind="dress", s=1.0), "#4a3a5a", 1.25, 760, 0.1, tod="night"), dict(flag="sleeves.")),
    ("So I text the family group chat,", M("bedroom", "night", [C("me", 330, 1830, 0.8, expr="angry", pose="phone", look=0.3)], cx=520), dict(th="t1")),
    ("and my mom answers, like it's nothing.", M("bedroom", "night", [C("me", 330, 1830, 0.8, expr="disgust", pose="phone", look=0.3)], cx=500, z=1.5), dict(th_end="t1")),
    ("You weren't using it, and she needed something by Saturday.", F("living", "night", C("mom", 520, 1800, 0.8, expr="smug", look=0.4, talking=True), 1.8, 130), dict(who="g", label="MOM")),
    ("A hundred dollars, for a year of my grandma's life.", I(dict(kind="money", s=1.4), "#6b4a7a", 1.2, 1000, -0.08), dict(hi=["year"])),
    ("So, who's wrong here?", F("bedroom", "night", C("me", 540, 1830, 0.8, expr="sad"), 1.6, 330),
     dict(mood="question", vcard={"options": ["👩 MOM", "👰 SISTER", "🙋 ME"], "label": "CASE 1 · THE WEDDING DRESS", "hold": 2.2})),
    ("Hold that thought, because here's the update.", W("dining", "dusk", [C("mom", 260, 1700, 0.72, expr="neutral", look=1), C("sis", 540, 1720, 0.72, expr="smug"), C("gran", 820, 1700, 0.72, expr="neutral", look=-1, flip=True)], cy=1240)),
    ("Grandma found out at Sunday dinner.", F("dining", "dusk", C("gran", 820, 1700, 0.72, expr="sad", look=-1, flip=True), 1.9, -150)),
    ("She didn't yell.", F("dining", "dusk", C("gran", 820, 1700, 0.72, expr="neutral", look=-1, flip=True), 2.1, -150, 0.05)),
    ("She just put her fork down,", F("dining", "dusk", C("gran", 820, 1700, 0.72, expr="angry", look=-1, flip=True), 1.7, -150, 0.05)),
    ("and asked my sister where the sleeves were.", M("dining", "dusk", [C("sis", 540, 1720, 0.72, expr="scared", look=0.6)], cx=600, z=1.6)),
    ("She said she threw them out.", F("dining", "dusk", C("sis", 540, 1720, 0.72, expr="smug", look=0.4), 2.0, 140), dict(flag="out.")),
    ("So Grandma stood up, got her coat, and said,", W("dining", "dusk", [C("gran", 760, 1720, 0.74, expr="angry", look=-1, flip=True), C("mom", 300, 1700, 0.72, expr="shock", look=1)], cy=1240)),
    ("I'll be at my granddaughter's. Don't call.", F("dining", "dusk", C("gran", 760, 1720, 0.74, expr="angry", look=-1, flip=True, talking=True), 1.9, -140), dict(who="g", label="GRANDMA")),
    ("She's making me a brand new dress,", W("living", "golden", [C("gran", 360, 1800, 0.8, expr="happy", look=1), C("me", 780, 1830, 0.8, expr="cry", look=-1, flip=True)], [dict(kind="dress", x=570, y=1400, s=0.5)], lightFrom="left")),
    ("and this time, it's staying at my place.", F("living", "golden", C("me", 760, 1830, 0.8, expr="happy", look=-0.6, flip=True), 1.7, -130, lightFrom="left")),

    # ───────── bridge ─────────
    ("A hundred bucks for a family heirloom. Wow.", W("courtroom", "dusk", cy=1150)),
    ("Okay, next case is about money too,", shot("courtroom", "dusk", props=[dict(kind="gavel", x=540, y=1050, s=1.4, front=True)], bgOpts={"nogavel": True}, cam={"from": [500, 1020, 1.4], "to": [560, 1000, 1.52]})),
    ("except this time, the family thought they'd won.", I(dict(kind="envelope", s=1.2, front=True, skin="#8d5a3b"), "#5b4636", 1.1, 1080)),

    # ───────── CASE 2 · THE ONE DOLLAR WILL ─────────
    ("At the reading of Grandpa Walt's will,", W("lawoffice", "dusk", [C("lawyer", 540, 1680, 0.66), C("carol", 250, 1850, 0.8, expr="smug", look=1), C("rick", 830, 1850, 0.8, expr="smug", look=-1, flip=True)], cy=1260),
     dict(new_take=True, flag_reset=True, mood="tense", case={"num": 2, "title": "The One Dollar Will"})),
    ("the whole family is smiling.", M("lawoffice", "dusk", [C("carol", 330, 1850, 0.85, expr="happy", look=1), C("rick", 760, 1870, 0.85, expr="smug", look=-1, flip=True)], cy=1300, lightFrom="left")),
    ("Except Ben.", F("lawoffice", "dusk", C("ben", 540, 1850, 0.85, expr="sad", look=-0.6), 1.8, 130)),
    ("Ben's the grandson who actually showed up.", W("living", "golden", [C("grandpa", 360, 1800, 0.8, expr="happy", look=1), C("ben", 770, 1820, 0.8, expr="happy", look=-1, flip=True)], lightFrom="left")),
    ("Every Sunday, for six years,", I(dict(kind="clock", s=1.4, hour=2), "#e9b872", 1.08, 950, tod="golden")),
    ("he drove two hours, just to play cards with his grandpa,", M("living", "golden", [C("grandpa", 360, 1800, 0.8, expr="happy", look=1, talking=True), C("ben", 770, 1820, 0.8, expr="happy", look=-1, flip=True)], lightFrom="left")),
    ("while his aunt Carol and uncle Rick sent one card, at Christmas.", M("lawoffice", "dusk", [C("carol", 330, 1850, 0.85, expr="smug", look=1), C("rick", 760, 1870, 0.85, expr="neutral", look=-1, flip=True)], cy=1300), dict(flag="Christmas.")),
    ("Then the lawyer opens the envelope.", I(dict(kind="envelope", s=1.2, front=True, skin="#8d5a3b"), "#5b4636", 1.1, 1080)),
    ("The house goes to Carol,", F("lawoffice", "dusk", C("carol", 400, 1850, 0.85, expr="happy", look=0.5), 1.7, 140, lightFrom="left")),
    ("the car goes to Rick,", F("lawoffice", "dusk", C("rick", 700, 1850, 0.85, expr="smug", look=-0.5, flip=True), 1.7, -140)),
    ("and Ben...", F("lawoffice", "dusk", C("ben", 540, 1850, 0.85, expr="neutral"), 2.8, 0, 0.1)),
    ("gets one dollar.", I(dict(kind="bill", s=1.05, skin="#e0ac7e"), "#6b4a7a", 1.25, 1000, -0.12), dict(mood="reveal", hi=["dollar."], **HIT)),
    ("Carol actually laughs out loud,", F("lawoffice", "dusk", C("carol", 400, 1850, 0.85, expr="happy", talking=True), 1.6, 140), dict(flag="laughs")),
    ("Guess you visited for nothing, sweetie.", shot("lawoffice", "dusk", [C("carol", 720, 1960, 1.05, expr="smug", look=-1, talking=True)], [dict(kind="otsHead", x=260, y=1760, s=1.3, front=True, hair="#3b2a20", col="#4f7a5a")],
                                                       {"from": [560, 1380, 1.35], "to": [580, 1370, 1.44]}, lightFrom="left"), dict(who="h", label="CAROL", flag="nothing,")),
    ("and Rick asks if the dollar comes in cash, or a check.", F("lawoffice", "dusk", C("rick", 700, 1850, 0.85, expr="happy", look=-0.5, flip=True, talking=True), 1.7, -140), dict(flag="check.")),
    ("So, who's wrong here?", F("lawoffice", "dusk", C("ben", 540, 1850, 0.85, expr="sad"), 1.6, 330),
     dict(mood="question", vcard={"options": ["💅 CAROL", "🧔 RICK", "👴 GRANDPA"], "label": "CASE 2 · THE ONE DOLLAR WILL", "hold": 2.2})),
    ("Because Ben doesn't say a word.", F("lawoffice", "dusk", C("ben", 540, 1850, 0.85, expr="neutral", look=-0.3), 1.6, -120)),
    ("He just turns the dollar over,", I(dict(kind="bill", s=1.05, back=True, text="", skin="#e0ac7e", rot=0.08), "#5a3f6a", 1.1, 1000)),
    ("and on the back, in Grandpa's handwriting,", I(dict(kind="bill", s=1.05, back=True, text="Box 1147", skin="#e0ac7e", rot=0.08), "#5a3f6a", 1.35, 1000, 0.12)),
    ("there's a bank box number.", shot("vault", "day", cam={"from": [540, 900, 1.1], "to": [540, 880, 1.2]})),
    ("Inside that box? Another will,", shot("vault", "day", props=[dict(kind="envelope", x=550, y=1200, s=0.9, open=True, front=True, skin="#e0ac7e")], cam={"from": [540, 1100, 1.15], "to": [540, 1090, 1.3]}, bgOpts={"open": True})),
    ("signed one week later.", I(dict(kind="envelope", s=1.2, open=True, front=True, skin="#e0ac7e", rot=0.05), "#e9b872", 1.3, 1020, 0.1, tod="golden"), dict(hi=["later."])),
    ("The house, the car, everything goes to Ben,", W("house", "golden", cy=1050)),
    ("and there's one last line.", F("lawoffice", "night", C("ben", 540, 1850, 0.85, expr="smug"), 1.7, 120, lightFrom="left")),
    ("Carol gets one dollar.", F("lawoffice", "night", C("carol", 540, 1850, 0.85, expr="shock"), 2.2, 0, 0.12, fx=["shake"]), dict(mood="reveal", hi=["dollar."], **HIT)),
    ("Carol stood up so fast, her chair fell over.", W("lawoffice", "night", [C("carol", 300, 1850, 0.8, expr="angry", look=1, pose="fist"), C("lawyer", 760, 1850, 0.8, expr="neutral", look=-1, flip=True)], cy=1290, fx=["shake"])),
    ("Now, the update.", W("courtroom", "day", [C("judge", 540, 1500, 0.55, expr="neutral")], cy=1150)),
    ("Carol took it to court,", M("courtroom", "day", [C("carol", 300, 1900, 0.8, expr="angry", look=1, pose="point")], cx=520, cy=1400)),
    ("and told the judge that Ben tricked a confused old man.", F("courtroom", "day", C("carol", 400, 1900, 0.8, expr="angry", look=0.5, talking=True), 1.7, 140), dict(flag="tricked")),
    ("So Ben's lawyer played one video.", M("courtroom", "day", [C("lawyer", 420, 1900, 0.8, expr="smug", look=1), C("ben", 760, 1920, 0.8, expr="neutral", look=-1, flip=True)], cy=1400)),
    ("Grandpa, at the bank, holding up that dollar, saying,", I(dict(kind="bill", s=0.9, back=True, text="Box 1147", skin="#f0c3a0"), "#e9b872", 1.1, 1000, 0.1, tod="golden")),
    ("Carol, if you're watching this, you lost.", F("vault", "day", C("grandpa", 540, 1800, 0.8, expr="smug", talking=True), 1.7, 120), dict(who="o", label="GRANDPA WALT")),
    ("Case closed, in eleven minutes.", shot("courtroom", "day", props=[dict(kind="gavel", x=540, y=1050, s=1.4, front=True, rot=-0.2)], bgOpts={"nogavel": True}, cam={"from": [540, 1020, 1.35], "to": [540, 1000, 1.5]}, fx=["shake"]),
     dict(sfx=[{"type": "clunk", "at": 0.15, "gain": 1.0}])),

    # ───────── bridge ─────────
    ("Grandpa Walt was playing chess, not cards.", W("courtroom", "dusk", cy=1150)),
    ("Now, from family drama to the neighbor from hell.", W("driveway", "day", [], [dict(kind="cone", x=140, y=1520, s=0.9), dict(kind="cone", x=420, y=1520, s=0.9)], cy=1250)),

    # ───────── CASE 3 · THE CONES ─────────
    ("My neighbor Gary thinks he owns the street.", W("driveway", "day", [C("gary", 330, 1820, 0.8, expr="smug", look=1, pose="hips")], [dict(kind="cone", x=-20, y=1560, s=0.8), dict(kind="cone", x=700, y=1560, s=0.8)], cy=1260),
     dict(new_take=True, flag_reset=True, case={"num": 3, "title": "The Cones"})),
    ("Every morning, he puts orange cones out,", I(dict(kind="cone", s=2.2, y=1250), "#8fb9d9", 1.1, 1000, 0.1, tod="day")),
    ("to save the public spot in front of my house,", W("driveway", "day", [], [dict(kind="cone", x=120, y=1560, s=0.9), dict(kind="cone", x=430, y=1560, s=0.9)], cy=1250), dict(flag="public")),
    ("for his boat trailer.", F("driveway", "day", C("gary", 400, 1820, 0.8, expr="smug", look=0.5, pose="hips"), 1.7, 140)),
    ("One night, I get home at two in the morning, after a double shift,", M("driveway", "night", [C("nina", 400, 1830, 0.8, expr="sad", look=0.4)], cy=1340)),
    ("and his trailer is blocking my driveway.", W("driveway", "night", [], [dict(kind="car", x=730, y=1700, s=0.75, col="#7a7f88")], cy=1300), dict(flag="driveway.")),
    ("So I move one cone, and park in the street.", W("driveway", "night", [C("nina", 700, 1830, 0.75, expr="neutral", look=-1, flip=True)], [dict(kind="car", x=170, y=1640, s=0.7, col="#d9774b"), dict(kind="cone", x=470, y=1600, s=0.7)], cy=1300)),
    ("I even leave a note on his door, with my number.", I(dict(kind="envelope", s=1.1, open=True, front=True, skin="#c68a5c"), "#8fb9d9", 1.1, 1080, tod="night")),
    ("In the morning, my car is gone.", W("driveway", "day", [C("nina", 380, 1830, 0.8, expr="shock", look=0.6)], [dict(kind="cone", x=-40, y=1560, s=0.8)], cy=1300, fx=["shake"]), dict(mood="reveal", **HIT)),
    ("Gary called a tow truck, and told them it was abandoned.", I(dict(kind="towtruck", s=0.95, y=1200, x=640), "#8fb9d9", 1.1, 1000, 0.08, tod="day"), dict(flag="abandoned.")),
    ("Three hundred and eighty dollars to get it back.", I(dict(kind="receipt", s=1.05, title="CITY TOW", rows=[["Tow", "250.00"], ["Storage", "130.00"]], total="$380.00", totalCol="#b3261e", skin="#c68a5c"), "#6b4a7a", 1.1, 1000, 0.1)),
    ("And Gary leans on the fence and says,", M("driveway", "day", [C("gary", 330, 1820, 0.8, expr="smug", look=1, pose="crossed"), C("nina", 770, 1830, 0.8, expr="angry", look=-1, flip=True)], cy=1340)),
    ("Cones mean taken, sweetheart.", F("driveway", "day", C("gary", 400, 1820, 0.8, expr="smug", look=0.6, pose="crossed", talking=True), 1.8, 140), dict(who="m", label="GARY", flag="sweetheart.")),
    ("So, who's wrong here?", F("driveway", "day", C("nina", 560, 1830, 0.8, expr="angry"), 1.6, 330),
     dict(mood="question", vcard={"options": ["🧢 GARY", "🙋 ME", "🚛 TOW GUY"], "label": "CASE 3 · THE CONES", "hold": 2.2})),
    ("Here's what Gary didn't know.", F("driveway", "day", C("nina", 560, 1830, 0.8, expr="smug", look=0.3), 1.7, -130)),
    ("In our city, you can't leave a boat on the street,", I(dict(kind="badge", text="CITY CODE 12.4", col="#2f4f7f", s=1.1), "#8fb9d9", 1.1, 1000, 0.1, tod="day")),
    ("for more than one day.", I(dict(kind="clock", s=1.4, hour=9), "#8fb9d9", 1.1, 950, tod="day")),
    ("Gary's boat had been out there, for three weeks.", W("driveway", "day", [], [dict(kind="car", x=170, y=1640, s=0.7, col="#7a7f88")], cy=1300)),
    ("So I made one phone call.", M("driveway", "day", [C("nina", 460, 1830, 0.8, expr="smug", pose="phone", look=0.3)], cy=1340)),
    ("Same tow company, same driver.", W("driveway", "day", [C("driver", 300, 1830, 0.78, expr="happy", look=1, pose="wave")], [dict(kind="towtruck", x=900, y=1660, s=0.6, flip=True)], cy=1300)),
    ("He waved at me while he hooked up the boat.", F("driveway", "day", C("driver", 400, 1830, 0.8, expr="happy", look=0.5, pose="wave"), 1.7, 140)),
    ("Gary paid six hundred to get it back,", F("driveway", "day", C("gary", 540, 1820, 0.8, expr="cry"), 2.0, 0, fx=["shake"])),
    ("and the tow company refunded my money,", I(dict(kind="money", s=1.4), "#5aa86a", 1.15, 1000, 0.08, tod="day")),
    ("because my car was never abandoned.", W("driveway", "golden", [C("nina", 380, 1830, 0.8, expr="smug", look=0.5)], [dict(kind="car", x=880, y=1700, s=0.7, col="#d9774b")], cy=1300)),
    ("Gary knocked on my door that night, calling me a snitch.", M("driveway", "night", [C("gary", 330, 1820, 0.8, expr="angry", look=1, pose="point"), C("nina", 770, 1830, 0.8, expr="smug", look=-1, flip=True)], cy=1340), dict(flag="snitch.")),
    ("I told him, cones mean taken, sweetheart.", F("driveway", "night", C("nina", 680, 1830, 0.8, expr="smug", look=-0.5, flip=True, talking=True), 1.8, -140)),
    ("And there hasn't been a cone out there since.", F("driveway", "golden", C("nina", 380, 1830, 0.8, expr="happy", look=0.5), 1.7, 140)),

    # ───────── bridge ─────────
    ("Rules for thee, Gary.", W("courtroom", "dusk", cy=1150)),
    ("Next up, a boss who forgot whose work she was presenting.", shot("meeting", "day", cam={"from": [540, 420, 1.1], "to": [540, 410, 1.18]}, bgOpts={"slide": "Q3 SCHEDULING"})),

    # ───────── CASE 4 · THE PRESENTATION ─────────
    ("Priya spent three months building a new scheduling system,", W("office", "night", [C("priya", 330, 1830, 0.8, expr="neutral", look=1)], cy=1290),
     dict(new_take=True, flag_reset=True, case={"num": 4, "title": "The Presentation"})),
    ("for the whole warehouse, on her own time.", F("office", "night", C("priya", 400, 1830, 0.8, expr="happy", look=0.6), 1.7, 150)),
    ("Her manager, Dana, said, send me the file, I'll take a look.", M("office", "day", [C("dana", 330, 1820, 0.8, expr="smug", look=1, talking=True), C("priya", 770, 1830, 0.8, expr="happy", look=-1, flip=True)], cy=1340)),
    ("Two weeks later, the regional director visits,", W("meeting", "day", [C("director", 760, 1820, 0.78, expr="neutral", look=-1, flip=True)], cy=1250, bgOpts={"slide": "Q3 SCHEDULING"})),
    ("and Dana stands up and presents it.", W("meeting", "day", [C("dana", 260, 1800, 0.78, expr="happy", look=1, pose="point")], cy=1220, bgOpts={"slide": "Q3 SCHEDULING", "credit": "by Dana Marsh"})),
    ("Priya's system, Priya's charts,", shot("meeting", "day", cam={"from": [540, 320, 1.6], "to": [540, 310, 1.72]}, bgOpts={"slide": "Q3 SCHEDULING", "credit": "by Dana Marsh"})),
    ("Dana's name on every slide.", shot("meeting", "day", cam={"from": [540, 571, 2.6], "to": [540, 571, 2.9]}, bgOpts={"slide": "Q3 SCHEDULING", "credit": "by Dana Marsh"}), dict(flag="name", hi=["Dana's"])),
    ("She even says,", F("meeting", "day", C("dana", 400, 1800, 0.78, expr="smug", look=0.5), 1.7, 140, bgOpts={"slide": "Q3 SCHEDULING"})),
    ("I threw this together over a few weekends.", F("meeting", "day", C("dana", 400, 1800, 0.78, expr="happy", look=0.5, talking=True), 1.9, 140, bgOpts={"slide": "Q3 SCHEDULING"}), dict(who="g", label="DANA", flag="weekends.")),
    ("When Priya asks about it after, Dana just shrugs,", M("office", "day", [C("dana", 330, 1820, 0.8, expr="smug", look=1, pose="shrug"), C("priya", 770, 1830, 0.8, expr="angry", look=-1, flip=True)], cy=1340)),
    ("We're a team. Credit's for everyone.", F("office", "day", C("dana", 400, 1820, 0.8, expr="smug", look=0.5, pose="shrug", talking=True), 1.8, 140), dict(who="g", label="DANA", flag="everyone.")),
    ("And the director has one more meeting the next morning,", W("meeting", "day", [C("director", 760, 1820, 0.78, expr="neutral", look=-1, flip=True)], cy=1250, bgOpts={"slide": "Q3 SCHEDULING"})),
    ("with Priya sitting right there, in the second row.", F("meeting", "day", C("priya", 600, 1830, 0.8, expr="disgust", look=-0.5), 1.8, -130)),
    ("So, who's wrong here?", F("meeting", "day", C("priya", 560, 1830, 0.8, expr="sad"), 1.6, 330),
     dict(mood="question", vcard={"options": ["💼 DANA", "🙋 PRIYA", "👔 DIRECTOR"], "label": "CASE 4 · THE PRESENTATION", "hold": 2.2})),
    ("Then the director asks one question.", M("meeting", "day", [C("director", 700, 1820, 0.8, expr="neutral", look=-1, flip=True)], cx=600, cy=1340)),
    ("Why does it skip every third Tuesday?", F("meeting", "day", C("director", 640, 1820, 0.8, expr="neutral", look=-0.6, flip=True, talking=True), 1.8, -140), dict(who="m", label="DIRECTOR")),
    ("And Dana freezes.", F("meeting", "day", C("dana", 480, 1800, 0.78, expr="scared", sweat=True), 2.4, 0, 0.1, fx=["shake"]), dict(mood="reveal")),
    ("She has no idea.", F("meeting", "day", C("dana", 480, 1800, 0.78, expr="scared", sweat=True, look=-0.5), 1.8, 120)),
    ("So Priya raises her hand, and says,", M("meeting", "day", [C("priya", 520, 1830, 0.8, expr="neutral", pose="wave", look=0.4)], cy=1330)),
    ("Forklift maintenance. I added that in week two.", F("meeting", "day", C("priya", 520, 1830, 0.8, expr="smug", look=0.5, talking=True), 1.8, 140), dict(who="h", label="PRIYA")),
    ("The director looks at Priya, then at Dana, and says,", W("meeting", "day", [C("dana", 230, 1800, 0.76, expr="scared", look=1), C("priya", 540, 1830, 0.76, expr="neutral"), C("director", 860, 1820, 0.76, expr="neutral", look=-1, flip=True)], cy=1230, bgOpts={"slide": "Q3 SCHEDULING"})),
    ("I think I've been talking to the wrong person.", F("meeting", "day", C("director", 640, 1820, 0.8, expr="smug", look=-0.6, flip=True, talking=True), 1.8, -140), dict(who="m", label="DIRECTOR")),
    ("The update?", F("office", "day", C("priya", 540, 1830, 0.8, expr="happy"), 1.6, 0)),
    ("Three months later, Priya got promoted, over Dana.", I(dict(kind="badge", text="PRIYA · OPS MANAGER", s=1.05), "#d9dde3", 1.1, 1000, 0.1, tod="day"), dict(hi=["promoted,"])),
    ("And now, Dana sends her files to Priya.", M("office", "day", [C("dana", 330, 1820, 0.8, expr="sad", look=1), C("priya", 770, 1830, 0.8, expr="smug", look=-1, flip=True)], cy=1340)),

    # ───────── bridge ─────────
    ("Imagine taking credit for something,", W("courtroom", "dusk", cy=1150)),
    ("and not even knowing how it works.", shot("courtroom", "dusk", cam={"from": [540, 900, 1.5], "to": [540, 880, 1.65]})),
    ("Next up, a birthday dinner that went very wrong.", W("restaurant", "night", cy=1250)),

    # ───────── CASE 5 · THE BIRTHDAY BILL ─────────
    ("For my thirtieth birthday, I booked dinner for eight friends,", W("restaurant", "night", [C("mia", 240, 1760, 0.66, expr="happy", look=1), C("maya", 540, 1770, 0.68, expr="happy"), C("jess", 840, 1760, 0.66, expr="neutral", look=-1, flip=True)], cy=1260),
     dict(new_take=True, flag_reset=True, case={"num": 5, "title": "The Birthday Bill"})),
    ("and I told everyone, we each pay for ourselves.", F("restaurant", "night", C("maya", 540, 1770, 0.68, expr="happy", talking=True), 2.0, 140)),
    ("I even asked the waiter for separate checks, right at the start.", M("restaurant", "night", [C("waiter", 760, 1790, 0.72, expr="happy", look=-1, flip=True), C("maya", 330, 1770, 0.7, expr="happy", look=1)], cy=1310)),
    ("Then my friend Jess shows up an hour late,", W("restaurant", "night", [C("jess", 760, 1760, 0.7, expr="smug", look=-1, flip=True, pose="wave")], cy=1260)),
    ("orders the lobster,", I(dict(kind="lobster", s=1.3), "#7a3b33", 1.1, 1050, 0.12, tod="night")),
    ("and a bottle of champagne, for the table,", F("restaurant", "night", C("jess", 600, 1760, 0.7, expr="happy", look=-0.5, talking=True), 2.0, -150), dict(flag="champagne,")),
    ("that nobody asked for.", F("restaurant", "night", C("mia", 500, 1760, 0.66, expr="disgust", look=0.5), 2.0, 130)),
    ("Even the waiter gave me a look, like, is she serious?", F("restaurant", "night", C("waiter", 540, 1790, 0.72, expr="disgust", look=0.3), 1.8, -130)),
    ("When the checks come, she slides hers over to me.", I(dict(kind="receipt", s=1.0, title="TABLE 12 · JESS", rows=[["Lobster", "92.00"], ["Champagne", "138.00"]], total="$230.00", skin="#f2c6a0", rot=-0.08), "#7a3b33", 1.1, 1000, 0.1, tod="night")),
    ("Birthday girl pays. It's tradition.", F("restaurant", "night", C("jess", 600, 1760, 0.7, expr="smug", look=-0.5, talking=True), 1.9, -150), dict(who="h", label="JESS", flag="tradition.")),
    ("Two hundred and thirty dollars.", I(dict(kind="receipt", s=1.0, title="TABLE 12 · JESS", rows=[["Lobster", "92.00"], ["Champagne", "138.00"]], total="$230.00", totalCol="#b3261e", skin="#f2c6a0", rot=-0.08), "#5a2a24", 1.5, 1120, 0.1, tod="night"), dict(hi=["thirty"])),
    ("I said no, very politely.", F("restaurant", "night", C("maya", 540, 1770, 0.68, expr="neutral", look=0.4), 1.9, -130)),
    ("She calls me cheap in front of everyone.", F("restaurant", "night", C("jess", 600, 1760, 0.7, expr="angry", look=-0.5, pose="point", talking=True), 1.7, -150), dict(flag="cheap")),
    ("Then she grabs her coat, and walks out without paying.", W("restaurant", "night", [C("mia", 240, 1760, 0.66, expr="shock", look=1), C("maya", 540, 1770, 0.68, expr="shock", look=1)], cy=1260, fx=["shake"]), dict(flag="paying.")),
    ("That night, she posts in the group chat,", M("bedroom", "night", [C("maya", 330, 1830, 0.8, expr="neutral", pose="phone", look=0.3)], cx=520), dict(th="t2")),
    ("that I left her with the bill, on my birthday.", M("bedroom", "night", [C("maya", 330, 1830, 0.8, expr="disgust", pose="phone", look=0.3)], cx=500, z=1.5), dict(th_end="t2")),
    ("So, who's wrong here?", F("bedroom", "night", C("maya", 540, 1830, 0.8, expr="sad"), 1.6, 330),
     dict(mood="question", vcard={"options": ["🦞 JESS", "🎂 ME", "👥 FRIENDS"], "label": "CASE 5 · THE BIRTHDAY BILL", "hold": 2.2})),
    ("Now, the update.", W("restaurant", "day", cy=1250)),
    ("Because of those separate checks,", I(dict(kind="receipt", s=1.0, title="TABLE 12 · JESS", rows=[["Lobster", "92.00"], ["Champagne", "138.00"]], total="UNPAID", totalCol="#b3261e", skin="#e0ac7e"), "#7a3b33", 1.1, 1000, 0.1, tod="day")),
    ("the restaurant had her name, her number, and her bill.", F("restaurant", "day", C("waiter", 540, 1790, 0.72, expr="smug", look=0.3), 1.8, 130)),
    ("They called her the next morning,", M("bedroom", "day", [C("jess", 460, 1760, 0.75, expr="scared", pose="phone", look=0.3)], cy=1300)),
    ("and she had to come back and pay it, in person.", W("restaurant", "day", [C("jess", 300, 1760, 0.7, expr="sad", look=1), C("waiter", 780, 1790, 0.7, expr="smug", look=-1, flip=True)], cy=1260)),
    ("Plus a twenty percent tip for the waiter.", I(dict(kind="money", s=1.3), "#5aa86a", 1.15, 1000, 0.08, tod="day")),
    ("Half the group chat left, the other half apologized to me,", M("bedroom", "day", [C("maya", 460, 1830, 0.8, expr="happy", pose="phone", look=0.3)], cy=1330)),
    ("and the waiter brought me a free birthday cake.", F("restaurant", "night", C("maya", 540, 1770, 0.68, expr="happy", look=0.3), 1.8, -130)),

    # ───────── bridge ─────────
    ("Separate checks. Always.", W("courtroom", "dusk", cy=1150)),
    ("Okay, one more, because this one made me yell at my screen.", I(dict(kind="phoneHand", s=0.72, screen="cam", skin="#f2c6a0"), "#4b3a5e", 1.1, 1000, 0.12, tod="night")),

    # ───────── CASE 6 · THE SPARE KEY ─────────
    ("Before our vacation, we gave my husband's best friend, Tyler, our spare key,", W("living", "day", [C("tyler", 330, 1820, 0.8, expr="happy", look=1), C("lena", 770, 1830, 0.8, expr="neutral", look=-1, flip=True)], [dict(kind="cat", x=560, y=1700, s=0.7)]),
     dict(new_take=True, flag_reset=True, case={"num": 6, "title": "The Spare Key"})),
    ("just to feed the cat.", I(dict(kind="cat", s=1.6, y=1150), "#e9c9a0", 1.1, 1000, 0.1, tod="day")),
    ("Two days in, my phone buzzes.", M("bedroom", "day", [C("lena", 460, 1830, 0.8, expr="neutral", pose="phone", look=0.3)], cy=1330)),
    ("It's the doorbell camera,", I(dict(kind="phoneHand", s=0.72, screen="cam", skin="#f2c6a0"), "#4b3a5e", 1.1, 1000, 0.15, tod="night")),
    ("and there's Tyler, carrying a keg into our house.", W("house", "night", [C("tyler", 470, 1700, 0.62, expr="happy", look=0.5, pose="hold")], [dict(kind="keg", x=470, y=1590, s=0.55, front=True)], cy=1250), dict(flag="keg")),
    ("Then another car pulls up, and then six more.", W("house", "night", [], [dict(kind="car", x=150, y=1600, s=0.55, col="#d64f8a"), dict(kind="car", x=880, y=1620, s=0.55, col="#3f6fb5", flip=True)], cy=1250)),
    ("He's throwing a party, for forty people, in our living room.", W("living", "night", [C("mia", 230, 1780, 0.66, expr="happy", pose="wave"), C("tyler", 540, 1760, 0.7, expr="happy", pose="fist"), C("ben", 850, 1780, 0.66, expr="happy", look=-1, flip=True)], cy=1250, fx=["shake"]), dict(flag="party,")),
    ("So I call him, and he says,", M("bedroom", "day", [C("lena", 460, 1830, 0.8, expr="angry", pose="phone", look=0.3)], cy=1330)),
    ("Relax, it's a small get together. The cat loves it.", F("living", "night", C("tyler", 540, 1760, 0.7, expr="smug", talking=True, pose="phone"), 2.0, 130), dict(who="m", label="TYLER", flag="it.")),
    ("And my own husband says, babe, it's Tyler, it's fine.", F("bedroom", "day", C("husband", 600, 1830, 0.8, expr="happy", look=-0.5, pose="shrug"), 1.7, -130), dict(flag="fine.")),
    ("So, who's wrong here?", F("bedroom", "day", C("lena", 540, 1830, 0.8, expr="angry"), 1.6, 330),
     dict(mood="question", vcard={"options": ["🍺 TYLER", "🤷 HUSBAND", "🙋 ME"], "label": "CASE 6 · THE SPARE KEY", "hold": 2.2})),
    ("Now, the update.", W("living", "day", [], [dict(kind="cat", x=820, y=1700, s=0.6)], cy=1250)),
    ("We came home to a red wine stain on the couch,", shot("living", "day", props=[dict(kind="stain", x=260, y=1150, s=1.0)], cam={"from": [400, 1150, 1.6], "to": [420, 1140, 1.75]})),
    ("and our poor cat hiding in the dryer.", I(dict(kind="cat", s=1.4, y=1150, scared=True), "#cfe3d6", 1.15, 1000, 0.1, tod="day")),
    ("So I sent Tyler the cleaning bill.", I(dict(kind="receipt", s=1.0, title="DEEP CLEAN", rows=[["Couch", "450.00"], ["Carpet", "350.00"]], total="$800.00", totalCol="#b3261e", skin="#f2c6a0"), "#6b4a7a", 1.1, 1000, 0.1)),
    ("Eight hundred dollars.", I(dict(kind="receipt", s=1.0, title="DEEP CLEAN", rows=[["Couch", "450.00"], ["Carpet", "350.00"]], total="$800.00", totalCol="#b3261e", skin="#f2c6a0"), "#5a2a24", 1.5, 1150, 0.1), dict(hi=["hundred"])),
    ("He texted back, I'll pay half, since your husband said it was fine.", F("living", "day", C("tyler", 540, 1820, 0.8, expr="smug", pose="shrug"), 1.8, 130), dict(flag="fine.")),
    ("That's when my husband finally watched the camera footage.", M("bedroom", "day", [C("husband", 330, 1830, 0.8, expr="neutral", pose="phone", look=0.3)], cx=520)),
    ("Tyler, standing on our coffee table, giving a toast,", W("living", "night", [C("tyler", 540, 1700, 0.72, expr="happy", pose="fist")], cy=1220)),
    ("To the best house in town, and no wife to tell us no!", F("living", "night", C("tyler", 540, 1700, 0.72, expr="happy", pose="fist", talking=True), 1.9, 130), dict(who="m", label="TYLER", flag="no!")),
    ("My husband changed the locks that same night,", F("bedroom", "night", C("husband", 520, 1830, 0.8, expr="angry"), 1.7, 130)),
    ("and Tyler paid all eight hundred.", I(dict(kind="money", s=1.4), "#5aa86a", 1.15, 1000, 0.08, tod="day")),

    # ───────── closing ─────────
    ("So that's tonight's docket.", W("courtroom", "dusk", cy=1150)),
    ("Six cases, six people who really should have known better.", shot("courtroom", "dusk", props=[dict(kind="gavel", x=540, y=1050, s=1.4, front=True)], bgOpts={"nogavel": True}, cam={"from": [540, 1020, 1.35], "to": [540, 1000, 1.5]})),
    ("Now it's your turn.", shot("courtroom", "dusk", cam={"from": [540, 900, 1.5], "to": [540, 880, 1.7]})),
]

STORY = {
    "slug": "court_2026-11-29", "engine": "ink", "landscape": True, "title": "Court Session",
    "voices": {"n": {"af_heart": 0.5, "af_nicole": 0.5}, "h": {"af_bella": 0.7, "af_sarah": 0.3}, "g": {"af_sarah": 0.6, "bf_emma": 0.4},
               "m": {"am_michael": 0.6, "am_onyx": 0.4}, "o": {"bm_george": 0.7, "am_onyx": 0.3}},
    "speed": {"n": 1.24, "h": 1.2, "g": 1.2, "m": 1.2, "o": 1.2},
    "pitch": {"n": -0.6, "h": 0.8, "g": 0.0, "m": -0.3, "o": -0.8}, "directed": True,
    "brand": {"name": "Do The Do", "handle": "dothado"}, "cast": CAST, "music_style": "cine", "music_seed": 12,
    "captionColor": "#ffe7a3", "accent": "#e86a5a", "lines": [],
    "threads": [
        {"th": "t1", "title": "👨‍👩‍👧 Family", "first": 0.5, "every": 1.0, "hold": 0.6, "msgs": [
            {"from": "me", "text": "Is that GRANDMA'S dress?? 😳"},
            {"from": "them", "name": "Mom", "text": "You weren't using it 🙂", "flag": True},
            {"from": "them", "name": "Mom", "text": "She paid me $100, it's fine", "flag": True},
            {"from": "them", "name": "Sister", "text": "it's just fabric. relax"},
        ]},
        {"th": "t2", "title": "🎂 Birthday Crew", "first": 0.5, "every": 1.0, "hold": 0.6, "msgs": [
            {"from": "them", "name": "Jess", "text": "left me with the bill. on HER bday 🙄", "flag": True},
            {"from": "them", "name": "Mia", "text": "wait what??"},
            {"from": "me", "text": "we had separate checks, Jess."},
        ]},
    ],
    "verdict": {"question": "WHO WAS WORST?", "options": ["1 · MOM & SISTER", "2 · AUNT CAROL", "3 · GARY", "4 · DANA", "5 · JESS", "6 · TYLER"], "cta": "COMMENT YOUR VERDICT 👇", "dur": 4.0,
                "line": {"who": "n", "text": "Who was the worst? Tell me in the comments.", "mood": "question"}},
}
idx = {}
for i, (text, sh, *rest) in enumerate(L):
    extra = dict(rest[0]) if rest else {}
    for k in ("th", "th_end"):
        if k in extra:
            idx[(k, extra.pop(k))] = i
    extra.setdefault("gap", 0.26 if text.endswith((".", "?")) else 0.14)
    STORY["lines"].append(dict(text=text, shot=sh, **extra))
for th in STORY["threads"]:
    name = th.pop("th"); th["start_line"], th["end_line"] = idx[("th", name)], idx[("th_end", name)]

if __name__ == "__main__":
    build(STORY)
