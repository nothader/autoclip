"""What if you swapped lives with your parents for a week? ~5 min long-form, 16:9 (film look: real people, real places).
Structure: COLD OPEN + FLASHBACK DIARY. Opens on the most absurd moment (you, in Dad's tie, at a parent-teacher meeting about
YOUR DAD, who sulks in a hoodie), freeze-frame "how did we get here?", then "6 days earlier" and one chapter per day:
  Sunday   — the deal at the dinner table (rules on the fridge)
  Monday   — the bills (Wi-Fi, phones, rent... and what a kid costs)
  Tuesday  — Dad's job (elevator small talk, office code words, the meeting) -> MID TWIST: you get PROMOTED,
             and Dad becomes the coolest kid at school (dad jokes in the lunchroom, "dad-core" trend)
  Wed/Thu  — groceries and dinner (snack-only cart, smoke alarm, broccoli, homework meltdown)
  Friday   — back to the cold open: the parent-teacher meeting, then Dad's essay (warm turn)
  Saturday — the swap back
Running gag: the "BECOMING MY PARENTS" meter. On Sunday you swear you will NEVER say "because I said so"; every parent phrase
you catch yourself saying pushes it up ("have a good day, sweetie", "money doesn't grow on trees", "eat your vegetables",
"no phones at the table", "ask your mother", "I'm very disappointed")... payoff: on Saturday Dad begs for one more week and you say
"BECAUSE I SAID SO." -> 100%, FULL PARENT MODE. Mini-gag: "how hard can it be?" -> "it was hard."
Ending: soft twist + cliffhanger — Monday, back in class, a pop quiz feels like a vacation... then Dad's boss calls YOU.
Real facts:
 1. USDA (2017 report): a middle-income family spends about $233,610 to raise a child born in 2015 up to age 17.
    https://www.fns.usda.gov/research/cnpp/expenditures-children-families
 2. USDA Thrifty Food Plan, June 2026: about $1,023 a month for a family of four (reference family).
    https://fns-prod.azureedge.us/sites/default/files/resource-files/cnpp-costfood-june2026.pdf
 3. Pew Research Center (2019): U.S. teens spend about an hour a day on homework, up from 44 minutes a decade earlier.
    https://www.pewresearch.org/short-reads/2019/02/20/the-way-u-s-teens-spend-their-time-is-changing-but-differences-between-boys-and-girls-persist/
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "dink"))
from kit import Story, Set, cam, say, badge, stamp, floaty, label, emoji, meter, INDOOR, DAY, SUNNY, NIGHT, DAWN  # noqa: E402
from assets import (O, SKIN, person, people, screen_ui, screen_panel, text, lamp, room, kitchen_home, apartment, bedroom, street,  # noqa: E402
                    school_hall, classroom_real, office, meeting_room, elevator, grocery, table, chair, laptop, oven, smoke_cloud,
                    school_bus, shopping_cart, alarm_clock, window, plant, desk, office_chair, wall_clock,
                    bill_stack, chore_chart, lunchroom)

ACC = "#74c0fc"
s = Story("swapped_lives", "What if you swapped lives with your parents for a week?", accent=ACC, look="film", landscape=True, render_scale=0.75,
          hook=["WHAT IF YOU", "SWAPPED LIVES", "WITH YOUR PARENTS?"], hook_accent=1, hook_dur=2.8,
          skin=SKIN["fair"], sleeve="#364fc7", mood="sneaky", grade={"tint": [1.0, 1.0, 1.03], "sat": 1.14, "contrast": 1.12})
YOU, MOM, DAD, TEACH, BOSS, KEV, JAY, ZOE, CASH = "am_puck", "af_bella", "am_eric", "af_nicole", "bm_george", "am_michael", "am_adam", "af_sky", "af_heart"

MOM_KW = dict(top="#1098ad", bottom="#343a40", outfit="blazer", skin="light", hair="bob", hair_color="brown", feminine=True, earrings=True, seed=31)
DAD_KW = dict(top="#e9ecef", bottom="#3b4a5a", outfit="shirt", tie="#c92a2a", skin="fair", hair="short", hair_color="brown", beard="stubble",
              glasses=True, belly=True, seed=32)
DAD_KID = dict(DAD_KW, top="#2f9e44", outfit="hoodie", tie=None)          # Dad dressed as you (your green hoodie)
MOM_KID = dict(MOM_KW, top="#f783ac", outfit="hoodie", hair="ponytail")   # Mom as a student


def mom(at, kid=False, **kw):
    d = dict(MOM_KID if kid else MOM_KW); d.update(kw); return person(at, **d)


def dad(at, kid=False, **kw):
    d = dict(DAD_KID if kid else DAD_KW); d.update(kw); return person(at, **d)


def teacher(at, **kw):
    d = dict(top="#ae3ec9", bottom="#343a40", outfit="sweater", skin="tan", hair="bun", hair_color="black", feminine=True,
             glasses=True, seed=41)
    d.update(kw); return person(at, **d)


def boss(at, **kw):
    d = dict(top="#212529", bottom="#212529", outfit="suit", tie="#1c7ed6", skin="deep", hair="bald", beard="full", hair_color="grey", age="elder", seed=42)
    d.update(kw); return person(at, **d)


def parent_meter(frm, to, at=0.3):
    return meter("BECOMING MY PARENTS", frm, to, at=at, color=ACC, y=0.1)


def chapter(day, name, at=0.2):
    return badge(name, at=at, title=day, dur=2.2)


IN = dict(sky=INDOOR, sun_dir=(1, 8, 7), light=1.35, ambient=1.2)
HOME = dict(sky=DAY, sun_dir=(2, 8, 6), light=1.5, ambient=1.2)


# ── sets ──
def dinner_set(extra=(), night=False, chart=True, food=True):
    k = kitchen_home(wall="#dcc9ad", cabinets="#3d5a6c", extra=())[:-5]   # drop the island; a real dinner table instead
    o = k + table((0, 0, -2.55), 1.5, 0.9, 0.75, "#8b6a4a")
    if food:
        o += [O("cylinder", (x, 0.765, -2.75), [0.26, 0.015, 0.26], "#ffffff", material="ceramic") for x in (-0.42, 0.42)]
        o += [O("cylinder", (0, 0.8, -2.55), [0.24, 0.08, 0.24], "#2f9e44", material="ceramic")]
    o += chair((-0.42, 0, -3.25), "#5c4033") + chair((0.42, 0, -3.25), "#5c4033")
    if chart:
        o += chore_chart((2.4, 1.35, -3.56), "THE SWAP", ["ME: bills, food,", "Dad's job", "", "THEM: school,", "homework"], 0.74, 0.9)
    if night:
        o.append(lamp((0, 2.2, -2.5), "#ffd8a8", 5, 6, hidden=True))
    return o + list(extra)


DIN_CAM = cam((0, 1.25, -0.75), (0, 1.0, -3.2))


def conference(extra=()):
    o = room(9, 10, 3.0, -6, "#c9b99c", "#a0794f", "tiles", "paint", panels=2)
    o += [O("box", (0, 1.6, -5.92), [3.6, 1.2, 0.04], "#2f4f3a", material="paint"),
          text((0, 1.65, -5.88), "PARENT-TEACHER\nNIGHT", 2.6, 0.75, bg="#2f4f3a", fg="#f8f9fa", font='"Comic Sans MS", cursive', weight=700)]
    o += table((0, 0, -2.5), 1.4, 0.75, 0.75, "#8b6a4a") + chair((0.25, 0, -3.15), "#343a40")
    o += [O("box", (-0.35, 0.78, -2.45), [0.3, 0.01, 0.22], "#ffffff", rotate=[0, 10, 0]), O("cylinder", (0.45, 0.82, -2.4), [0.05, 0.12, 0.05], "#f03e3e")]
    o += chair((-1.05, 0, -2.0), "#e8590c", ry=55, seat=0.36)   # tiny student chair for Dad
    o += plant((3.6, 0, -5.2), 1.2)
    return o + list(extra)


CONF_CAM = cam((0.35, 1.25, -0.6), (-0.25, 1.0, -2.6))


def conf_people(teacher_talk=(), dad_talk=(), dad_act="sit_sad", dad_expr="bored", t_act="sit_talk", t_expr="neutral"):
    return [teacher((0.25, 0, -3.15), act=t_act, expr=t_expr, talk=teacher_talk),
            dad((-1.05, 0, -2.0), kid=True, act=dad_act, expr=dad_expr, ry=55, talk=dad_talk, hold="bag" if dad_act == "sit_sad" else None)]


def bills_table(screen, extra=()):
    return (dinner_set(chart=False, food=False) + laptop((0, 0.75, -2.4), screen=screen) + bill_stack((-0.5, 0.75, -2.25)) + list(extra))


LAP_CAM = cam((0, 1.02, -1.98), (0, 0.88, -2.53))


def money_screen(app, big, sub=None, lines=(), color="#e03131"):
    return screen_ui(app=app, big=big, sub=sub, lines=lines, bg="#101828", fg="#f1f3f5", accent=ACC, big_color=color)


def office_desk(screen, extra=()):
    o = room(12, 14, 3.0, -10, "#9fb0bf", "#55606e", "carpet", "paint", panels=3)
    o += desk((0, 0, -1.3), 1.5, 0.75, screen=screen) + plant((-1.4, 0, -2.0), 1.0)
    o += desk((-2.2, 0, -4.2), 1.5, 0.75, clutter=False) + desk((2.2, 0, -4.2), 1.5, 0.75, clutter=False)
    o += [O("box", (3.5, 1.4, -8.5), [4.5, 2.8, 0.05], "#a5d8ff", material="glass")]
    return o + list(extra)


DESK_CAM = cam((0, 1.3, -0.25), (0, 1.1, -1.45))


# ═════════════════════════ COLD OPEN ═════════════════════════
s.beat(4.4, "a *parent-teacher* meeting", Set(conference(conf_people(teacher_talk=[(2.9, 1.4)])), **IN), CONF_CAM, hands="none",
       say=[say("Thanks for coming in.", TEACH, 2.9, who=(0.25, 1.75, -3.15), name="MS. PARK")], sfx=[{"type": "riser", "at": 0.1}])
s.beat(3.2, "except the student is... *my dad*", Set(conference(conf_people(dad_talk=[(1.2, 1.2)])), **IN),
       cam((0.1, 1.2, -0.7), (-1.05, 0.95, -2.0), dof=True), hands="none",
       say=[say("This is so unfair.", DAD, 1.2, who=(-1.05, 1.6, -2.0), name="DAD (44)")],
       stickers=[label("my dad. age 44.", who=(-1.0, 1.4, -2.0), at=0.4, side="right", dur=2.6)], fx=["punch"])
s.beat(3.8, "he got *detention*", Set(conference(conf_people(teacher_talk=[(0.2, 2.6)], t_act="sit_talk", t_expr="angry")), **IN), CONF_CAM, hands="none",
       say=[say("He was texting in class. And he called me 'bro'.", TEACH, 0.2, who=(0.25, 1.75, -3.15), name="MS. PARK")],
       stickers=[stamp("DETENTION", 2.6, color="#e03131", x=0.32, y=0.4, size=120)], sfx=[{"type": "slam", "at": 2.6}])
s.beat(3.4, "and I'm wearing *his tie*", Set(conference(conf_people(dad_act="sit_sad", dad_expr="cringe")), **IN), CONF_CAM, hands="point",
       say=[say("I'm very disappointed in you, young man.", YOU, 0.3, name="ME", speed=1.05)])
s.beat(3.0, "how did we get here?", Set(conference(conf_people(dad_act="sit_sad", dad_expr="sad")), **IN), CONF_CAM, hands="facepalm",
       freeze={"at": 0.6, "label": "yep. that's you. in Dad's tie."}, sfx=[{"type": "scratch", "at": 0.55}])
s.beat(2.4, "let's go *back*", Set(dinner_set(night=True), sky=NIGHT, sun_dir=(1, 8, 6), light=1.2, ambient=1.25), cam((0, 1.4, 0.4), (0, 1.1, -3.2)),
       hands="none", stickers=[label("⏪ 6 DAYS EARLIER", at=0.1, x=0.5, y=0.3, dur=2.2)], sfx=[{"type": "whoosh", "at": 0.05}], fx=["whip", "flash"])

# ═════════════════════════ SUNDAY — THE DEAL ═════════════════════════
NI = dict(sky=NIGHT, sun_dir=(1, 8, 6), light=1.3, ambient=1.25)
fam = lambda mt=(), dt=(), me="smirk", de="smile", ma="sit_talk", da="sit_eat": [mom((-0.42, 0, -3.25), act=ma, expr=me, talk=mt), dad((0.42, 0, -3.25), act=da, expr=de, talk=dt)]
s.beat(3.4, "Sunday. dinner.", Set(dinner_set(fam(), night=True), **NI), DIN_CAM, hands="shrug",
       say=[say("You guys have it SO easy.", YOU, 0.4, name="ME")], stickers=[chapter("CHAPTER 1 · SUNDAY", "The Deal")])
s.beat(3.4, "no homework. no *tests*.", Set(dinner_set(fam(de="surprised"), night=True), **NI), DIN_CAM, hands="shrug",
       say=[say("No homework, no tests, no bedtime!", YOU, 0.3, name="ME", speed=1.1)])
s.beat(3.6, "Mom had an *idea*", Set(dinner_set(fam(mt=[(0.3, 2.3)], me="smirk"), night=True), **NI), cam((-0.1, 1.2, -1.2), (-0.42, 1.05, -3.2), dof=True),
       hands="none", say=[say("Oh really? Then let's SWAP. One week.", MOM, 0.3, who=(-0.42, 1.55, -3.25), name="MOM")], fx=["zoomin"])
s.beat(3.2, "Dad was *way* too excited", Set(dinner_set([mom((-0.42, 0, -3.25), act="sit", expr="smirk"), dad((0.42, 0, -3.25), act="cheer", expr="excited", talk=[(0.2, 1.8)])], night=True), **NI),
       cam((0.1, 1.25, -1.0), (0.42, 1.2, -3.2)), hands="none",
       say=[say("I CALL SCHOOL! Lunch at 10:45!", DAD, 0.2, who=(0.42, 1.95, -3.25), name="DAD", speed=1.1)], sfx=[{"type": "boing", "at": 0.3}])
s.beat(3.8, "the rules went on *the fridge*", Set(dinner_set(night=True), **NI), cam((2.0, 1.45, -2.25), (2.4, 1.35, -3.56)), hands="point",
       stickers=[label("Mom made a chart. Of course.", at=1.8, x=0.25, y=0.25, dur=1.9)], sfx=[{"type": "pop", "at": 0.3}])
s.beat(3.4, "I get bills, food, dinner... and *Dad's job*", Set(dinner_set(fam(), night=True), **NI), DIN_CAM, hands="thumbsup",
       say=[say("Easy. How hard can it be?", YOU, 0.3, name="ME")],
       stickers=[stamp("FAMOUS LAST WORDS", 2.0, color="#ffd43b", x=0.3, y=0.55, rot=-6, size=80)], sfx=[{"type": "ding", "at": 2.0}])
s.beat(3.8, "and I made a *promise*", Set(dinner_set(fam(), night=True), **NI), DIN_CAM, hands="fist",
       say=[say("And I will NEVER say 'because I said so.'", YOU, 0.3, name="ME")], stickers=[parent_meter(0.0, 0.0, 1.6)])
s.beat(2.8, "Mom just *smiled*", Set(dinner_set(fam(mt=[(0.3, 1.0)], me="smirk"), night=True), **NI), cam((-0.1, 1.2, -1.4), (-0.42, 1.05, -3.2), dof=True),
       hands="none", say=[say("We'll see.", MOM, 0.3, who=(-0.42, 1.55, -3.25), name="MOM")], sfx=[{"type": "tick", "at": 1.6}])
# Dad dressed as you
s.beat(3.4, "Dad tried on my *hoodie*", Set(apartment(extra=[dad((0, 0, -2.6), kid=True, act="hips", expr="proud", talk=[(0.3, 1.2)], hold="bag")]), sky=NIGHT, sun_dir=(1, 8, 6), light=1.2, ambient=1.25),
       cam((0, 1.55, 0.6), (0, 1.2, -2.6)), hands="none",
       say=[say("How do I look? Cool?", DAD, 0.3, who=(0, 2.05, -2.6), name="DAD")])
s.beat(3.0, "like a *substitute teacher*", Set(apartment(extra=[dad((0, 0, -2.6), kid=True, act="shrug", expr="sad", hold="bag")]), sky=NIGHT, sun_dir=(1, 8, 6), light=1.2, ambient=1.25),
       cam((0, 1.55, 0.6), (0, 1.2, -2.6)), hands="shrug", say=[say("You look like a substitute teacher.", YOU, 0.2, name="ME")],
       stickers=[floaty("-50 COOL", 1.6, color="#ff6b6b", x=0.62, y=0.33)])
s.beat(3.2, "9:30 PM. *bedtime*. for Dad.", Set(apartment(extra=[mom((-0.6, 0, -2.4), act="point_side", expr="angry", talk=[(0.2, 1.4)]), dad((0.7, 0, -2.6), kid=True, act="beg", expr="sad", talk=[(1.8, 0.8)])]),
                                          sky=NIGHT, sun_dir=(1, 8, 6), light=1.2, ambient=1.25),
       cam((0, 1.55, 0.6), (0.05, 1.2, -2.5)), hands="none",
       say=[say("Bed. Now. School night.", MOM, 0.2, who=(-0.6, 1.95, -2.4), name="MOM"), say("Awww!", DAD, 1.8, who=(0.7, 1.95, -2.6), name="DAD")])
TV = screen_ui(app="▶ EPISODE 14 of 14", big="🎮", sub="auto-playing next...", bg="#111827", fg="#ffffff", accent=ACC)
s.beat(3.4, "and me? *no bedtime*", Set(apartment(extra=[screen_panel((-3.85, 1.35, -2.0), 1.4, 0.78, TV, rot=(0, 90, 0)), alarm_clock((-0.25, 0.41, -2.3), "2:14 AM")]),
                                  sky=NIGHT, sun_dir=(1, 8, 6), light=0.8, ambient=1.2),
       cam((-1.6, 1.05, -3.2), (-3.8, 1.3, -2.0)), hands="none", stickers=[label("2:14 AM", who=(-0.25, 0.55, -2.3), at=1.4, side="right", dur=1.8)])

# ═════════════════════════ MONDAY — THE BILLS ═════════════════════════
BR = bedroom(wall="#dfe7ee", extra=[alarm_clock((1.3, 0.56, -4.0), "6:00")])
s.beat(3.4, "Monday. *6:00 AM*.", Set(bedroom(extra=[mom((1.3, 0, -2.9), act="hips", expr="smirk", ry=-90, talk=[(0.5, 1.8)])]), sky=DAWN, sun_dir=(-3, 6, 4), light=1.4, ambient=1.2),
       cam((-0.3, 0.95, -3.0), (1.3, 1.45, -2.9)), hands="none",
       say=[say("Up! Adults get up at six!", MOM, 0.5, who=(1.3, 2.05, -2.9), name="MOM")],
       stickers=[chapter("CHAPTER 2 · MONDAY", "The Bills")], sfx=[{"type": "alarm", "at": 0.0}])
s.beat(3.4, "making Dad's *lunch*", Set(kitchen_home(extra=[dad((0.6, 0, -2.6), kid=True, act="talk", expr="happy", talk=[(0.3, 2.3)], hold="bag")]), **HOME),
       cam((-0.3, 1.55, -0.2), (0.5, 1.3, -2.6)), hands="none",
       say=[say("Can you cut the crusts off? And a juice box?", DAD, 0.3, who=(0.6, 2.05, -2.6), name="DAD")])
bus_dad = dad((0.6, 0, -3.0), kid=True, act="run", expr="panic", ry=180, look="ahead", hold="bag", anim=[{"type": "move", "to": [-1.2, 0, -3.5], "rel": True}])
s.beat(3.6, "Dad *missed the bus*", Set(street(extra=school_bus((-0.4, 0, -7.5), moving=[0, 0, -14]) + [bus_dad]), sky=SUNNY, sun_dir=(3, 8, 5), light=1.9),
       cam((1.6, 1.6, 0.8), (1.6, 1.3, -6.0)), hands="wave",
       say=[say("Bye sweetie! Have a good day!", YOU, 0.4, name="ME")], stickers=[parent_meter(0.0, 0.12, 1.8)], sfx=[{"type": "whoosh", "at": 0.3}])
s.beat(2.6, "wait. did I just say *sweetie*?", Set(street(extra=[bus_dad]), sky=SUNNY, sun_dir=(3, 8, 5), light=1.9), cam((1.6, 1.6, 0.8), (0, 1.3, -6.0)),
       hands="facepalm", stickers=[emoji("😳", 0.4, x=0.75, y=0.3, size=180)])
BILLS = money_screen("📬 BILLS DUE", "4 bills", lines=["⚡ Electric   $142", "📶 Wi-Fi      $79", "📱 Phones    $160", "🏠 Rent    $2,100"], color="#212529")
s.beat(3.6, "Monday's job: *the bills*", Set(bills_table(BILLS), **HOME), cam((0, 1.3, -1.25), (0, 0.9, -2.45)), hands="none",
       stickers=[label("PAST DUE 😬", who=(-0.5, 0.85, -2.25), at=1.6, side="left", dur=1.8)], sfx=[{"type": "notify", "at": 0.3}])
s.beat(3.2, "wait... Wi-Fi *costs money*?", Set(bills_table(money_screen("📶 WI-FI", "$79", "every. single. month.")), **HOME), LAP_CAM, hands="none",
       say=[dict(say("WHO pays for the Wi-Fi?!", YOU, 0.3, name="ME"), x=0.5, y=0.22)], stickers=[floaty("-$79", 1.8, color="#ff6b6b", x=0.75, y=0.4)], fx=["punch"])
s.beat(3.2, "my phone costs *how much*?", Set(bills_table(money_screen("📱 FAMILY PLAN", "$160", "4 phones · yours has 3 cracks")), **HOME), LAP_CAM, hands="none",
       say=[dict(say("My phone costs HOW much?", YOU, 0.3, name="ME"), x=0.5, y=0.22)], stickers=[floaty("-$160", 1.8, color="#ff6b6b", x=0.75, y=0.4)])
s.beat(3.0, "and *rent*...", Set(bills_table(money_screen("🏠 RENT", "$2,100", "due Friday")), **HOME), LAP_CAM, hands="none",
       stickers=[emoji("😱", 0.6, x=0.8, y=0.32, size=200)], sfx=[{"type": "slam", "at": 0.5}], fx=["shake"])
KID = money_screen("🧒 COST OF 1 KID", "$233,610", "birth → age 17 · USDA", color="#1c7ed6")
s.beat(4.2, "then I googled what *I* cost", Set(bills_table(KID), **HOME), LAP_CAM, hands="none",
       stickers=[badge("Raising one kid to 17 costs about $233,610", at=1.0, title="REAL FACT · USDA", dur=2.8)], sfx=[{"type": "achievement", "at": 1.0}], fx=["zoomin"])
s.beat(3.0, "I owe them a *quarter million*", Set(bills_table(KID), **HOME), cam((0, 1.3, -1.25), (0, 0.9, -2.45)), hands="shrug",
       say=[say("I'm gonna need a payment plan.", YOU, 0.3, name="ME")], stickers=[stamp("IN DEBT", 1.6, color="#e03131", y=0.35, size=130)])
s.beat(3.2, "I turned off *every light*", Set(apartment(), sky=DAY, sun_dir=(2, 8, 6), light=1.4, ambient=1.3), cam((0, 1.6, 0.6), (-2.4, 1.4, -4.0)), hands="point",
       say=[say("Money doesn't grow on trees!", YOU, 0.3, name="ME (to nobody)")], stickers=[parent_meter(0.12, 0.22, 1.6)], sfx=[{"type": "tick", "at": 0.25}])

# meanwhile at school
teens = lambda n, seed, at, acts, exprs: [dict(p, act=a, expr=e) for p, a, e in zip(people(n, seed, at=at, spread=(2.4, 0, 1.5), look="you", age="teen"), acts, exprs)]
s.beat(3.4, "meanwhile... Dad at *school*", Set(school_hall(extra=[dad((0.2, 0, -3.6), kid=True, act="think", expr="confused", look="ahead")]
                                                          + teens(3, 71, (0, 0, -6.5), ["point", "laugh", "phone"], ["shock", "laugh", "grin"])), sky=INDOOR, sun_dir=(1, 8, 6), light=1.45, ambient=1.2),
       cam((0.3, 1.6, -0.6), (0.1, 1.4, -4.5)), hands="none", stickers=[label("MEANWHILE", at=0.1, x=0.12, y=0.12, dur=2.0)])
s.beat(3.6, "he was *very* lost", Set(school_hall(extra=[dad((0.2, 0, -3.0), kid=True, act="talk", expr="worried", hold="bag", talk=[(0.2, 1.7)]),
                                                     person((0.9, 0, -3.6), top="#f08c00", outfit="hoodie", age="teen", skin="deep", hair="afro", hair_color="black", act="cross", expr="confused", talk=[(2.1, 1.2)], seed=72)]),
                                     sky=INDOOR, sun_dir=(1, 8, 6), light=1.45, ambient=1.2),
       cam((0.4, 1.55, -0.6), (0.5, 1.4, -3.2)), hands="none",
       say=[say("Excuse me, where's room 204?", DAD, 0.2, who=(0.2, 2.05, -3.0), name="DAD"), say("Sir... are you lost?", JAY, 2.1, who=(0.95, 1.95, -3.6), name="JAYDEN")])
CLASS = dict(sky=INDOOR, sun_dir=(1, 8, 6), light=1.4, ambient=1.2)
s.beat(3.4, "first question of the day", Set(classroom_real(wall="#c9b99c", extra=[dad((0, 0, -1.65), kid=True, act="point", expr="excited", ry=180, look="ahead"),
                                                                  teacher((0.6, 0, -5.4), act="talk", expr="tired", talk=[(1.5, 1.5)])]), **CLASS),
       cam((0.5, 1.4, 0.3), (0.3, 1.4, -4.5)), hands="none",
       say=[say("Is this gonna be on the test?", DAD, 0.2, who=(0, 2.1, -1.65), name="DAD"), say("...It's 8 AM.", TEACH, 1.8, who=(0.6, 2.0, -5.4), name="MS. PARK")])
s.beat(3.4, "Mom was the *teacher's pet*", Set(classroom_real(wall="#c9b99c", extra=[mom((-1.5, 0, -1.65), kid=True, act="cheer", expr="excited", ry=150, look="ahead", talk=[(0.3, 1.4)]),
                                                                  dad((0, 0, -1.65), kid=True, act="sit_sad", expr="bored", ry=180, look="ahead")]), **CLASS),
       cam((0.4, 1.4, 0.4), (-0.6, 1.3, -3.0)), hands="none",
       say=[say("Ooh! Me! Pick me!", MOM, 0.3, who=(-1.5, 2.05, -1.65), name="MOM")], stickers=[label("Mom, 42", who=(-1.5, 1.6, -1.65), at=1.4, side="left", dur=1.8)])

# ═════════════════════════ TUESDAY — DAD'S JOB ═════════════════════════
s.beat(3.4, "Tuesday: Dad's *job*", Set(street(extra=people(4, 81, at=(1.0, 0, -6), spread=(3, 0, 5), act="walk", outfits=["suit", "blazer", "shirt"], ry=0)), sky=SUNNY, sun_dir=(3, 8, 5), light=1.9),
       cam((1.5, 1.6, 0.5), (1.3, 1.4, -6), to=(1.5, 1.6, -1.2), head="walk"), hands="none",
       stickers=[chapter("CHAPTER 3 · TUESDAY", "Dad's Job")])
s.beat(3.6, "the boss got in the *elevator*", Set(elevator(extra=[boss((0.55, 0, -1.2), act="idle", expr="neutral", ry=-20, talk=[(0.3, 2.0)])]), sky=INDOOR, light=1.4, ambient=1.6),
       cam((-0.35, 1.5, 0.3), (0.45, 1.6, -1.2)), hands="idle",
       say=[say("You're... shorter than usual, Dave.", BOSS, 0.3, who=(0.55, 2.15, -1.2), name="MR. GRANT (Dad's boss)")])
s.beat(3.2, "I panicked", Set(elevator(extra=[boss((0.55, 0, -1.2), act="cross", expr="confused", ry=-20)]), sky=INDOOR, light=1.4, ambient=1.6),
       cam((-0.35, 1.5, 0.3), (0.45, 1.6, -1.2)), hands="shrug", say=[say("I... got a haircut.", YOU, 0.3, name="ME")],
       stickers=[label("awkward silence: 40 floors", at=1.6, x=0.5, y=0.2, dur=1.5)], sfx=[{"type": "tick", "at": 1.8}, {"type": "tick", "at": 2.4}])
SLACK = screen_ui(app="💬 Team chat", messages=[("them", "quick sync?"), ("them", "per my last email..."), ("them", "let's circle back 🔁")], bg="#101828", fg="#f1f3f5", accent=ACC)
s.beat(3.6, "adults talk in *code*", Set(office_desk(SLACK), **IN), DESK_CAM, hands="type", sfx=[{"type": "notify", "at": 0.3}, {"type": "notify", "at": 1.0}, {"type": "notify", "at": 1.7}],
       stickers=[label("what does ANY of this mean", at=1.8, x=0.5, y=0.2, dur=1.7)])
kev = lambda **kw: person((0.95, 0, -1.9), top="#5c940d", outfit="shirt", skin="olive", hair="side", hair_color="black", lanyard=True, ry=-40, seed=43, **kw)
s.beat(3.6, "this is Kevin", Set(office_desk(SLACK, [kev(act="talk", expr="smile", talk=[(0.3, 2.4)], hold="coffee")]), **IN),
       cam((-0.2, 1.4, -0.2), (0.85, 1.5, -1.9)), hands="none",
       say=[say("Let's take this offline and touch base tomorrow.", KEV, 0.3, who=(0.95, 2.1, -1.9), name="KEVIN")])
s.beat(2.8, "I said the only thing I could", Set(office_desk(SLACK, [kev(act="idle", expr="confused", hold="coffee")]), **IN),
       cam((-0.2, 1.4, -0.2), (0.85, 1.5, -1.9)), hands="thumbsup", say=[say("Bet.", YOU, 0.3, name="ME")],
       stickers=[floaty("+10 AURA", 1.2, color="#69db7c", x=0.35, y=0.4)])
REPLY = screen_ui(app="📧 To: ALL STAFF", messages=[("them", "Can you send the Q4 numbers?"), ("me", "k")], bg="#101828", fg="#f1f3f5", accent=ACC)
s.beat(3.2, "my first *work email*", Set(office_desk(REPLY), **IN), cam((0, 1.22, -0.65), (0, 1.11, -1.45)), hands="type",
       stickers=[stamp("UNPROFESSIONAL", 1.6, color="#e03131", y=0.33, size=100)], sfx=[{"type": "notify", "at": 0.6}, {"type": "slam", "at": 1.6}])
SALES = screen_ui(app="Q4 SALES", big="📉", sub="down 40%", bg="#101828", fg="#f1f3f5", accent=ACC)
mtg = lambda acts=("sit", "sit", "sit"), exprs=("bored", "bored", "tired"), talk=(), bexpr="worried", bact="talk": (
    [boss((0, 0, -4.55), act=bact, expr=bexpr, talk=talk)]
    + [person((x, 0, z), top=c, outfit=o, skin=sk, hair=h, act=a, expr=e, ry=90 if x < 0 else -90, look="you", seed=60 + i)
       for i, (x, z, c, o, sk, h, a, e) in enumerate(zip((-0.95, 0.95, -0.95), (-1.6, -2.6, -3.6), ("#4c6ef5", "#e8590c", "#2b8a3e"), ("blazer", "shirt", "sweater"),
                                                         ("brown", "light", "olive"), ("bob", "short", "bald"), acts, exprs))])
s.beat(3.6, "then: *the meeting*", Set(meeting_room(wall="#aab6c2", screen=SALES, extra=mtg(talk=[(0.3, 2.4)])), **IN), cam((0, 1.35, 0.2), (0, 1.3, -4.5)), hands="none",
       say=[say("Sales are down. Ideas, anyone?", BOSS, 0.3, who=(0, 2.15, -4.55), name="MR. GRANT")])
s.beat(3.0, "nobody had *ideas*", Set(meeting_room(wall="#aab6c2", screen=SALES, extra=mtg(acts=("sit", "sit_phone", "sit"), exprs=("bored", "tired", "sleep"), bact="cross")), **IN),
       cam((0, 1.35, 0.2), (0, 1.3, -4.5), to=(0.1, 1.35, -0.3)), hands="none", sfx=[{"type": "tick", "at": 0.6}, {"type": "tick", "at": 1.4}, {"type": "tick", "at": 2.2}],
       stickers=[label("crickets 🦗", at=0.8, x=0.5, y=0.22, dur=1.8)])
s.beat(3.4, "so I raised my hand", Set(meeting_room(wall="#aab6c2", screen=SALES, extra=mtg(exprs=("confused", "confused", "confused"), bexpr="confused")), **IN), cam((0, 1.35, 0.2), (0, 1.3, -4.5)),
       hands="point", say=[say("What if we... made it a dance challenge?", YOU, 0.3, name="ME")])
s.beat(2.6, "*silence*", Set(meeting_room(wall="#aab6c2", screen=SALES, extra=mtg(exprs=("shock", "shock", "shock"), bexpr="shock")), **IN), cam((0, 1.35, 0.2), (0, 1.5, -4.55)),
       hands="none", fx=["zoomin"], sfx=[{"type": "gasp", "at": 0.4}])
UP = screen_ui(app="Q4 SALES", big="📈", sub="UP 400%", bg="#101828", fg="#69db7c", accent=ACC)
s.beat(3.6, "plot twist: it *worked*", Set(meeting_room(wall="#aab6c2", screen=UP, extra=mtg(acts=("clap", "cheer", "clap"), exprs=("happy", "excited", "happy"), bexpr="excited", bact="cheer", talk=[(0.4, 1.6)])), **IN),
       cam((0, 1.35, 0.2), (0, 1.3, -4.5)), hands="none",
       say=[say("That's BRILLIANT! You're promoted!", BOSS, 0.4, who=(0, 2.25, -4.55), name="MR. GRANT")],
       stickers=[stamp("PROMOTED", 1.9, color="#2b8a3e", y=0.33, size=140)], sfx=[{"type": "achievement", "at": 1.9}, {"type": "crowd", "at": 0.6}], fx=["punch"])
s.beat(3.0, "I'm 15. I'm now *Dad's boss*.", Set(office_desk(screen_ui(app="📛 NEW TITLE", big="VP", sub="Vice President of Vibes", bg="#101828", fg="#f1f3f5", big_color=ACC)), **IN),
       cam((0, 1.22, -0.65), (0, 1.11, -1.45)), hands="none", stickers=[floaty("+$$$", 1.2, color="#69db7c", x=0.5, y=0.3)])

# twist part 2: Dad is the coolest kid at school
LUN = dict(sky=INDOOR, sun_dir=(1, 8, 6), light=1.2, ambient=1.1)
lunch_kids = lambda acts, exprs, dt=(), da="sit_talk", de="happy": (
    [dad((0.1, 0, -2.3), kid=True, act=da, expr=de, talk=dt, look="you")]
    + [dict(p, act=a, expr=e) for p, a, e in zip([person((x, 0, z), top=c, outfit="hoodie" if i % 2 else "tshirt", age="teen", skin=sk, hair=h, hair_color=hc, feminine=f, ry=ry, look=[0.1, 1.2, -2.3], seed=90 + i)
                                                  for i, (x, z, c, sk, h, hc, f, ry) in enumerate([(-0.75, -2.3, "#e03131", "deep", "afro", "black", False, 20), (0.95, -2.3, "#fab005", "light", "ponytail", "blonde", True, -20),
                                                                                                    (-1.55, -0.9, "#7048e8", "medium", "curly", "dark", True, 150), (1.65, -0.9, "#1098ad", "tan", "buzz", "black", False, 210)])],
                                                 acts, exprs)])
s.beat(3.6, "meanwhile Dad became... *popular*", Set(lunchroom(extra=lunch_kids(("laugh", "laugh", "sit_eat", "sit_talk"), ("laugh", "laugh", "happy", "grin"))), **LUN),
       cam((0.1, 1.55, 0.6), (0.1, 1.05, -2.2)), hands="none", stickers=[label("MEANWHILE", at=0.1, x=0.12, y=0.12, dur=2.0)], sfx=[{"type": "crowd", "at": 0.4}])
s.beat(3.8, "the *dad jokes* hit different", Set(lunchroom(extra=lunch_kids(("idle", "idle", "sit_eat", "sit_talk"), ("smile", "neutral", "smile", "neutral"), dt=[(0.2, 2.6)], da="sit_talk", de="proud")), **LUN),
       cam((0.1, 1.4, -0.3), (0.1, 1.15, -2.3), dof=True), hands="none",
       say=[say("Why can't a bike stand up? It's TWO tired!", DAD, 0.2, who=(0.1, 1.65, -2.3), name="DAD")])
s.beat(2.8, "the whole table *lost it*", Set(lunchroom(extra=lunch_kids(("laugh", "laugh", "laugh", "clap"), ("laugh", "laugh", "laugh", "laugh"), da="sit", de="proud")), **LUN),
       cam((0.1, 1.55, 0.6), (0.1, 1.05, -2.2)), hands="none", sfx=[{"type": "crowd", "at": 0.2}], fx=["shake"],
       stickers=[emoji("😂", 0.3, x=0.1, y=0.15, size=150), emoji("😂", 0.6, x=0.9, y=0.15, size=140)])
dadcore = [dict(p, glasses=True, belly=False) for p in people(6, 77, at=(0, 0, -4.2), spread=(3.0, 0, 3), look="you", age="teen", acts=["walk", "idle", "phone", "walk"], outfits=["sweater", "shirt"])]
s.beat(3.4, "by Tuesday afternoon: *dad-core*", Set(school_hall(extra=dadcore), sky=INDOOR, sun_dir=(1, 8, 6), light=1.45, ambient=1.2),
       cam((0, 1.6, -0.5), (0, 1.35, -5.5)), hands="none",
       stickers=[label("everyone dressed like my dad", at=0.8, x=0.5, y=0.2, dur=2.3)])
CHAT = screen_ui(app="💬 squad (5)", messages=[("them", "bro your DAD is the GOAT"), ("them", "can he come to my birthday??"), ("them", "he's funnier than you 💀"), ("me", "this is MY life")],
                 bg="#101828", fg="#f1f3f5", accent=ACC, time="3:15")
s.beat(3.8, "my friends picked *him*", Set(office_desk(CHAT), **IN), cam((0, 1.22, -0.65), (0, 1.11, -1.45)), hands="phone", screen=CHAT,
       sfx=[{"type": "notify", "at": 0.3}, {"type": "notify", "at": 1.0}, {"type": "notify", "at": 1.7}], stickers=[emoji("💀", 2.4, x=0.82, y=0.3, size=160)])

# ═════════════════════════ WED/THU — GROCERIES & DINNER ═════════════════════════
GR = dict(sky=INDOOR, sun_dir=(1, 8, 6), light=1.1, ambient=1.0)
snacks = [O("emoji", (0.3 + dx, 1.0 + dy, -1.0 + dz), 0.22, text=e) for (dx, dy, dz), e in zip([(-0.15, 0, 0), (0.1, 0.05, 0.1), (0.0, 0.15, -0.1), (0.2, 0.12, -0.05), (-0.1, 0.25, 0.05)], "🍪🍫🍿🥤🍩")]
s.beat(3.4, "Wednesday: *groceries*", Set(grocery(extra=shopping_cart((0.3, 0, -1.0), full=False) + snacks), **GR), cam((0.3, 1.6, 0.4), (0.3, 0.9, -1.2)), hands="reach",
       stickers=[chapter("CHAPTER 4 · WEDNESDAY", "Food")])
s.beat(3.2, "dinner for four: *nine* bags of chips", Set(grocery(extra=shopping_cart((0.3, 0, -1.0), full=True) + snacks), **GR), cam((0.3, 1.6, 0.4), (0.3, 0.9, -1.2)),
       hands="thumbsup", stickers=[label("balanced diet ✅", at=1.2, x=0.68, y=0.3, dur=1.8)])
cashier = lambda **kw: person((0.95, 0, -2.0), top="#2b8a3e", outfit="apron", apron=True, skin="brown", hair="curly", hair_color="black", feminine=True, ry=-50, seed=55, **kw)
s.beat(3.6, "at the *register*", Set(grocery(extra=[cashier(act="talk", expr="neutral", talk=[(0.3, 1.8)])]), **GR), cam((-0.3, 1.5, 0.1), (0.7, 1.2, -2.0)), hands="none",
       say=[say("That'll be one eighty-seven forty-two.", CASH, 0.3, who=(0.95, 1.95, -2.0), name="CASHIER")])
s.beat(2.8, "for *snacks*?!", Set(grocery(extra=[cashier(act="shrug", expr="bored")]), **GR), cam((0.0, 1.35, -0.6), (0.55, 1.1, -2.0)), hands="shield",
       say=[say("For SNACKS?!", YOU, 0.2, name="ME", speed=1.15)], stickers=[floaty("-$187.42", 1.0, color="#ff6b6b", x=0.4, y=0.33, size=80)], fx=["punch"], sfx=[{"type": "bonk", "at": 1.0}])
FOOD = money_screen("🛒 USDA THRIFTY PLAN", "$1,023", "a month · family of 4", color="#2b8a3e")
s.beat(4.2, "real food for 4 costs about *$1,023 a month*", Set(grocery(extra=[cashier(act="idle", expr="smile")]), **GR), cam((0.2, 1.45, -0.2), (0.4, 1.0, -1.6)), hands="phone", screen=FOOD,
       stickers=[badge("The USDA's cheapest food plan for a family of 4 is about $1,023 a month", at=1.0, title="REAL FACT · USDA 2026", dur=2.9)], sfx=[{"type": "achievement", "at": 1.0}])
KIT = dict(sky=DAY, sun_dir=(2, 8, 6), light=1.4, ambient=1.2)
cook = lambda smoke=False: kitchen_home(wall="#dcc9ad", cabinets="#3d5a6c", extra=oven((-1.8, 0, -3.9), on=True, smoke=smoke))
s.beat(3.4, "Thursday: I *cook dinner*", Set(cook(), **KIT), cam((-1.6, 1.5, -2.0), (-1.8, 0.7, -3.6)), hands="thumbsup",
       stickers=[chapter("CHAPTER 4 · THURSDAY", "Dinner"), label("how hard can it be? 🔥", at=1.9, x=0.68, y=0.3, dur=1.4)])
s.beat(3.0, "it was *hard*", Set(cook(True), **KIT), cam((-1.2, 1.55, -1.2), (-1.8, 1.2, -3.6)), hands="none",
       sfx=[{"type": "alarm", "at": 0.1}], fx=["shake"], stickers=[stamp("IT WAS HARD", 1.0, color="#e03131", y=0.32, size=120)])
s.beat(3.4, "my 'kids' came home from school", Set(dinner_set([mom((-0.3, 0, -2.1), kid=True, act="talk", expr="tired", hold="bag", talk=[(0.3, 1.2)]),
                                                     dad((0.5, 0, -2.2), kid=True, act="idle", expr="sad", hold="bag")]), **HOME),
       cam((0, 1.55, 0.2), (0.1, 1.4, -2.2)), hands="none",
       say=[say("What's for dinner?", MOM, 0.3, who=(-0.3, 1.95, -2.1), name="MOM"), say("Cereal.", YOU, 1.7, name="ME")], sfx=[{"type": "doorbell", "at": 0.0}])
famk = lambda mt=(), dt=(), me="neutral", de="disgust", ma="sit", da="sit": [mom((-0.42, 0, -3.25), kid=True, act=ma, expr=me, talk=mt), dad((0.42, 0, -3.25), kid=True, act=da, expr=de, talk=dt)]
s.beat(3.2, "Dad found *broccoli*", Set(dinner_set(famk(dt=[(0.2, 1.0)]), chart=True), **HOME), DIN_CAM, hands="none",
       say=[say("Ewww! Green stuff!", DAD, 0.2, who=(0.42, 1.55, -3.25), name="DAD")])
s.beat(3.2, "and then it *happened*", Set(dinner_set(famk(de="shock", me="shock")), **HOME), DIN_CAM, hands="point",
       say=[say("Eat your vegetables!", YOU, 0.2, name="ME")], stickers=[parent_meter(0.22, 0.4, 1.4)], fx=["punch"])
s.beat(3.2, "*again*", Set(dinner_set(famk(da="sit_phone", de="neutral", me="smirk")), **HOME), DIN_CAM, hands="stop",
       say=[say("No phones at the dinner table!", YOU, 0.2, name="ME")], stickers=[parent_meter(0.4, 0.52, 1.4)])
HW = [text((0.42, 0.78, -2.75), "FRACTIONS\n3/4 + 1/8 = ???", 0.5, 0.28, bg="#ffffff", fg="#212529", rot=(-70, 0, 0), weight=700)]
s.beat(3.6, "then: *homework*", Set(dinner_set(HW + famk(dt=[(0.2, 1.6)], da="sit_sad", de="sad", ma="sit_type", me="tired"), night=True), **NI), DIN_CAM, hands="none",
       say=[say("I don't GET fractions!", DAD, 0.2, who=(0.42, 1.65, -3.25), name="DAD")], sfx=[{"type": "fail", "at": 1.8}])
s.beat(3.4, "I said it *without thinking*", Set(dinner_set(HW + famk(mt=[(1.7, 1.2)], ma="sit_talk", me="angry", da="sit_sad"), night=True), **NI), DIN_CAM, hands="shrug",
       say=[say("Ask your mother.", YOU, 0.2, name="ME"), say("I'm doing MY homework!", MOM, 1.7, who=(-0.42, 1.55, -3.25), name="MOM")], stickers=[parent_meter(0.52, 0.62, 1.0)])
PEW = money_screen("📚 HOMEWORK", "~1 hr", "per day · avg US teen · Pew", color="#1c7ed6")
s.beat(4.2, "and teens do this *every day*", Set(dinner_set(HW + famk(da="sit_sad", de="shock", me="tired"), night=True), **NI),
       cam((0.1, 1.3, -1.4), (0.3, 1.0, -3.0)), hands="phone", screen=PEW,
       stickers=[badge("US teens spend about 1 hour a day on homework", at=0.9, title="REAL FACT · PEW RESEARCH", dur=2.9)], sfx=[{"type": "achievement", "at": 0.9}])
s.beat(3.0, "Dad did the math", Set(dinner_set(HW + famk(dt=[(0.2, 1.4)], da="sit_talk", de="shock"), night=True), **NI), cam((0.1, 1.2, -1.4), (0.42, 1.1, -3.2), dof=True), hands="none",
       say=[say("ONE HOUR? Every DAY?!", DAD, 0.2, who=(0.42, 1.65, -3.25), name="DAD", speed=1.1)], fx=["zoomin"])
s.beat(3.2, "9:30. *lights out*.", Set(apartment(extra=[dad((0, 0, -2.6), kid=True, act="beg", expr="sad", talk=[(0.2, 1.1)])]), sky=NIGHT, sun_dir=(1, 8, 6), light=1.1, ambient=1.25),
       cam((0, 1.55, 0.6), (0, 1.2, -2.6)), hands="point",
       say=[say("Five more minutes?", DAD, 0.2, who=(0, 2.05, -2.6), name="DAD"), say("Bed!", YOU, 1.6, name="ME")])
s.beat(3.6, "10 PM. I *collapsed*.", Set(apartment(extra=wall_clock((0.9, 1.9, -4.5), "10:00 PM", 1.2)), sky=NIGHT, sun_dir=(1, 8, 6), light=0.9, ambient=1.2), cam((0, 0.9, -3.0), (1.6, 1.6, -4.5), head="breathe"), hands="none",
       stickers=[label("so THAT'S why they go to bed at 10", at=0.8, x=0.5, y=0.25, dur=2.4), emoji("😴", 0.4, x=0.82, y=0.3, size=160)])

# ═════════════════════════ FRIDAY — BACK TO THE MEETING ═════════════════════════
MAIL = screen_ui(app="📧 Lincoln High", messages=[("them", "Re: your son DAVE"), ("them", "Please come in today at 4 PM."), ("them", "— Ms. Park")], bg="#101828", fg="#f1f3f5", accent=ACC, time="2:47")
s.beat(3.6, "Friday: an email from *school*", Set(office_desk(MAIL), **IN), cam((0, 1.22, -0.65), (0, 1.11, -1.45)), hands="none",
       stickers=[chapter("CHAPTER 5 · FRIDAY", "The Meeting")], sfx=[{"type": "notify", "at": 0.3}])
s.beat(3.2, "remember this?", Set(school_hall(extra=teens(2, 79, (0.3, 0, -7.5), ["phone", "idle"], ["neutral", "smile"])), sky=INDOOR, sun_dir=(1, 8, 6), light=1.45, ambient=1.2),
       cam((0, 1.6, 0.6), (0, 1.4, -6), to=(0, 1.6, -2.0), head="walk"), hands="none", stickers=[label("▶ back to the start", at=0.6, x=0.5, y=0.2, dur=2.2)])
s.beat(3.6, "yeah. *this*.", Set(conference(conf_people(teacher_talk=[(0.2, 2.6)], t_expr="angry")), **IN), CONF_CAM, hands="none",
       say=[say("He was texting in class. And he called me 'bro'.", TEACH, 0.2, who=(0.25, 1.75, -3.15), name="MS. PARK")])
s.beat(3.2, "parent mode: *activated*", Set(conference(conf_people(dad_act="sit_sad", dad_expr="cringe")), **IN), CONF_CAM, hands="point",
       say=[say("I'm very disappointed in you, young man.", YOU, 0.2, name="ME", speed=1.05)], stickers=[parent_meter(0.62, 0.8, 1.2)])
s.beat(3.4, "but then Ms. Park *smiled*", Set(conference(conf_people(teacher_talk=[(0.3, 2.3)], t_expr="smile", dad_act="sit", dad_expr="surprised")), **IN), CONF_CAM, hands="none",
       say=[say("But... he wrote the best essay in the class.", TEACH, 0.3, who=(0.25, 1.75, -3.15), name="MS. PARK")], sfx=[{"type": "sparkle", "at": 0.4}])
ESSAY = [text((-0.2, 1.0, -2.3), "MY HERO\nby Dave, age 44\n\nMy kid does this\nEVERY DAY.\nI had no idea. A+", 0.62, 0.62, bg="#ffe8a3", fg="#1b1b1b", rot=(-35, 0, 0), weight=900)]
s.beat(4.0, "the title was...", Set(conference(ESSAY + conf_people(t_act="sit", t_expr="smile", dad_act="sit", dad_expr="smile")), **IN), cam((0.0, 1.45, -1.3), (-0.2, 0.95, -2.3)),
       hands="none", stickers=[emoji("🥹", 2.6, x=0.82, y=0.3, size=170)], fx=["zoomin"])
s.beat(3.6, "Dad *meant* it", Set(conference(conf_people(dad_act="sit_talk", dad_expr="sad", dad_talk=[(0.2, 2.5)], t_act="sit", t_expr="smile")), **IN),
       cam((0.1, 1.2, -0.7), (-1.05, 0.95, -2.0), dof=True), hands="none",
       say=[say("Being a kid is HARD. I'm sorry I said it's easy.", DAD, 0.2, who=(-1.05, 1.6, -2.0), name="DAD")])
s.beat(3.0, "me too, Dad. *me too*.", Set(conference(conf_people(dad_act="sit", dad_expr="smile", t_act="sit", t_expr="smile")), **IN), CONF_CAM, hands="thumbsup",
       say=[say("Same. Being an adult is way worse.", YOU, 0.2, name="ME")])
s.beat(3.0, "moment: *over*", Set(conference(conf_people(dad_act="sit_talk", dad_expr="excited", dad_talk=[(0.2, 1.4)], t_act="sit", t_expr="smile")), **IN),
       cam((0.1, 1.2, -0.7), (-1.05, 0.95, -2.0), dof=True), hands="none",
       say=[say("Can we get ice cream?", DAD, 0.2, who=(-1.05, 1.6, -2.0), name="DAD")])

# ═════════════════════════ SATURDAY — SWAP BACK ═════════════════════════
famb = lambda mt=(), dt=(), me="smile", de="smile", ma="sit", da="sit", dad_kid=True: [mom((-0.42, 0, -3.25), act=ma, expr=me, talk=mt), dad((0.42, 0, -3.25), kid=dad_kid, act=da, expr=de, talk=dt)]
s.beat(3.6, "Saturday: *swap back*", Set(dinner_set(famb(mt=[(0.3, 1.9)], ma="sit_talk", me="smirk")), sky=SUNNY, sun_dir=(2, 8, 6), light=1.6, ambient=1.2), DIN_CAM, hands="none",
       say=[say("So... how was being an adult?", MOM, 0.3, who=(-0.42, 1.55, -3.25), name="MOM")], stickers=[chapter("CHAPTER 6 · SATURDAY", "Swap Back")])
s.beat(3.2, "I gave the job *back*", Set(dinner_set(famb(me="laugh")), sky=SUNNY, sun_dir=(2, 8, 6), light=1.6, ambient=1.2), DIN_CAM, hands="offer",
       hold=[O("box", (0, 0.0, 0), [0.3, 0.03, 0.22], "#f08c00"), text((0, 0.02, 0), "BILLS", 0.2, 0.07, bg="#f08c00", fg="#ffffff", rot=(-90, 0, 0))],
       say=[say("Terrible. Here. Take your bills.", YOU, 0.2, name="ME")])
s.beat(3.6, "Dad did *not* want to go back", Set(dinner_set(famb(dt=[(0.2, 2.4)], da="beg", de="sad")), sky=SUNNY, sun_dir=(2, 8, 6), light=1.6, ambient=1.2),
       cam((0.1, 1.2, -1.2), (0.42, 1.2, -3.2), dof=True), hands="none",
       say=[say("One more week? Please? I have a basketball game!", DAD, 0.2, who=(0.42, 1.75, -3.25), name="DAD")])
s.beat(2.6, "no.", Set(dinner_set(famb(da="sit", de="sad")), sky=SUNNY, sun_dir=(2, 8, 6), light=1.6, ambient=1.2), DIN_CAM, hands="none",
       say=[say("No.", YOU, 0.2, name="ME"), say("WHY NOT?!", DAD, 1.0, who=(0.42, 1.55, -3.25), name="DAD", speed=1.1)])
s.beat(3.4, "and I said it...", Set(dinner_set(famb(da="sit", de="shock", me="shock")), sky=SUNNY, sun_dir=(2, 8, 6), light=1.6, ambient=1.2), DIN_CAM, hands="point",
       say=[say("BECAUSE I SAID SO.", YOU, 0.4, name="ME", speed=0.9)], stickers=[parent_meter(0.8, 1.0, 1.2)], fx=["slowmo", "zoomin"], sfx=[{"type": "riser", "at": 0.0}])
s.beat(3.4, "*100%*", Set(dinner_set(famb(ma="cheer", me="laugh", da="facepalm", de="cringe")), sky=SUNNY, sun_dir=(2, 8, 6), light=1.6, ambient=1.2), DIN_CAM, hands="none",
       stickers=[badge("FULL PARENT MODE", at=0.2, title="ACHIEVEMENT UNLOCKED", dur=2.6)], sfx=[{"type": "achievement", "at": 0.2}], fx=["flash", "punch"])
s.beat(3.2, "Mom had *waited all week* for this", Set(dinner_set(famb(mt=[(0.3, 1.5)], ma="clap", me="laugh")), sky=SUNNY, sun_dir=(2, 8, 6), light=1.6, ambient=1.2),
       cam((-0.1, 1.2, -1.2), (-0.42, 1.1, -3.2), dof=True), hands="none", say=[say("Welcome to the club.", MOM, 0.3, who=(-0.42, 1.65, -3.25), name="MOM")])
s.beat(3.4, "I even did the dishes. *unasked*.", Set(kitchen_home(extra=[mom((1.3, 0, -2.6), act="cheer", expr="shock", ry=-30, talk=[(1.6, 1.2)])]), **HOME),
       cam((-0.6, 1.55, -2.0), (1.1, 1.4, -2.7)), hands="hold", hold=[O("cylinder", (0, 0.02, 0), [0.24, 0.015, 0.24], "#ffffff", material="ceramic")],
       say=[say("Who ARE you?!", MOM, 1.6, who=(1.3, 1.95, -2.6), name="MOM")], sfx=[{"type": "sparkle", "at": 0.3}])

# ═════════════════════════ MONDAY — EPILOGUE ═════════════════════════
QUIZ = [text((0, 0.745, 0.5), "POP QUIZ\n1) 3/4 + 1/8 = ?", 0.42, 0.28, bg="#ffffff", fg="#212529", rot=(-90, 0, 0), weight=700)]
s.beat(3.6, "Monday. a *pop quiz*.", Set(classroom_real(wall="#c9b99c", extra=QUIZ + [teacher((0.5, 0, -4.8), act="talk", expr="neutral", talk=[(0.3, 1.3)])]), **CLASS),
       cam((0.1, 1.45, -0.8), (0.45, 1.4, -4.8)), hands="none",
       say=[say("Pop quiz, everyone!", TEACH, 0.3, who=(0.5, 2.0, -4.8), name="MS. PARK")], stickers=[chapter("ONE WEEK LATER", "Back to School")])
s.beat(3.4, "honestly? a *vacation*", Set(classroom_real(wall="#c9b99c", extra=QUIZ + people(3, 88, at=(0, 0, -2.3), spread=(3, 0, 1.5), act="sit_sad", age="teen", look="ahead", ry=180)), **CLASS),
       cam((0, 1.2, 1.0), (0, 0.85, -0.6)), hands="thumbsup", say=[say("No rent? No Kevin? I LOVE school!", YOU, 0.2, name="ME")],
       stickers=[label("everyone else: 😩", at=1.8, x=0.5, y=0.2, dur=1.4)])
BOSSCALL = screen_ui(app="📞 INCOMING CALL", big="MR. GRANT", sub="Dad's boss", button="Answer", bg="#111827", fg="#ffffff", accent="#2b8a3e")
s.beat(3.4, "then my phone *buzzed*", Set(classroom_real(wall="#c9b99c", extra=QUIZ), **CLASS), cam((0, 1.2, 1.05), (0, 0.76, 0.35)), hands="phone", screen=BOSSCALL,
       sfx=[{"type": "notify", "at": 0.2}, {"type": "notify", "at": 0.9}, {"type": "notify", "at": 1.6}],
       stickers=[label("📞 INCOMING: DAD'S BOSS", at=0.4, x=0.5, y=0.2, dur=2.6)])
s.beat(4.0, "uh oh", Set(classroom_real(wall="#c9b99c", extra=QUIZ), **CLASS), cam((0, 1.2, 1.05), (0, 0.76, 0.35)), hands="phone", screen=screen_ui(app="📞 MR. GRANT", big="0:04", sub="on call", bg="#111827", fg="#ffffff", accent="#2b8a3e"),
       say=[dict(say("We need the Vice President of Vibes. 3 PM. Don't be late.", BOSS, 0.2, name="MR. GRANT 📞"), x=0.5, y=0.22)])
s.beat(3.8, "would YOU swap? 👇", Set(classroom_real(wall="#c9b99c", extra=QUIZ + [teacher((0.45, 0, -4.8), act="hips", expr="smirk")]), **CLASS), cam((0.1, 1.45, -0.8), (0.45, 1.4, -4.8)), hands="none",
       stickers=[stamp("PART 2?", 0.5, color=ACC, y=0.32, size=150), label("would YOU swap lives with your parents? 👇", at=1.2, x=0.5, y=0.62, dur=2.5)],
       sfx=[{"type": "boing", "at": 0.5}])

# ── chapters for the description (start times from the beats) ──
def ts(i):
    t = sum(b["dur"] for b in s.beats[:i]); return f"{int(t // 60)}:{int(t % 60):02d}"


starts = {}
acc = 0.0
for i, b in enumerate(s.beats):
    for st in b["stickers"]:
        if st.get("kind") == "badge" and (st.get("title", "").startswith("CHAPTER") or st.get("title") == "ONE WEEK LATER"):
            starts[st["title"] + "|" + st["text"]] = i
chap = ["0:00 Cold open: the meeting"] + [f"{ts(i)} {k.split('|')[0].split('· ')[-1].title()} – {k.split('|')[1]}" for k, i in starts.items()]
desc = ("I swapped lives with my parents for one week. I got the bills, the groceries and Dad's job.\n"
        "They got school, homework and a 9:30 bedtime.\n"
        "It went great. (It did not go great.)\n\n" + "\n".join(chap) +
        "\n\nWould YOU swap lives with your parents for a week? What would you do first? 👇\n\n#whatif #funny #parents")
print(desc)
s.save(tags=["what if you swapped lives with your parents", "swapped lives", "parents vs kids", "becoming my parents", "because I said so",
             "dad jokes", "parent teacher meeting", "pov", "what if", "dink dunk", "funny family", "life swap"],
       description=desc, pinned="Would YOU swap lives with your parents for a week? What would you do first? 👇 (Part 2: swap with your TEACHER?)")
