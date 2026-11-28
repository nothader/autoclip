"""What if your parents took your phone for a week? 30 s Short (film look).
Structure: MOCKUMENTARY — a calm nature-documentary narrator ("NARRATOR 🎙️", bm_george, slow) studies "the teenager" through
seven phoneless days, one lower-third per day, each in a new place (kitchen confiscation, bedroom nightstand with only the
charger, the hallway landline with Grandpa, the school hallway meme you missed, the cafeteria menu read twice, the street
"outside", family board-game night with an undefeated Dad, the 2,847-notification return). Opens on Mom holding your phone
over the glass PHONE JAIL jar (no cold-open rewind, no stage stamps, no time meter race, no training tape).
Ending: CALLBACK + part-2 tease — you'd rather finish the board game, and Mom locks DAD's phone in the same jar with the same line.
Real fact: Common Sense Media — teens use an average of nine hours of entertainment media a day, not counting school or homework.
Source: https://www.commonsensemedia.org/kids-action/articles/tweens-teens-and-screens-what-our-new-research-uncovers
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "dink"))
from kit import Story, Set, cam, say, badge, stamp, floaty, label, emoji, meter, INDOOR, DAY, SUNNY, NIGHT, DAWN  # noqa: E402
from assets import (O, SKIN, person, people, screen_ui, text, lamp, kitchen_home, bedroom, apartment, street, school_hall,  # noqa: E402
                    lunchroom, front_door, phone_jail, landline, board_game)

ACC = "#e599f7"
s = Story("phone_taken", "What if your parents took your phone for a week?", accent=ACC, look="film",
          hook=["WHAT IF YOUR", "PHONE", "GOT TAKEN FOR A WEEK?"], hook_accent=1, skin=SKIN["deep"], sleeve="#f59f00", mood="epic",
          grade={"tint": [1.02, 1.0, 0.98], "sat": 1.04, "contrast": 1.06, "grain": 0.05})
MOM, DAD, GRAMPS, NARR, FRIEND, SIS = "af_nicole", "am_onyx", "bm_george", "bm_george", "am_puck", "af_sky"
NARR_SPEED = 0.92

MOM_KW = dict(top="#1098ad", bottom="#343a40", outfit="blazer", skin="deep", hair="curly", hair_color="black", earrings=True, feminine=True, seed=41)
DAD_KW = dict(top="#e8590c", bottom="#364fc7", outfit="sweater", skin="deep", hair="buzz", hair_color="black", beard="full", glasses=True, seed=42)


def mom(at, **kw):
    d = dict(MOM_KW); d.update(kw)
    return person(at, **d)


def dad(at, **kw):
    d = dict(DAD_KW); d.update(kw)
    return person(at, **d)


def narr(text_, at=0.3, dur=None):
    return dict(say(text_, NARR, at, name="NARRATOR 🎙️", speed=NARR_SPEED, dur=dur), x=0.5, y=0.3)


def day(n, note):
    return label(f"DAY {n} · {note}", at=0.05, x=0.5, y=0.12, color=ACC, dur=3.0)


KITCHEN = dict(sky=DAY, sun_dir=(2, 8, 6), light=1.6, ambient=1.5)
LIVING = dict(sky=NIGHT, sun_dir=(1, 8, 6), light=1.2, ambient=1.5)

# 1 — HOOK: Mom holds your phone over the PHONE JAIL
m1 = mom((0.3, 0, -2.6), act="talk", expr="smirk", hold="phone", talk=[(0.4, 1.9)])
s.beat(3.6, "Mom took your *phone*", Set(kitchen_home(extra=[m1] + phone_jail((-0.3, 0.9, -1.75))), **KITCHEN),
       cam((-0.1, 1.5, 0.5), (0.05, 1.25, -2.2)), hands="reach",
       say=[say("Seven days. No phone. Starting... NOW.", MOM, 0.4, who=(0.3, 2.0, -2.6), name="MOM")],
       stickers=[stamp("CONFISCATED", 2.4, color=ACC, y=0.55, size=140)], sfx=[{"type": "boing", "at": 2.4}], fx=["punch"])

# 2 — DAY 1, bedroom: you reach for a phone that isn't there
cable = [O("box", (1.16, 0.565, -3.98), [0.26, 0.008, 0.012], "#f8f9fa", material="plastic"),
         O("box", (1.02, 0.57, -3.98), [0.03, 0.012, 0.02], "#ced4da", material="plastic")]
s.beat(3.3, "day 1: just *the charger*", Set(bedroom(wall="#3b4250", blanket="#f59f00", night=True, extra=cable), sky=NIGHT, light=0.9, ambient=1.4),
       cam((0.35, 1.0, -2.9), (1.2, 0.6, -4.0)), hands="reach",
       say=[narr("The teenager reaches for a phone... that is not there.")],
       stickers=[day(1, "phantom thumb"), emoji("😐", 2.2, x=0.8, y=0.32, size=150)], fx=["slowmo"])

# 3 — DAY 2, hallway: Grandpa shows you the landline
gramps = person((-0.25, 0, -1.6), top="#868e96", outfit="sweater", skin="dark", hair="bald", hair_color="gray", beard="mustache",
                glasses=True, age="elder", act="point", expr="proud", ry=25, talk=[(0.35, 2.1)], seed=43)
s.beat(3.4, "day 2: you find a *landline*", Set(front_door() + landline((-0.95, 1.45, -2.1)) + [gramps],
                                                 sky=DAY, sun_dir=(2, 8, -4), light=1.6, ambient=1.5),
       cam((0.15, 1.5, 0.5), (-0.5, 1.4, -1.9)), hands="none",
       say=[say("It's called a LANDLINE. It lives on the wall.", GRAMPS, 0.35, who=(-0.25, 1.95, -1.6), name="GRANDPA", speed=0.95)],
       stickers=[day(2, "ancient tech"), label("📞 1987", who=(-0.95, 1.65, -2.1), at=1.2, side="left", dur=1.8)])

# 4 — DAY 3, school hallway: everybody laughs at a meme you missed
kids = [dict(k, at=list(xyz), act=a, expr=e, ry=0) for k, xyz, a, e in zip(people(3, 61, look="you", age="teen"),
        [(-0.55, 0, -2.2), (0.35, 0, -2.5), (0.95, 0, -3.3)], ["laugh", "phone", "laugh"], ["laugh", "grin", "laugh"])]
kids[0]["hold"] = "phone"
s.beat(3.2, "day 3: you missed *every* joke", Set(school_hall(extra=kids), sky=INDOOR, sun_dir=(1, 8, 6), light=1.4, ambient=1.5),
       cam((0.1, 1.5, 0.4), (0.15, 1.35, -2.4)), hands="shrug",
       say=[say("You had to be there, bro.", FRIEND, 0.3, who=(-0.55, 1.95, -2.2), name="JAYDEN")],
       stickers=[day(3, "out of the loop"), stamp("OUT OF THE LOOP", 1.6, color=ACC, y=0.58, rot=8, size=110)], fx=["dutch"])

# 5 — DAY 4, cafeteria: so bored you read the whole menu + REAL FACT
s.beat(3.4, "day 4: you read the *lunch menu*. twice.", Set(lunchroom(menu="MEATLOAF MONDAY"), sky=INDOOR, sun_dir=(1, 8, 6), light=1.4, ambient=1.5),
       cam((1.2, 1.5, -2.6), (1.2, 2.2, -6.4)), hands="none",
       say=[narr("Without a screen, it begins to read. Anything.")],
       stickers=[day(4, "boredom"), badge("US teens: ~9 hours of media a day (not counting school) 📱", at=1.3, title="REAL FACT · COMMON SENSE MEDIA", dur=2.0)])

# 6 — DAY 5, street: you go outside
walkers = people(3, 77, at=(2.6, 0, -7), spread=(1.6, 0, 5), act="walk", ry=0, look="ahead")
s.beat(3.1, "day 5: you went *outside*", Set(street(extra=walkers), sky=SUNNY, sun_dir=(3, 9, 4), light=2.2, ambient=1.3),
       cam((1.6, 1.55, 1.0), (0.6, 2.0, -20), head="walk"), hands="none",
       say=[narr("Day five. It discovers... the outside.")],
       stickers=[day(5, "the sun is HD"), floaty("+100 TOUCHED GRASS", 1.5, color="#69db7c", y=0.42, size=70)], fx=["zoomin"])

# 7 — DAY 6, living room: board game night, Dad is undefeated
fam = [dad((-0.6, 0, -3.7), act="sit_talk", expr="grin", talk=[(0.3, 1.9)]),
       mom((0.35, 0, -3.75), act="sit", expr="laugh"),
       person((1.0, 0, -2.6), top="#ffd43b", outfit="hoodie", skin="deep", hair="pigtails", hair_color="black", age="kid", feminine=True,
              act="sit", expr="happy", ry=-50, seed=44)]
s.beat(3.4, "day 6: *board game* night", Set(apartment(wall="#e9dfd0", sofa="#3d5a80", extra=fam + board_game((0, 0.41, -2.3))), **LIVING),
       cam((0.05, 1.5, -0.6), (0, 0.7, -2.9)), hands="none",
       say=[say("That's MY street. Pay up, kid!", DAD, 0.3, who=(-0.6, 1.5, -3.7), name="DAD")],
       stickers=[day(6, "Dad never loses"), floaty("-$400", 1.7, color="#ff6b6b", x=0.7, y=0.45, size=80)], sfx=[{"type": "boing", "at": 1.7}])

# 8 — DAY 7, bedroom morning: the phone comes back
BACK = screen_ui(app="📱 WELCOME BACK", big="2,847", sub="new notifications", bg="#15121a", fg="#f1f3f5", accent=ACC, big_color=ACC)
s.beat(3.2, "day 7: *2,847* notifications", Set(bedroom(wall="#dfe7ee", blanket="#f59f00"), sky=DAWN, sun_dir=(-3, 6, 5), light=1.4, ambient=1.5),
       cam((0.2, 1.3, -0.9), (0, 1.0, -3.4)), hands="phone", screen=BACK,
       say=[narr("Day seven. The phone returns.")],
       sfx=[{"type": "notify", "at": 0.3}, {"type": "notify", "at": 0.6}, {"type": "notify", "at": 0.9}], stickers=[floaty("🔔🔔🔔", 1.0, color="#ffffff", y=0.36, size=90)], fx=["shake"])

# 9 — CALLBACK twist: you'd rather play — and Mom jails DAD's phone with the same line
d9 = dad((0.85, 0, -2.4), act="panic", expr="shock", ry=-20)
m9 = mom((-0.1, 0, -2.6), act="talk", expr="smirk", hold="phone", talk=[(0.3, 1.9)])
s.beat(3.6, "plot twist: *Dad's* turn", Set(kitchen_home(extra=[m9, d9] + phone_jail((-0.3, 0.9, -1.75), phones=2)), **KITCHEN),
       cam((-0.1, 1.5, 0.5), (0.3, 1.25, -2.3)), hands="thumbsup",
       say=[say("Seven days, honey. Starting... NOW.", MOM, 0.3, who=(-0.1, 2.0, -2.6), name="MOM")],
       stickers=[stamp("DAD'S TURN 😈", 1.9, color=ACC, y=0.56, size=130), label("part 2: Dad's week? 👀", at=2.5, x=0.06, y=0.62, dur=1.1)],
       sfx=[{"type": "boing", "at": 1.9}], fx=["punch"])

s.save(tags=["what if your parents took your phone", "phone taken away", "what if", "pov", "funny", "alternative world", "dink dunk",
             "animation", "no phone for a week", "parents"],
       description="Mom locked your phone in PHONE JAIL for 7 days. 📱🔒\n"
                   "A landline, a board game war with Dad, 2,847 notifications... and then the twist.\n\n"
                   "Could YOU last 7 days without your phone? 👇\n\n#phone #whatif #funny",
       pinned="Could YOU last 7 days without your phone? 👇 (part 2: Dad's week in phone jail...)")
