"""Original story (fiction, written for Do The Do): 'The Saga' — 'Lot One'. One long story in chapters, landscape long-form, stick style.
Neighbours & HOAs: a daughter keeps her late dad's charity Christmas-light display; the HOA president fines it, liens it, sabotages it — for the land."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from sf.build import build  # noqa: E402

CAST = {
    "tess": dict(skin="#e8b48c", hair="long", hairColor="#5a3522", outfit="hoodie", outfitColor="#3f6f8f", seed=301),
    "brenda": dict(skin="#f2c6a0", hair="bob", hairColor="#e0b25a", outfit="blouse", outfitColor="#c0392b", earrings=True, seed=302),
    "okafor": dict(skin="#6b4430", hair="grey", hairColor="#d8d8d8", outfit="shirt", outfitColor="#6f8f4f", beard="#d8d8d8", age="old", glasses=True, seed=303),
    "lily": dict(skin="#ffd9bf", hair="ponytail", hairColor="#b8442c", outfit="hoodie", outfitColor="#e58fb0", seed=304),
    "gary": dict(skin="#f0bc98", hair="bald", hairColor="#8a6a50", outfit="shirt", outfitColor="#5f7f9f", glasses=True, mustache="#8a6a50", seed=305),
    "price": dict(skin="#8d5a3b", hair="bun", hairColor="#1f1612", outfit="shirt", outfitColor="#2b3a55", hat="cap", hatColor="#22252b", seed=306),
    "dad": dict(skin="#e0ac7e", hair="short", hairColor="#8a8a8a", outfit="shirt", outfitColor="#8d6e4f", beard="#8a8a8a", seed=307),
    "c1": dict(skin="#f2c6a0", hair="curly", hairColor="#b8442c", outfit="hoodie", outfitColor="#6c8ebf", seed=308),
    "c2": dict(skin="#8d5a3b", hair="short", hairColor="#1f1612", outfit="shirt", outfitColor="#6f8f4f", hat="cap", hatColor="#e86a5a", seed=309),
    "c3": dict(skin="#ffd9bf", hair="bob", hairColor="#3a2418", outfit="blouse", outfitColor="#d64f8a", seed=310),
}

Y, S0 = 1650, 0.8


def C(id, x=540, y=Y, s=S0, **kw):
    return dict(id=id, x=x, y=y, s=s, **kw)


def LILY(x=540, **kw):
    return C("lily", x, Y, 0.62, **kw)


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


def LIGHTS(off=False):
    return dict(kind="lights", mode="house", off=off)


def H(chars=(), off=False, tod="night", cy=800, z=1.06, props=(), **kw):   # the house on Lot 1 (with its lights)
    return shot("house", tod, chars, [LIGHTS(off)] + list(props), {"from": [540, cy + 20, z], "to": [540, cy, z * 1.07]}, **kw)


def LAWN(ids_expr, off=False, tod="night"):   # small figures on the front lawn, house behind
    xs = [140, 330, 760, 950, 1150, -60]
    ch = [C(i, xs[k], 1330, 0.5, expr=e, look=(1 if xs[k] < 540 else -1), flip=xs[k] > 540) for k, (i, e) in enumerate(ids_expr)]
    return H(ch, off, tod, cy=940, z=1.1)


HIT = {"sfx": [{"type": "hit", "at": 0.0, "gain": 0.9}]}
BED = dict(kind="bedfront", front=True, x=540, y=1400)
CORD = dict(kind="lights", mode="string")
CUT = dict(kind="lights", mode="string", cut=True)
BOX = dict(kind="donbox", s=0.95)
NIGHT = "#2b3150"
CH = lambda n, title: dict(new_take=True, case={"num": n, "title": title, "kicker": f"CHAPTER {n}", "dur": 3.6})
CROWD = [C("c1", 300, 1700, 0.72), C("c2", 520, 1690, 0.74), C("c3", 740, 1700, 0.72)]
BRENDA_HOUSE = {"house": "#cfd8dc"}
CLUB = {"slide": "JUNIPER COURT HOA", "credit": "Emergency meeting · Dec 22"}


def crowd(expr="neutral", look=1):
    return [dict(c, expr=expr, look=look) for c in CROWD]


def notice(lines, amount=None, **kw):
    return dict(kind="notice", s=0.85, lines=lines, amount=amount, **kw)


L = [
    # ───────── cold open ─────────
    ("Forty thousand Christmas lights went dark at exactly nine o'clock,", H(off=False), dict(mood="tense")),
    ("on the biggest charity night of the year,", W("street", crowd("happy", 1), tod="night")),
    ("with two hundred people standing on my lawn.", LAWN([("c1", "happy"), ("c3", "happy"), ("c2", "happy"), ("tess", "happy")], off=True)),
    ("Somebody had cut the cord.", I(CUT, NIGHT, 1.2, 900, 0.1, tod="night"), dict(hi=["cut"], **HIT)),
    ("And when we got the lights back on,", H(off=False, cy=900)),
    ("the donation box by the mailbox was gone.", F("street", C("tess", 540, expr="shock"), 2.2, 0, 0.12, tod="night", fx=["shake"]), dict(hi=["gone."])),
    ("Over three thousand dollars, for a children's hospital.", I(dict(kind="money", s=1.4), NIGHT, 1.2, 1000, -0.08, tod="night"), dict(hi=["three", "thousand"])),
    ("And the very next morning,", F("house", C("brenda", 540, expr="smug", look=0.3), 1.8, 120, props=[], bgOpts=BRENDA_HOUSE)),
    ("the president of our HOA told the entire neighborhood,", M("house", [C("brenda", 540, expr="smug", pose="phone")], cx=560, bgOpts=BRENDA_HOUSE)),
    ("that I stole the money myself.", F("living", C("tess", 540, expr="cry"), 2.4, 0, 0.12, fx=["shake"]), dict(mood="reveal", flag="myself.", **HIT)),
    ("So to understand how a few Christmas lights turned into a police report,", M("street", [C("tess", 460, expr="sad", look=0.4), C("price", 820, expr="neutral", look=-1, flip=True)], cx=620, tod="night")),
    ("let me go back.", F("street", C("tess", 460, expr="sad", look=0), 2.0, 0, tod="night"), dict(mood="calm")),

    # ───────── chapter 1 · Lot One ─────────
    ("My name is Tess, I'm thirty one,", F("living", C("tess", 540, expr="neutral", look=0), 1.7, 120), CH(1, "Lot One")),
    ("and I live on Juniper Court, a quiet little cul-de-sac with twelve houses.", W("street", cy=1180)),
    ("My house is the oldest one on the street, by a lot.", H(tod="day", cy=820)),
    ("It was a farmhouse, long before anybody built the other eleven around it.", I(dict(kind="map", s=0.9, pin=0), "#d8cdb6", 1.08, 1000, 0.1, tod="day"), dict(hi=["farmhouse,"])),
    ("My dad bought it in nineteen ninety four,", W("garage", [C("dad", 540, expr="happy", look=0.2)])),
    ("and every December for twenty two years,", I(dict(kind="calendar", s=1.0, marks=[1]), "#e9b872", 1.08, 1000, tod="day")),
    ("he covered every inch of it in lights.", H(cy=780)),
    ("Forty thousand bulbs.", I(CORD, NIGHT, 1.1, 900, 0.14, tod="night"), dict(hi=["forty", "thousand"])),
    ("A star on the roof that he built out of an old bicycle wheel,", shot("house", "night", [], [LIGHTS()], {"from": [540, 420, 1.9], "to": [540, 410, 2.1]})),
    ("and music you could hear from the main road.", W("street", crowd("happy", 1), tod="night")),
    ("Cars would line up every night, all the way down the hill.", W("street", [], [dict(kind="car", x=100, y=1650, s=0.7, col="#c46a7a"), dict(kind="car", x=560, y=1660, s=0.7, col="#2b3a55"), dict(kind="car", x=1020, y=1650, s=0.7, col="#6f8f4f")], cy=1200, tod="night")),
    ("And next to the mailbox, there was a wooden box he made himself.", I(BOX, "#3a3f5a", 1.1, 1000, 0.1, tod="night")),
    ("Every dollar went to Saint Agnes Children's Hospital.", W("hospital", [], [BED])),
    ("Last year, it raised eighteen thousand dollars.", I(dict(BOX, cash=True), "#3a3f5a", 1.25, 980, 0.08, tod="night"), dict(hi=["eighteen"])),
    ("Then, in March, my dad passed away.", F("garage", C("tess", 540, expr="sad", look=0), 1.7, 120)),
    ("His heart. He was sixty four.", W("garage", [C("tess", 540, expr="cry", look=0)])),
    ("When I cleaned out his garage,", M("garage", [C("tess", 600, expr="sad", pose="hold", look=0.3)], cx=600)),
    ("I found a note taped to the light boxes, in his handwriting.", I(dict(kind="note", s=0.85, lines=["Lights go up", "the day after", "Thanksgiving."], rot=-0.03), "#c9c2b4", 1.08, 1000, tod="day")),
    ("Lights go up the day after Thanksgiving.", I(dict(kind="note", s=0.85, lines=["Lights go up", "the day after", "Thanksgiving."], rot=-0.03), "#c9c2b4", 1.3, 900, 0.08, tod="day")),
    ("Don't let them talk you out of it.", I(dict(kind="note", s=0.85, lines=["Lights go up", "the day after", "Thanksgiving.", "Don't let", "them stop you."], rot=-0.03), "#c9c2b4", 1.45, 1180, 0.08, tod="day"), dict(hi=["them"])),
    ("At the time, I had no idea who them was.", F("garage", C("tess", 540, expr="neutral", look=0.2), 1.9, 120)),
    ("So this year, I did it myself, with a little help.", M("garage", [C("okafor", 330, expr="neutral", look=1), LILY(760, expr="happy", look=-1, flip=True)], cx=540)),
    ("Mr. Okafor from next door was a retired electrician,", W("garage", [C("okafor", 540, expr="neutral", pose="crossed")])),
    ("and my dad's best friend for thirty years.", F("garage", C("okafor", 540, expr="sad", look=0.3), 1.8, 120)),
    ("He checks every plug twice, and complains about all of them.", M("garage", [C("okafor", 420, expr="disgust", pose="hold", look=0.5)], [dict(kind="lights", mode="string", x=900, y=1150, s=0.4)], cx=540)),
    ("Your father used the cheap extension cords.", F("garage", C("okafor", 420, expr="disgust", look=0.6, talking=True), 1.8, 120), dict(who="o", label="MR. OKAFOR")),
    ("Every year, I told him. Every year!", F("garage", C("okafor", 420, expr="angry", look=0.6, talking=True, pose="point"), 2.0, 120), dict(who="o", label="MR. OKAFOR")),
    ("And then there's Lily, from across the street.", W("street", [LILY(540, expr="happy", pose="wave")], cy=1250)),
    ("She's eleven, and two Christmases ago,", F("street", LILY(540, expr="neutral", look=0.2), 1.6, 100)),
    ("she spent the whole holiday at Saint Agnes.", W("hospital", [dict(LILY(540, expr="sad"), y=1600)], [BED])),
    ("She's in remission now,", F("street", LILY(540, expr="happy", look=0.2), 1.7, 100), dict(hi=["remission"])),
    ("and she decided the donation box is her job.", M("kitchen", [LILY(540, expr="smug", pose="crossed")], cx=540)),
    ("Every night, she counts the money on my kitchen table,", W("kitchen", [LILY(380, expr="neutral", look=1, pose="hold"), C("tess", 760, expr="happy", look=-1, flip=True)], [dict(kind="money", x=560, y=1400, s=0.6, front=True)])),
    ("with her tongue sticking out.", F("kitchen", LILY(380, expr="happy", look=0.5), 1.8, 120)),
    ("So that's us.", W("house", [C("okafor", 330, 1330, 0.5, expr="happy", look=1), C("tess", 560, 1330, 0.5, expr="happy"), LILY(760, expr="happy", look=-1, flip=True) | {"y": 1330, "s": 0.4}], [LIGHTS()], cy=960, tod="night")),
    ("And then, there's Brenda.", F("house", C("brenda", 540, expr="smug", look=0), 1.8, 120, bgOpts=BRENDA_HOUSE), dict(hi=["brenda."])),

    # ───────── chapter 2 · The Rules ─────────
    ("Brenda Hollis moved onto Juniper Court two years ago,", W("house", [C("brenda", 760, 1330, 0.5, expr="smug", look=-1, flip=True)], cy=960, bgOpts=BRENDA_HOUSE), CH(2, "The Rules")),
    ("and within six months, she was president of the HOA.", I(dict(kind="badge", s=1.0, text="HOA PRESIDENT", col="#2f3e5c"), "#cfd6dd", 1.12, 1000, tod="day")),
    ("Before her, our HOA was basically a potluck.", W("meeting", crowd("happy", 0.4), bgOpts={"slide": "POTLUCK!", "credit": "bring a dish"})),
    ("After her, people got letters about the height of their grass.", I(notice(["Section 3.1", "Lawn height", "exceeds 3 inches"], "$75"), "#cfd6dd", 1.1, 1000, tod="day")),
    ("She actually measured it. With a ruler.", M("house", [C("brenda", 540, 1700, 0.7, expr="smug", pose="hold")], cx=540, bgOpts=BRENDA_HOUSE), dict(flag="ruler.")),
    ("Her husband Gary was the HOA treasurer,", W("house", [C("gary", 540, 1700, 0.7, expr="neutral", pose="wave")], bgOpts=BRENDA_HOUSE)),
    ("a quiet man who waved at everybody, and never said much.", F("house", C("gary", 540, 1700, 0.7, expr="happy", look=0.3, pose="wave"), 1.8, 110, bgOpts=BRENDA_HOUSE)),
    ("So, the day after Thanksgiving,", W("garage", [C("okafor", 330, expr="neutral", look=1, pose="hold"), C("tess", 760, expr="happy", look=-1, flip=True, pose="hold")])),
    ("the lights went up, exactly like Dad wanted.", H(cy=780)),
    ("And the next morning, there was a letter taped to my front door.", I(notice(["Section 4.2", "Holiday lighting must be", "white, tasteful, and", "off by 9:00 PM"], "$100 / DAY"), "#cfd6dd", 1.08, 1000, tod="day")),
    ("One hundred dollars a day.", I(notice(["Section 4.2", "Holiday lighting must be", "white, tasteful, and", "off by 9:00 PM"], "$100 / DAY"), "#cfd6dd", 1.6, 1250, 0.08, tod="day"), dict(hi=["hundred"], flag="day.")),
    ("I walked over and knocked on her door,", W("house", [C("tess", 400, 1330, 0.5, expr="neutral", look=1), C("brenda", 620, 1330, 0.5, expr="smug", look=-1, flip=True)], cy=960, bgOpts=BRENDA_HOUSE)),
    ("and I explained about my dad, and the hospital.", F("house", C("tess", 400, expr="sad", look=1, talking=True), 1.8, 120, bgOpts=BRENDA_HOUSE)),
    ("She just smiled.", F("house", C("brenda", 700, expr="smug", look=-1, flip=True), 1.9, -120, bgOpts=BRENDA_HOUSE)),
    ("Rules are rules, Tess.", F("house", C("brenda", 700, expr="smug", look=-1, flip=True, talking=True), 1.8, -120, bgOpts=BRENDA_HOUSE), dict(who="b", label="BRENDA")),
    ("Your father got away with a lot on this street.", F("house", C("brenda", 700, expr="smug", look=-0.6, flip=True, talking=True, pose="crossed"), 2.1, -120, 0.05, bgOpts=BRENDA_HOUSE), dict(who="b", label="BRENDA", flag="street.")),
    ("I showed the letter to Mr. Okafor, and he laughed.", M("garage", [C("okafor", 420, expr="happy", look=0.8, pose="hold"), C("tess", 800, expr="neutral", look=-1, flip=True)], cx=600)),
    ("Your dad got one of those every single year.", F("garage", C("okafor", 420, expr="happy", look=0.8, talking=True), 1.8, 120), dict(who="o", label="MR. OKAFOR")),
    ("He never paid one. He framed them.", F("garage", C("okafor", 420, expr="smug", look=0.8, talking=True, pose="point"), 2.0, 120), dict(who="o", label="MR. OKAFOR")),
    ("And he pointed at the garage wall.", shot("garage", "day", [], [], {"from": [560, 560, 1.4], "to": [560, 550, 1.55]}, bgOpts={"frames": 11})),
    ("Eleven framed letters, in a neat little row.", shot("garage", "day", [], [], {"from": [560, 480, 2.2], "to": [560, 470, 2.4]}, bgOpts={"frames": 11}), dict(hi=["eleven"])),
    ("I'd walked past them my whole life and never once read them.", F("garage", C("tess", 540, expr="shock", look=0.2), 1.9, 120, bgOpts={"frames": 11})),
    ("Dad never explained why he didn't pay, and he never got in trouble.", F("garage", C("tess", 540, expr="neutral", look=0), 1.7, -120, bgOpts={"frames": 11})),
    ("So I didn't pay either.", F("garage", C("tess", 540, expr="smug", pose="crossed"), 1.6, 120, bgOpts={"frames": 11})),
    ("Brenda did not like that.", F("house", C("brenda", 540, expr="angry", look=0.3), 1.8, 120, bgOpts=BRENDA_HOUSE)),
    ("That week, she posted in the neighborhood group chat.", M("house", [C("brenda", 540, expr="smug", pose="phone")], cx=560, bgOpts=BRENDA_HOUSE), dict(gap=4.2)),
    ("Then she called the county about traffic,", I(dict(kind="cone", s=1.0), "#d8d8d0", 1.08, 1100, tod="day")),
    ("and got a parking ban on our street after six p.m.,", W("street", [], [dict(kind="cone", x=150, y=1650, s=0.55), dict(kind="cone", x=540, y=1650, s=0.55), dict(kind="cone", x=930, y=1650, s=0.55)], cy=1200, tod="dusk"), dict(flag="p.m.,")),
    ("so nobody could stop to see the lights.", F("street", C("tess", 540, expr="angry", look=0.2), 1.8, 120, tod="dusk")),
    ("Every morning, there was a new letter.", I(notice(["Section 4.2", "Continued violation", "Day 14"], "$1,400"), "#cfd6dd", 1.1, 1000, tod="day")),
    ("The fines hit fourteen hundred. Then twenty two hundred.", I(notice(["Section 4.2", "Continued violation", "Day 22"], "$2,200"), "#cfd6dd", 1.25, 1150, 0.08, tod="day")),
    ("Then, the first week of December, a different letter came,", I(notice(["NOTICE OF LIEN", "Lot 1, Juniper Court", "Balance due"], "$3,100", title="FINAL NOTICE"), "#4b3a5e", 1.08, 1000)),
    ("on heavier paper.", I(notice(["NOTICE OF LIEN", "Lot 1, Juniper Court", "Balance due"], "$3,100", title="FINAL NOTICE"), "#4b3a5e", 1.4, 800, 0.08)),
    ("The HOA had put a lien on my house.", I(notice(["NOTICE OF LIEN", "Lot 1, Juniper Court", "Balance due"], "$3,100", title="FINAL NOTICE", stamp="LIEN", at=0.4), "#4b3a5e", 1.12, 1000, 0.08), dict(mood="reveal", hi=["lien"], **HIT)),
    ("If it wasn't paid by January first,", I(notice(["If unpaid by Jan 1,", "the Association may", "begin foreclosure."], title="FINAL NOTICE"), "#4b3a5e", 1.12, 1000, 0.1)),
    ("they could start foreclosure.", F("living", C("tess", 540, expr="shock"), 2.4, 0, 0.12, fx=["shake"]), dict(hi=["foreclosure."])),
    ("Brenda could take my dad's house, over Christmas lights.", H(cy=800, tod="dusk"), dict(flag="lights.")),

    # ───────── chapter 3 · The Offer ─────────
    ("Two days later, another letter came.", I(dict(kind="envelope", s=1.2, front=True, skin="#e8b48c"), "#5b4636", 1.1, 1080), CH(3, "The Offer")),
    ("This one was from a company I'd never heard of.", I(notice(["We buy houses fast,", "as is, for cash.", "Offer for Lot 1:"], "$210,000", head="HHP HOLDINGS LLC", title="CASH OFFER"), "#5b4636", 1.08, 1000)),
    ("HHP Holdings. They wanted to buy my house, for cash,", I(notice(["We buy houses fast,", "as is, for cash.", "Offer for Lot 1:"], "$210,000", head="HHP HOLDINGS LLC", title="CASH OFFER"), "#5b4636", 1.3, 820, 0.08), dict(hi=["hhp"])),
    ("for about half of what it was worth.", I(notice(["We buy houses fast,", "as is, for cash.", "Offer for Lot 1:"], "$210,000", head="HHP HOLDINGS LLC", title="CASH OFFER"), "#5b4636", 1.5, 1230, 0.08)),
    ("To help with my, quote, current financial difficulties.", F("living", C("tess", 540, expr="disgust", pose="hold", look=0.3), 1.8, 120)),
    ("Which was weird, because the only financial difficulty I had,", F("living", C("tess", 540, expr="neutral", pose="hold", look=0), 1.9, -120)),
    ("was a lien that nobody else knew about.", F("living", C("tess", 540, expr="scared", pose="hold", look=0), 2.3, 0, 0.1), dict(mood="reveal")),
    ("Mr. Okafor didn't say anything.", F("garage", C("okafor", 540, expr="neutral", look=0.3), 1.8, 120)),
    ("He just put on his good coat and drove to the county records office.", W("lawoffice", [C("okafor", 540, expr="neutral", pose="hold")])),
    ("He was gone the whole afternoon.", I(dict(kind="clock", s=1.4, hour=5), "#5b4636", 1.08, 950)),
    ("When he came back, he sat down at my kitchen table,", W("kitchen", [C("okafor", 380, expr="angry", look=1), C("tess", 760, expr="neutral", look=-1, flip=True)])),
    ("and slid a printout across to me.", I(notice(["Registered agent:", "", "BRENDA K. HOLLIS"], head="SECRETARY OF STATE", title="HHP HOLDINGS LLC", paper="#f6efdc"), "#5b4636", 1.1, 1000)),
    ("The registered owner of HHP Holdings,", I(notice(["Registered agent:", "", "BRENDA K. HOLLIS"], head="SECRETARY OF STATE", title="HHP HOLDINGS LLC", paper="#f6efdc"), "#5b4636", 1.5, 950, 0.08)),
    ("was Brenda Hollis.", F("house", C("brenda", 540, expr="smug", look=0), 2.4, 0, 0.12, bgOpts=BRENDA_HOUSE), dict(mood="reveal", hi=["brenda", "hollis."], flag="hollis.", **HIT)),
    ("And it got worse.", F("kitchen", C("okafor", 380, expr="angry", look=1, talking=True), 1.8, 120)),
    ("Remember the Parks, at number seven?", F("kitchen", C("okafor", 380, expr="neutral", look=1, talking=True), 1.8, 120), dict(who="o", label="MR. OKAFOR")),
    ("They had a basketball hoop.", I(notice(["Section 6.4", "Unapproved sports", "equipment"], "$4,800"), "#5b4636", 1.1, 1000)),
    ("Brenda fined them for a year, then put a lien on their house too,", I(notice(["NOTICE OF LIEN", "Lot 7, Juniper Court"], "$4,800", title="FINAL NOTICE", stamp="LIEN", at=0.5), "#5b4636", 1.12, 1000, 0.08)),
    ("and they panicked and sold, last spring.", W("house", [C("c2", 400, 1330, 0.5, expr="sad", pose="hold"), C("c3", 620, 1330, 0.5, expr="cry")], [dict(kind="boxes", x=900, y=1300, s=0.5)], cy=960, bgOpts={"house": "#d9c3a0"})),
    ("Cheap, to a quick cash buyer.", I(dict(kind="sign", s=0.9, text="SOLD", col="#c0392b", sub="HHP Holdings LLC"), "#5b4636", 1.08, 950, 0.1)),
    ("Six months later, it was resold for a hundred and forty thousand more.", I(dict(kind="money", s=1.4), "#5b4636", 1.15, 1000, 0.1), dict(hi=["forty", "thousand"], flag="more.")),
    ("The fines were never about my lights.", F("kitchen", C("tess", 760, expr="shock", look=-1, flip=True), 2.0, -120)),
    ("They were about my land.", I(dict(kind="map", s=0.9, pin=0), "#5b4636", 1.25, 980, 0.1), dict(mood="reveal", hi=["land."])),
    ("Lot One is the old farm, two whole acres,", I(dict(kind="map", s=0.9, pin=0), "#5b4636", 1.6, 920, 0.08)),
    ("with room for three brand new houses.", W("street", cy=1180, tod="dusk")),
    ("And a lien was the cheapest way to get it.", F("house", C("brenda", 540, expr="smug", look=0.4, pose="crossed"), 2.0, 120, bgOpts=BRENDA_HOUSE)),
    ("I wanted to march over there right then.", F("kitchen", C("tess", 760, expr="angry", look=-1, flip=True, pose="fist"), 1.8, -120)),
    ("But Mr. Okafor put his hand on mine, and said,", M("kitchen", [C("okafor", 380, expr="neutral", look=1), C("tess", 760, expr="angry", look=-1, flip=True)], cx=560)),
    ("Not yet. Let her keep talking.", F("kitchen", C("okafor", 380, expr="smug", look=1, talking=True), 2.0, 120), dict(who="o", label="MR. OKAFOR")),
    ("Leave the paperwork to an old electrician.", F("kitchen", C("okafor", 380, expr="smug", look=0.8, talking=True, pose="point"), 2.2, 120, 0.05), dict(who="o", label="MR. OKAFOR")),

    # ───────── chapter 4 · Charity Night ─────────
    ("Every year, on December twentieth, we have Charity Night.", W("street", crowd("happy", 1), tod="night"), CH(4, "Charity Night")),
    ("A church choir on the porch, hot cocoa, a guy dressed as Santa,", LAWN([("c1", "happy"), ("c3", "happy"), ("c2", "happy"), ("tess", "happy")])),
    ("and the donations that night usually beat the rest of the month combined.", I(dict(BOX, cash=True), "#3a3f5a", 1.1, 1000, 0.1, tod="night")),
    ("Two hundred people came, even with the parking ban.", W("street", crowd("happy", 0.6) + [C("c1", 960, 1700, 0.72, expr="happy", look=-1, flip=True)], tod="night")),
    ("Lily stood guard in a Santa hat, thanking every single person.", M("street", [LILY(540, expr="happy", pose="wave")], [dict(BOX, x=820, y=1520, s=0.35)], cx=620, tod="night")),
    ("And at nine o'clock exactly,", I(dict(kind="clock", s=1.4, hour=9), NIGHT, 1.08, 950, tod="night")),
    ("everything went black.", H(off=True, cy=820), dict(mood="reveal", **HIT)),
    ("People screamed, a kid started crying,", W("street", crowd("scared", 1), tod="night", fx=["shake"])),
    ("and Mr. Okafor ran around the side of the house with a flashlight.", M("house", [C("okafor", 900, 1330, 0.5, expr="scared", look=-1, flip=True)], [LIGHTS(True)], cx=860, tod="night")),
    ("The main cord had been cut, behind the bushes.", I(CUT, NIGHT, 1.15, 900, 0.1, tod="night")),
    ("Clean through, with bolt cutters.", I(CUT, NIGHT, 1.7, 940, 0.08, tod="night"), dict(hi=["bolt", "cutters."])),
    ("It took him twenty minutes to splice it back together.", F("house", C("okafor", 540, expr="angry", look=0.3, pose="hold"), 1.8, 120, tod="night")),
    ("And when the lights came back on,", H(cy=820)),
    ("Lily was standing next to an empty post,", M("street", [LILY(540, expr="shock", look=0.5)], cx=560, tod="night")),
    ("where the donation box used to be.", F("street", LILY(540, expr="cry", look=0.3), 1.9, 100, tod="night"), dict(hi=["box"], flag="be.")),
    ("Three thousand, two hundred dollars.", I(dict(kind="money", s=1.4), NIGHT, 1.2, 1000, -0.08, tod="night"), dict(hi=["three", "thousand,"])),
    ("I called the police, and Officer Price took a report.", M("street", [C("price", 760, expr="neutral", look=-1, flip=True, pose="hold"), C("tess", 360, expr="sad", look=1)], cx=560, tod="night")),
    ("She asked if I'd been having any money problems lately.", F("street", C("price", 760, expr="neutral", look=-1, flip=True, talking=True), 1.8, -120, tod="night")),
    ("I didn't understand why she asked, until the next morning.", F("street", C("tess", 360, expr="neutral", look=1), 1.9, 120, tod="night")),
    ("Brenda had posted to the entire neighborhood.", M("house", [C("brenda", 540, expr="smug", pose="phone")], cx=560, bgOpts=BRENDA_HOUSE), dict(gap=4.4)),
    ("And people believed her.", W("street", crowd("disgust", 1))),
    ("Neighbors I'd known my whole life stopped waving.", M("street", crowd("disgust", -1), cx=520, z=1.3)),
    ("Somebody left a note in my mailbox that just said, thief.", I(dict(kind="note", s=0.85, lines=["THIEF."], rot=0.06), "#3a3f5a", 1.12, 1000, 0.12, tod="night"), dict(hi=["thief."])),
    ("And then the hospital called.", F("living", C("tess", 540, expr="scared", pose="phone", look=0.3), 1.8, 120)),
    ("Very politely, they said they'd be pausing our partnership,", W("hospital", [], [BED])),
    ("until the investigation was finished.", F("living", C("tess", 540, expr="cry", pose="phone", look=0), 1.9, 120)),
    ("Twenty two years of my dad's work, gone in one night.", H(off=True, cy=800, tod="dusk")),
    ("That evening, I sat in his garage, and I cried in front of those eleven letters.", W("garage", [C("tess", 540, expr="cry")], bgOpts={"frames": 11})),
    ("Lily came over, still in her Santa hat,", M("garage", [LILY(380, expr="sad", look=1), C("tess", 760, expr="cry", look=-1, flip=True)], cx=560, bgOpts={"frames": 11})),
    ("and asked me a question I couldn't answer.", F("garage", LILY(380, expr="sad", look=1), 1.8, 110, bgOpts={"frames": 11})),
    ("Who steals from sick kids?", F("garage", LILY(380, expr="cry", look=1, talking=True), 2.1, 110, bgOpts={"frames": 11}), dict(who="h", label="LILY")),
    ("And that's when Mr. Okafor sat straight up in his chair.", F("garage", C("okafor", 540, expr="shock", look=0.3), 1.9, 120, bgOpts={"frames": 11}), dict(new_take=True)),
    ("The box. Back in twenty fifteen, somebody stole it once before,", F("garage", C("okafor", 540, expr="neutral", look=0.3, talking=True), 1.8, 120, bgOpts={"frames": 11}), dict(who="o", label="MR. OKAFOR")),
    ("and your father glued a tracker inside the lid.", F("garage", C("okafor", 540, expr="smug", look=0.3, talking=True, pose="point"), 2.0, 120, bgOpts={"frames": 11}), dict(who="o", label="MR. OKAFOR", hi=["tracker"])),
    ("He was paranoid, your father.", F("garage", C("okafor", 540, expr="happy", look=0.3, talking=True), 2.2, 120, 0.05, bgOpts={"frames": 11}), dict(who="o", label="MR. OKAFOR")),
    ("It took us an hour to find the login in Dad's old email.", W("kitchen", [C("okafor", 330, expr="neutral", look=1), C("tess", 760, expr="neutral", look=-1, flip=True)])),
    ("The battery was down to four percent.", I(dict(BOX, tag=True), "#3a3f5a", 1.6, 1150, 0.06, tod="night")),
    ("But the little red pin still showed up on the map.", I(dict(kind="map", s=0.9, pin=5), "#3a3f5a", 1.1, 1000, 0.1, tod="night")),
    ("Not a pawn shop. Not some stranger's car.", I(dict(kind="map", s=0.9, pin=5), "#3a3f5a", 1.3, 1000, 0.06, tod="night")),
    ("The box was sitting inside our own HOA clubhouse,", I(dict(kind="map", s=0.9, pin=5), "#3a3f5a", 1.8, 1050, 0.08, tod="night"), dict(mood="reveal", hi=["clubhouse,"], **HIT)),
    ("three hundred feet from my front door.", F("kitchen", C("tess", 760, expr="shock", look=-1, flip=True), 2.2, -120, fx=["shake"])),
    ("And there were only two keys to that clubhouse.", I(dict(kind="keys", s=1.0, n=2), "#3a3f5a", 1.1, 1000, 0.1, tod="night")),
    ("Brenda had one. And her husband Gary had the other.", M("house", [C("brenda", 380, 1700, 0.7, expr="smug", look=1), C("gary", 720, 1700, 0.7, expr="neutral", look=-1, flip=True)], cx=560, bgOpts=BRENDA_HOUSE), dict(flag="other.")),

    # ───────── chapter 5 · The Meeting ─────────
    ("Brenda had already called an emergency HOA meeting,", W("meeting", crowd("neutral", 0.5), bgOpts=CLUB), CH(5, "The Meeting")),
    ("for the very next night, December twenty second.", I(dict(kind="calendar", s=1.0, marks=[22]), "#cfd6dd", 1.08, 1000, tod="day")),
    ("There was only one item on the agenda.", I(notice(["1. Vote to begin", "foreclosure on", "Lot 1"], head="JUNIPER COURT HOA", title="AGENDA"), "#cfd6dd", 1.1, 1000, tod="day")),
    ("A vote to begin foreclosure on my house.", I(notice(["1. Vote to begin", "foreclosure on", "Lot 1"], head="JUNIPER COURT HOA", title="AGENDA"), "#cfd6dd", 1.5, 1000, 0.08, tod="day"), dict(hi=["foreclosure"], flag="house.")),
    ("The clubhouse was packed.", W("meeting", crowd("neutral", 0.5) + [C("c1", 960, 1700, 0.72, expr="disgust", look=-1, flip=True)], bgOpts=CLUB)),
    ("Brenda stood at the front in a red blazer, with a slideshow.", M("meeting", [C("brenda", 540, expr="smug", pose="point")], cx=560, bgOpts=CLUB)),
    ("Lot One has been a problem on this street for twenty two years.", F("meeting", C("brenda", 540, expr="smug", look=0.4, talking=True), 1.8, 120, bgOpts=CLUB), dict(who="b", label="BRENDA")),
    ("Tonight, we finally fix it.", F("meeting", C("brenda", 540, expr="smug", look=0.4, talking=True, pose="fist"), 2.1, 120, 0.05, bgOpts=CLUB), dict(who="b", label="BRENDA", flag="it.")),
    ("Gary sat beside her with the treasurer's binder, staring at the floor.", F("meeting", C("gary", 760, expr="sad", look=-0.3, flip=True, pose="hold"), 1.8, -120, bgOpts=CLUB)),
    ("Then Mr. Okafor stood up, with a folder under his arm.", M("meeting", [C("okafor", 330, expr="neutral", look=1, pose="hold"), C("brenda", 760, expr="disgust", look=-1, flip=True)], cx=540, bgOpts=CLUB)),
    ("Before anybody votes, Brenda,", F("meeting", C("okafor", 330, expr="neutral", look=1, talking=True), 1.8, 130, bgOpts=CLUB), dict(who="o", label="MR. OKAFOR")),
    ("you should read what I found at the county.", F("meeting", C("okafor", 330, expr="smug", look=1, talking=True, pose="point"), 2.0, 130, bgOpts=CLUB), dict(who="o", label="MR. OKAFOR")),
    ("It was the original HOA paperwork, from nineteen ninety eight.", I(notice(["Covenants apply to", "Lots 2 through 12", "of Juniper Court."], head="WILLOW CREEK COUNTY", title="DECLARATION · 1998", paper="#f6efdc", seal=True), "#cfd6dd", 1.08, 1000, tod="day")),
    ("The rules covered lots two through twelve.", I(notice(["Covenants apply to", "Lots 2 through 12", "of Juniper Court."], head="WILLOW CREEK COUNTY", title="DECLARATION · 1998", paper="#f6efdc", seal=True), "#cfd6dd", 1.55, 950, 0.08, tod="day"), dict(hi=["two", "through", "twelve."])),
    ("My house was already there, and my dad never signed.", I(dict(kind="map", s=0.9, pin=0), "#cfd6dd", 1.4, 940, 0.08, tod="day")),
    ("Lot One was never in this HOA. Not for a single day.", F("meeting", C("okafor", 330, expr="smug", look=1, talking=True, pose="crossed"), 2.1, 130, bgOpts=CLUB), dict(who="o", label="MR. OKAFOR", hi=["never"])),
    ("Every fine, every letter, and that lien, were worthless.", I(notice(["NOTICE OF LIEN", "Lot 1, Juniper Court", "Balance due"], "$3,100", title="FINAL NOTICE", stamp="VOID", at=0.3), "#cfd6dd", 1.12, 1000, 0.08, tod="day"), dict(mood="reveal", hi=["worthless."], **HIT)),
    ("And suddenly, those eleven framed letters made perfect sense.", shot("garage", "day", [], [], {"from": [560, 480, 2.0], "to": [560, 470, 2.3]}, bgOpts={"frames": 11})),
    ("Dad knew the whole time.", F("meeting", C("tess", 540, expr="cry", look=0), 1.8, 120, bgOpts=CLUB)),
    ("Brenda's face went bright red.", F("meeting", C("brenda", 540, expr="shock"), 2.2, 120, bgOpts=CLUB, fx=["shake"])),
    ("That's a clerical issue, and it doesn't change the theft.", F("meeting", C("brenda", 540, expr="angry", look=0.4, talking=True, pose="point"), 1.8, 120, bgOpts=CLUB), dict(who="b", label="BRENDA")),
    ("She stole three thousand dollars from sick children!", F("meeting", C("brenda", 540, expr="angry", look=0.6, talking=True, pose="point"), 2.1, 120, 0.05, bgOpts=CLUB), dict(who="b", label="BRENDA", flag="children!")),
    ("And that was my cue.", F("meeting", C("tess", 540, expr="smug", look=0), 1.8, 120, bgOpts=CLUB)),
    ("Officer Price, could you open the storage closet?", F("meeting", C("tess", 540, expr="smug", look=0.6, talking=True, pose="point"), 1.9, 120, bgOpts=CLUB)),
    ("Officer Price had been standing at the back the whole time.", W("meeting", [C("price", 900, expr="neutral", look=-1, flip=True)] + crowd("shock", 1)[:2], bgOpts=CLUB)),
    ("She opened the closet, and moved a stack of folding chairs.", M("meeting", [C("price", 700, expr="neutral", look=-1, flip=True, pose="hold")], cx=700, bgOpts=CLUB)),
    ("Behind them was my dad's wooden box.", I(dict(BOX, cash=True), "#cfd6dd", 1.15, 1000, 0.1, tod="day"), dict(mood="reveal", **HIT)),
    ("The lock was cut, but the money was still inside.", I(dict(BOX, cash=True), "#cfd6dd", 1.5, 1050, 0.08, tod="day")),
    ("She never wanted the cash.", F("meeting", C("tess", 540, expr="angry", look=0.3), 1.8, -120, bgOpts=CLUB)),
    ("She just wanted everybody to believe I took it.", F("meeting", C("tess", 540, expr="angry", look=0.3, pose="crossed"), 2.1, -120, 0.05, bgOpts=CLUB)),
    ("The whole room turned and looked at Brenda.", W("meeting", crowd("shock", 1) + [C("brenda", 960, expr="scared", look=-1, flip=True)], bgOpts=CLUB)),
    ("Gary must have put it there. Gary has a key!", F("meeting", C("brenda", 540, expr="scared", look=0.8, talking=True, pose="point"), 1.8, 120, bgOpts=CLUB), dict(who="b", label="BRENDA")),
    ("And then, quiet Gary stood up.", M("meeting", [C("gary", 540, expr="neutral", look=0, pose="hold")], cx=560, bgOpts=CLUB), dict(new_take=True)),
    ("For the first time in two years, I heard him raise his voice.", F("meeting", C("gary", 540, expr="angry", look=-0.3, pose="hold"), 1.8, 120, bgOpts=CLUB)),
    ("No, Brenda. I watched you carry it in.", F("meeting", C("gary", 540, expr="angry", look=-0.6, talking=True, pose="point"), 1.8, 120, bgOpts=CLUB), dict(who="k", label="GARY")),
    ("And I'm done covering for you.", F("meeting", C("gary", 540, expr="angry", look=-0.6, talking=True), 2.1, 120, 0.05, bgOpts=CLUB), dict(who="k", label="GARY")),
    ("He opened the treasurer's binder, right there on the table.", I(notice(["HOA reserve fund", "Landscaping: B. Hollis", "Pool: B. Hollis", "Missing:"], "$19,000", head="TREASURER'S REPORT", title="2026 ACCOUNTS"), "#cfd6dd", 1.08, 1000, tod="day")),
    ("The HOA account was short nineteen thousand dollars.", I(notice(["HOA reserve fund", "Landscaping: B. Hollis", "Pool: B. Hollis", "Missing:"], "$19,000", head="TREASURER'S REPORT", title="2026 ACCOUNTS"), "#cfd6dd", 1.5, 1230, 0.08, tod="day"), dict(hi=["nineteen", "thousand"], flag="dollars.")),
    ("Brenda's new patio, her landscaping, her pool cleaner,", I(notice(["HOA reserve fund", "Landscaping: B. Hollis", "Pool: B. Hollis", "Missing:"], "$19,000", head="TREASURER'S REPORT", title="2026 ACCOUNTS"), "#cfd6dd", 1.4, 880, 0.06, tod="day")),
    ("all paid for with our fines.", F("meeting", C("brenda", 540, expr="cry", look=0.3), 2.0, 120, bgOpts=CLUB)),
    ("Officer Price walked up to the front.", M("meeting", [C("brenda", 330, expr="scared", look=1), C("price", 760, expr="neutral", look=-1, flip=True)], cx=540, bgOpts=CLUB)),
    ("Mrs. Hollis, I'm going to need you to come with me.", F("meeting", C("price", 760, expr="angry", look=-1, flip=True, talking=True), 1.8, -130, bgOpts=CLUB), dict(who="g", label="OFFICER PRICE")),
    ("The vote happened anyway.", W("meeting", crowd("happy", 1), bgOpts=CLUB)),
    ("Just not the one Brenda planned.", I(notice(["Remove B. Hollis", "as President"], "11 - 0", head="JUNIPER COURT HOA", title="VOTE"), "#cfd6dd", 1.1, 1000, 0.1, tod="day"), dict(hi=["planned."])),
    ("Eleven to nothing, to remove her as president.", F("meeting", C("okafor", 540, expr="smug", look=0.3), 1.8, 120, bgOpts=CLUB)),

    # ───────── chapter 6 · The Update ─────────
    ("So, here's the update.", F("living", C("tess", 540, expr="happy", look=0), 1.7, 120), CH(6, "The Update")),
    ("Brenda was charged with theft and criminal mischief,", F("street", C("brenda", 540, expr="sad", look=-0.3), 1.8, 120)),
    ("and the state is now looking very closely at HHP Holdings.", I(dict(kind="sign", s=0.9, text="UNDER REVIEW", col="#2f3e5c", sub="HHP Holdings LLC"), "#cfd6dd", 1.08, 950, 0.1, tod="day")),
    ("The Parks family got a lawyer, and they're suing to get their house back.", W("house", [C("c2", 400, 1330, 0.5, expr="angry", pose="point"), C("c3", 620, 1330, 0.5, expr="smug")], cy=960, bgOpts={"house": "#d9c3a0"})),
    ("Last I heard, there's a for sale sign on Brenda's lawn.", I(dict(kind="sign", s=0.9, text="FOR SALE", col="#c0392b"), "#cfd8dc", 1.08, 950, 0.1, tod="day")),
    ("Gary moved into a little apartment across town,", W("street", [C("gary", 540, expr="neutral", pose="hold")], [dict(kind="boxes", x=880, y=1650, s=0.5)])),
    ("but he's still our treasurer, and he's doing a really good job.", F("street", C("gary", 540, expr="happy", look=0.3), 1.8, 120)),
    ("The hospital called back the day after the meeting, and apologized.", W("hospital", [], [BED])),
    ("So on Christmas Eve, we had a second Charity Night.", W("street", crowd("happy", 1), tod="night"), dict(new_take=True)),
    ("And Lily got to flip the switch.", M("house", [LILY(540, expr="happy", pose="hold") | {"y": 1330, "s": 0.4}], [LIGHTS(True)], cx=540, tod="night")),
    ("Forty thousand lights, all at once.", H(cy=780), dict(hi=["forty", "thousand"])),
    ("But here's the part that got me.", F("street", C("tess", 540, expr="cry", look=0.3), 1.8, 120, tod="night")),
    ("When I looked down the street,", W("street", cy=1180, tod="night")),
    ("every single house on Juniper Court had lights up.", W("street", [], [dict(kind="lights", mode="string", x=540, y=900, s=1.0)], cy=1100, tod="night"), dict(hi=["every"])),
    ("Even the Hollis house. Gary came back just to hang them.", W("house", [C("gary", 540, 1330, 0.5, expr="happy", pose="wave")], [LIGHTS()], cy=960, tod="night", bgOpts=BRENDA_HOUSE)),
    ("That night, the box raised forty one thousand dollars.", I(dict(BOX, cash=True), "#3a3f5a", 1.15, 1000, 0.1, tod="night"), dict(hi=["forty", "one"])),
    ("A new record, by a lot.", F("street", LILY(540, expr="happy", look=0.2, pose="hold"), 1.8, 100, tod="night")),
    ("Lily counted it at my kitchen table, with her tongue sticking out.", W("kitchen", [LILY(380, expr="happy", look=1, pose="hold"), C("tess", 760, expr="happy", look=-1, flip=True)], [dict(kind="money", x=560, y=1400, s=0.6, front=True)])),
    ("And at the January meeting, the HOA voted to rewrite section four point two.", W("meeting", crowd("happy", 0.5), bgOpts={"slide": "SECTION 4.2", "credit": "January meeting"})),
    ("It now says, holiday lights, as many as you want.", I(notice(["Holiday lighting:", "as many as", "you want."], head="JUNIPER COURT HOA", title="SECTION 4.2"), "#e9b872", 1.1, 1000, 0.1, tod="day"), dict(hi=["many"])),
    ("Mr. Okafor still complains about the extension cords.", F("garage", C("okafor", 540, expr="disgust", look=0.3, pose="hold"), 1.8, 120)),
    ("And on the garage wall, next to Dad's eleven letters,", shot("garage", "day", [], [], {"from": [560, 560, 1.4], "to": [560, 550, 1.55]}, bgOpts={"frames": 12})),
    ("there's a twelfth one now. Mine.", shot("garage", "day", [], [], {"from": [700, 520, 2.2], "to": [700, 510, 2.45]}, bgOpts={"frames": 12}), dict(hi=["twelfth"])),
    ("So, tell me honestly.", F("living", C("tess", 540, expr="neutral", look=0), 1.7, 120), dict(new_take=True)),
    ("If you got those letters, and your house was on the line,", F("living", C("tess", 540, expr="sad", look=0), 1.9, 100, 0.05)),
    ("would you have paid the fines just to keep the peace?", F("living", C("tess", 540, expr="neutral", look=0), 2.2, 60, 0.06), dict(mood="question")),
]

STORY = {
    "slug": "saga_2026-12-10", "engine": "ink", "style": "stick", "landscape": True, "title": "The Saga: Lot One",
    "voices": {"n": {"af_heart": 0.5, "af_nicole": 0.5}, "h": {"af_bella": 0.7, "af_sarah": 0.3}, "g": {"af_sarah": 0.6, "bf_emma": 0.4},
               "b": {"af_nova": 0.6, "bf_isabella": 0.4}, "o": {"bm_george": 0.7, "am_onyx": 0.3}, "k": {"am_eric": 0.6, "bm_daniel": 0.4}},
    "speed": {"n": 1.24, "h": 1.2, "g": 1.2, "b": 1.2, "o": 1.2, "k": 1.2},
    "pitch": {"n": -0.6, "h": 0.8, "g": 0.0, "b": 0.3, "o": -0.8, "k": -0.5}, "directed": True,
    "brand": {"name": "Do The Do", "handle": "dothado"}, "cast": CAST, "music_style": "cine", "music_seed": 33,
    "captionColor": "#ffe7a3", "accent": "#e86a5a", "lines": [],
    "threads": [
        {"title": "🏡 Juniper Court Neighbors", "start_line": 0, "end_line": 0, "first": 1.6, "every": 1.1, "hold": 0.8, "msgs": [
            {"from": "them", "name": "Brenda (HOA President)", "text": "Reminder: Lot 1 now owes $1,400 in fines 🙂", "flag": True},
            {"from": "them", "name": "Dave, #4", "text": "Brenda it's for a children's hospital"},
            {"from": "them", "name": "Brenda (HOA President)", "text": "Then they can donate QUIETLY.", "flag": True},
        ]},
        {"title": "🏡 Juniper Court Neighbors", "start_line": 0, "end_line": 0, "first": 1.6, "every": 1.2, "hold": 0.8, "msgs": [
            {"from": "them", "name": "Brenda (HOA President)", "text": "Has anyone asked where that box money ACTUALLY goes?", "flag": True},
            {"from": "them", "name": "Brenda (HOA President)", "text": "A 'theft' the same week Lot 1 owes us $3,100. Convenient. 🤔", "flag": True},
            {"from": "them", "name": "Karen, #9", "text": "omg. I always wondered"},
        ]},
    ],
    "verdict": {"question": "WOULD YOU HAVE…", "options": ["💸 PAID THE FINES", "🎄 KEPT THE LIGHTS ON"], "cta": "TELL ME IN THE COMMENTS 👇", "dur": 4.0,
                "line": {"who": "n", "text": "Tell me in the comments.", "mood": "question"}},
}
for text, sh, *rest in L:
    extra = dict(rest[0]) if rest else {}
    extra.setdefault("gap", 0.26 if text.endswith((".", "?", "!")) else 0.14)
    STORY["lines"].append(dict(text=text, shot=sh, **extra))

# the two group-chat threads sit on the lines that set them up
_idx = {d["text"]: i for i, d in enumerate(STORY["lines"])}
for th, key in zip(STORY["threads"], ["That week, she posted in the neighborhood group chat.", "Brenda had posted to the entire neighborhood."]):
    th["start_line"] = th["end_line"] = _idx[key]

if __name__ == "__main__":
    build(STORY)
