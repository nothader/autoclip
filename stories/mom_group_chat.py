"""What if your mom joined your group chat? 30 s Short (film look).
Structure: COLD OPEN + REWIND — opens mid-disaster on the school bus (every kid turned around in their seat, phones up, laughing),
freeze-frame "how did we get here?", then rewind to yesterday: you add "Mom" instead of your friend "Mo", and it escalates
beat by beat in new places (your bedroom at night, Mom's kitchen, the phone close-up, a silent classroom, your friend's bedroom
at 1 AM, a living room full of moms) until it catches up with the bus.
Ending: soft twist + part-2 tease — the chat is renamed "MOMS UNITED 💐" and Mom removes YOU from your own group chat.
(no meter, no stage stamps, no training tape, no countdown, no vote.)
Real fact: Pew Research Center (Dec 2024) — 46% of U.S. teens say they are online "almost constantly".
Source: https://www.pewresearch.org/internet/2024/12/12/teens-social-media-and-technology-2024/
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "dink"))
from kit import Story, Set, cam, say, badge, stamp, floaty, label, emoji, meter, INDOOR, DAY, NIGHT  # noqa: E402
from assets import (O, SKIN, person, people, screen_ui, text, lamp, room, bedroom, kitchen_home, apartment,  # noqa: E402
                    classroom_real, bus_inside, chair, table)

ACC = "#f783ac"
s = Story("mom_group_chat", "What if your mom joined your group chat?", accent=ACC, look="film",
          hook=["WHAT IF YOUR", "MOM", "JOINED THE GROUP CHAT?"], hook_accent=1, skin=SKIN["light"], sleeve="#1098ad", mood="sneaky",
          grade={"tint": [1.03, 0.99, 1.02], "sat": 1.06, "contrast": 1.05})
MOM, JAY, MAYA, LEO, TEACH, MOM2 = "af_bella", "am_puck", "af_sky", "am_eric", "bf_emma", "af_heart"

MOM_KW = dict(top=ACC, bottom="#495057", outfit="sweater", skin="fair", hair="bun", hair_color="brown", glasses=True, earrings=True,
              feminine=True, seed=31)


def mom(at, **kw):
    d = dict(MOM_KW)
    d.update(kw)
    return person(at, **d)


def chat(app="SQUAD 🔥", messages=(), big=None, sub=None, lines=(), button=None):
    return screen_ui(app=app, messages=messages, big=big, sub=sub, lines=lines, button=button, bg="#121417", fg="#f1f3f5", accent=ACC)


EMOJIS = "👋😂🥰🙏🔥🎉💐😎👍🌈🍕✨❤️🧁"   # 14
BUS_LIGHT = dict(sky=DAY, sun_dir=(3, 8, 4), light=1.3, ambient=1.4)


def bus_kids(expr="laugh"):
    spots = [(-0.32, -1.0), (0.5, -2.0), (-0.5, -3.1), (0.5, -4.2), (-0.45, -5.3)]
    kids = people(5, 88, look="you", age="teen")
    acts = ["laugh", "phone", "point", "laugh", "selfie"]
    out = []
    for k, (x, z), a in zip(kids, spots, acts):
        k = dict(k, at=[x, 0.0, z], act=a, expr=expr)
        if a == "laugh":
            k["hold"] = "phone"
        out.append(k)
    return out


# 1 — COLD OPEN: the whole bus turned around, phones up, laughing at you
s.beat(3.6, "the whole bus is *laughing*", Set(bus_inside(extra=bus_kids()), **BUS_LIGHT),
       cam((0.15, 1.25, 0.7), (0, 1.08, -3.0)), hands="none",
       say=[say("'Good morning, my little CUPCAKE'?!", JAY, 0.5, who=(-0.32, 1.95, -1.0), name="JAYDEN", dur=2.0)],
       sfx=[{"type": "crowd", "at": 0.2}], fx=["punch"], freeze={"at": 2.75, "label": "how did we get here? ⏪"})

# 2 — REWIND: yesterday, your bedroom — you meant to add "Mo"
ADD = chat("➕ ADD TO SQUAD 🔥", big="Mom", sub="(you meant: Mo)", button="ADDED ✓")
s.beat(3.2, "yesterday: you meant to add *Mo*", Set(bedroom(wall="#3d4656", blanket="#1098ad", night=True), sky=NIGHT, light=0.9, ambient=1.2),
       cam((0.2, 1.2, -1.0), (0, 1.0, -3.4)), hands="phone", screen=ADD,
       stickers=[label("⏪ 1 DAY EARLIER", at=0.05, x=0.5, y=0.12, dur=3.0), stamp("WRONG MO", 1.6, color=ACC, y=0.36, size=150)],
       sfx=[{"type": "whoosh", "at": 0.0}, {"type": "notify", "at": 1.2}], fx=["whip"], tint="rgba(60,80,140,0.10)")

# 3 — Mom's kitchen: she found the emoji button
kmom = mom((0.2, 0, -2.6), act="text", expr="excited", talk=[(0.3, 2.0)], hold="phone")
s.beat(3.3, "Mom found the *emoji button*", Set(kitchen_home(extra=[kmom]), sky=DAY, sun_dir=(2, 8, 6), light=1.7),
       cam((-0.3, 1.6, 0.3), (0.2, 1.4, -2.6)), hands="none",
       say=[say("Ooh! How do I make the little yellow faces?", MOM, 0.3, who=(0.2, 2.05, -2.6), name="MOM")],
       stickers=[floaty("😂", 1.6, x=0.25, y=0.32, size=110, color="#ffffff"), floaty("🥰", 1.9, x=0.75, y=0.3, size=110, color="#ffffff"),
                 floaty("🙏", 2.2, x=0.5, y=0.24, size=110, color="#ffffff")])

# 4 — the phone: 14 emojis, per message
FLOOD = chat(messages=[("them", "MOM: hi kids!! " + EMOJIS), ("them", "JAYDEN: who is this 💀"), ("them", "MOM: It's Mom. Love, Mom ❤️")])
s.beat(3.4, "*14 emojis*. per message.", Set(bedroom(wall="#3d4656", blanket="#1098ad", night=True), sky=NIGHT, light=0.9, ambient=1.2),
       cam((0.2, 1.2, -1.0), (0, 1.0, -3.4)), hands="phone", screen=FLOOD,
       stickers=[emoji("💀", 2.2, x=0.8, y=0.22, size=170)],
       sfx=[{"type": "notify", "at": 0.2}, {"type": "notify", "at": 0.9}, {"type": "notify", "at": 1.6}], fx=["zoomin"])

# 5 — silent classroom: every phone buzzes at once (baby photo) + REAL FACT
studs = [dict(p, at=list(xyz), ry=0, act=a, expr=e) for p, xyz, a, e in zip(people(4, 47, look="you", age="teen"),
                                                  [(-0.55, 0, -1.9), (0.6, 0, -2.1), (1.25, 0, -3.1), (-1.15, 0, -3.2)],
                                                  ["laugh", "point", "phone", "laugh"], ["laugh", "grin", "laugh", "excited"])]
teacher = person((2.3, 0, -5.4), top="#364fc7", outfit="blazer", skin="deep", hair="short", hair_color="black", glasses=True,
                 act="cross", expr="angry", age="adult", feminine=True, talk=[(2.2, 0.9)], seed=52)
s.beat(3.5, "she posted your *baby photo*", Set(classroom_real(extra=studs + [teacher]), sky=INDOOR, sun_dir=(1, 8, 6), light=1.3, ambient=1.3),
       cam((0.1, 1.4, 0.9), (0.1, 1.25, -2.6)), hands="none",
       say=[say("Is that YOU in the bathtub?!", MAYA, 0.3, who=(-0.55, 1.85, -1.9), name="MAYA")],
       stickers=[badge("46% of US teens are online 'almost constantly' 📱", at=1.4, title="REAL FACT · PEW 2024", dur=2.0)],
       sfx=[{"type": "notify", "at": 0.05}, {"type": "notify", "at": 0.15}, {"type": "crowd", "at": 0.6}])

# 6 — your friend's bedroom, 1 AM: Mom texts HIM
leo = person((0.1, 0, -2.3), top="#2b8a3e", outfit="hoodie", skin="brown", hair="curly", hair_color="black", age="teen", act="phone",
             expr="shock", seed=64, look="you")
s.beat(3.3, "she texts your friends at *1 AM*", Set(bedroom(wall="#2d3340", blanket="#e8590c", night=True, extra=[leo, lamp((0.1, 1.4, -1.6), "#a5d8ff", 2.5, 3, hidden=True)]),
                                                    sky=NIGHT, light=0.8, ambient=1.3),
       cam((0.5, 1.5, 0.2), (0.1, 1.4, -2.3)), hands="none",
       say=[dict(say("MOM: Leo, does YOUR mom know you're up? 🙂", MOM, 0.3, name="📱 SQUAD 🔥", dur=2.4), x=0.5, y=0.22)],
       stickers=[label("Leo (scared)", who=(0.1, 1.9, -2.3), at=2.0, side="right", dur=1.2)],
       sfx=[{"type": "notify", "at": 0.1}], fx=["dutch"])

# 7 — living room: then she added the other moms
moms = [mom((-0.9, 0, -3.5), act="sit_phone", expr="laugh"),
        person((0.0, 0, -3.6), top="#ffd8a8", outfit="sweater", skin="tan", hair="long", hair_color="black", feminine=True, earrings=True,
               act="sit_talk", expr="happy", talk=[(0.4, 1.7)], seed=71),
        person((0.9, 0, -3.5), top="#91a7ff", outfit="blazer", skin="light", hair="bob", hair_color="blonde", feminine=True,
               act="sit_phone", expr="laugh", seed=72),
        person((1.6, 0, -2.7), top="#63e6be", outfit="dress", skin="deep", hair="curly", hair_color="black", feminine=True,
               act="drink", expr="smile", hold="coffee", ry=-30, seed=73)]
s.beat(3.3, "then she added *the other moms*", Set(apartment(extra=moms), sky=DAY, sun_dir=(2, 8, 6), light=1.6),
       cam((0.3, 1.5, 0.6), (0.2, 1.0, -3.4)), hands="shrug",
       say=[say("Who made this group? It's SO fun!", MOM2, 0.4, who=(0.0, 1.55, -3.6), name="LEO'S MOM")],
       stickers=[stamp("+6 MOMS", 1.5, color=ACC, y=0.52, size=150)], sfx=[{"type": "boing", "at": 1.5}])

# 8 — back on the bus: caught up
s.beat(3.0, "...and that's how we *got here*", Set(bus_inside(extra=bus_kids("grin")), **BUS_LIGHT),
       cam((0.15, 1.25, 0.9), (0, 1.08, -3.0), to=(0.15, 1.2, 0.5)), hands="none",
       say=[say("CUPCAKE! CUPCAKE!", MAYA, 0.3, who=(0.5, 1.95, -2.0), name="MAYA", speed=1.1)],
       sfx=[{"type": "crowd", "at": 0.1}])

# 9 — twist: the chat is hers now. Mom removed YOU.
GONE = chat("MOMS UNITED 💐", messages=[("them", "MOM renamed the group 💐"), ("them", "MOM removed you 🥰"),
                                         ("them", "MOM: bedtime, cupcake ❤️🧁")])
s.beat(3.4, "Mom *removed you* from your own chat", Set(bus_inside(extra=bus_kids("laugh")), **BUS_LIGHT),
       cam((0.15, 1.25, 0.7), (0, 1.1, -3.0)), hands="phone", screen=GONE,
       stickers=[stamp("REMOVED 😭", 1.5, color=ACC, y=0.3, rot=-8, size=150), label("part 2: DAD finds the chat? 👀", at=2.3, x=0.06, y=0.62, dur=1.1)],
       sfx=[{"type": "notify", "at": 0.2}, {"type": "fail", "at": 1.5}], fx=["punch"])

s.save(tags=["what if your mom joined your group chat", "mom group chat", "what if", "pov", "funny", "alternative world", "dink dunk",
             "animation", "group chat", "mom"],
       description="You meant to add your friend Mo. You added MOM. 📱💀\n"
                   "14 emojis per message, your baby photo in class... and then she added the other moms.\n\n"
                   "What's the most embarrassing text YOUR mom ever sent? 👇\n\n#groupchat #whatif #funny",
       pinned="What's the most embarrassing text YOUR mom ever sent? 👇 (part 2: Dad finds the chat...)")
