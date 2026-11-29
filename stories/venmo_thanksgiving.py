"""Original story (fiction, written for Do The Do): 'The $40 Thanksgiving'. Stick-style twist Short, first person.
Timely: US Thanksgiving weekend 2026."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from sf.build import build  # noqa: E402

CAST = {
    "me": dict(hair="long", hairColor="#3a2418", seed=71),
    "derek": dict(hair="spiky", hairColor="#2a1c14", seed=72),
    "sam": dict(hair="short", hairColor="#3a2a20", seed=73),
    "gran": dict(hair="bun", hairColor="#cfcfcf", glasses=True, age="old", earrings=True, seed=74),
    "aunt": dict(hair="bob", hairColor="#7a4a30", earrings=True, seed=75),
    "cousin": dict(hair="curly", hairColor="#1d1512", seed=76),
}


def C(id, x=540, y=2000, s=1.15, **kw):
    return dict(id=id, x=x, y=y, s=s, **kw)


def face_cam(c, zoom=1.8, drift=0.08, dy=0):
    hy = c["y"] - 610 * c["s"] + dy
    return {"from": [c["x"], hy + 40, zoom], "to": [c["x"], hy + 30, zoom * (1 + drift)]}


def low_cam(x=540, zoom=1.25):   # keeps faces in the lower half while the group chat covers the top
    return {"from": [x, 1040, zoom], "to": [x, 1030, zoom * 1.06]}


def shot(bg, tod="golden", chars=(), props=(), cam=None, **kw):
    return dict(bg=bg, tod=tod, chars=list(chars), props=list(props), cam=cam or {"from": [540, 980, 1.0], "to": [540, 960, 1.07]}, **kw)


me, derek, sam, gran = C("me"), C("derek"), C("sam"), C("gran")
REQ = dict(kind="payReq", x=540, y=1000, from_="Derek", amount="$40.00", memo="Thanksgiving dinner 🦃 thanks fam!")
REQ = {("from" if k == "from_" else k): v for k, v in REQ.items()}

L = [
    ("My brother-in-law sent the whole family a payment request,", shot("plain", props=[dict(REQ, s=1.05)], cam={"from": [540, 1000, 1.25], "to": [540, 1000, 1.02]}),
     dict(mood="tense", hi=["payment", "request,"])),
    ("for Thanksgiving dinner.", shot("dining", props=[dict(kind="turkey", x=540, y=1250, s=1.2, steam=True)], cam={"from": [540, 1200, 1.0], "to": [540, 1220, 1.15]}),
     dict(mood="build", hi=["Thanksgiving"])),
    ("Forty dollars a head,", shot("plain", props=[dict(REQ, s=1.35)], cam={"from": [540, 1080, 1.6], "to": [540, 1090, 1.8]}), dict(mood="tense", hi=["Forty"])),
    ("for a dinner I cooked, in my own house.", shot("kitchen", chars=[C("me", 380, 2000, 1.05, expr="angry", look=1)], props=[dict(kind="turkey", x=800, y=1420, s=0.6)],
                                                     cam={"from": [560, 1250, 1.0], "to": [540, 1240, 1.08]}), dict(mood="build")),
    ("Derek showed up with one bag of rolls,", shot("house", chars=[C("derek", expr="smug", pose="wave")], cam={"from": [540, 1350, 1.05], "to": [540, 1330, 1.15]}), dict(mood="calm")),
    ("still frozen.", shot("house", chars=[C("derek", expr="smug", look=0.3)], cam=face_cam(derek, 2.0)), dict(mood="smug", hi=["frozen."])),
    ("He ate three plates,", shot("dining", chars=[C("derek", 540, 1900, 1.0, expr="happy", talking=True)], props=[dict(kind="turkey", x=540, y=1520, s=0.55, front=True)],
                                  cam={"from": [540, 1250, 1.05], "to": [540, 1240, 1.12]}), dict(mood="calm", hi=["three"])),
    ("packed up all the leftovers,", shot("kitchen", chars=[C("derek", expr="smug", pose="point")], cam={"from": [600, 1300, 1.1], "to": [560, 1290, 1.2]}), dict(mood="smug")),
    ("and at eleven that night, my phone buzzed.", shot("bedroom", "night", chars=[C("me", expr="neutral", pose="phone", look=0.3)], cam={"from": [540, 1350, 1.2], "to": [540, 1330, 1.28]}),
     dict(mood="tense")),
    ("My husband just stared at his screen.", shot("bedroom", "night", chars=[C("sam", expr="shock", pose="phone")], cam=face_cam(sam, 1.7)), dict(mood="calm")),
    ("Then the family group chat exploded.", shot("bedroom", "night", chars=[C("me", expr="shock", pose="phone")], cam=low_cam()),
     dict(mood="build", gap=0.6)),
    ("My aunt actually paid it.", shot("living", chars=[C("aunt", expr="happy", pose="phone")], cam=low_cam()), dict(mood="calm", hi=["paid"])),
    ("My cousin sent him a single turkey emoji.", shot("living", chars=[C("cousin", expr="smug", pose="phone")], cam=low_cam(zoom=1.35)), dict(mood="smug")),
    ("And then, Grandma started typing.", shot("living", "dusk", chars=[C("gran", expr="neutral", pose="phone", look=0.2)], cam=low_cam()),
     dict(mood="tense", hi=["Grandma"])),
    ("We all watched those three little dots for a full minute.", shot("bedroom", "night", chars=[C("me", 360, 2000, 1.0, expr="scared", pose="phone"), C("sam", 760, 2000, 1.0, expr="scared", pose="phone", flip=True)],
                                                                      cam=low_cam()), dict(mood="tense")),
    ("Paid, sweetheart.", shot("living", "dusk", chars=[C("gran", expr="smug", talking=True)], cam=low_cam(zoom=1.45)), dict(who="h", mood="reveal")),
    ("Now, about the three thousand dollars you borrowed in 2019.", shot("living", "dusk", chars=[C("gran", expr="smug", talking=True, look=0.3)], cam=low_cam(zoom=1.6)),
     dict(who="h", mood="smug", hi=["thousand"])),
    ("Derek left the group chat in under ten seconds.", shot("house", "night", chars=[C("derek", expr="shock")], cam=face_cam(derek, 2.8, 0.12), fx=["shake"]),
     dict(mood="reveal", hi=["left"], sfx=[{"type": "hit", "at": 0.0, "gain": 0.9}])),
    ("Grandma has never looked happier.", shot("living", "golden", chars=[C("gran", expr="happy", look=0)], cam=face_cam(gran, 1.5, 0.05)), dict(mood="calm")),
]

STORY = {
    "slug": "venmo_thanksgiving", "engine": "ink", "style": "stick", "title": "He charged us $40 for Thanksgiving… then Grandma replied 💀 #shorts",
    "voices": {"n": {"af_heart": 0.5, "af_nicole": 0.5}, "h": {"af_sarah": 0.6, "af_bella": 0.4}}, "speed": {"n": 1.24, "h": 1.12},
    "pitch": {"n": -0.6, "h": -1.2}, "directed": True,
    "brand": {"name": "Do The Do", "handle": "dothado"}, "cast": CAST, "music_style": "cine", "music_seed": 14,
    "captionColor": "#ffe7a3", "accent": "#e86a5a", "lines": [],
    "thread": {"title": "👨‍👩‍👧 Family", "start_line": 10, "end_line": 16, "hold": 1.2, "msgs": [
        {"from": "them", "name": "Derek", "text": "Thanksgiving 🦃 $40/person, thanks fam!", "at_line": 10, "dt": 0.3, "flag": True},
        {"from": "them", "name": "Aunt Linda", "text": "Sent ✅", "at_line": 11, "dt": 0.6},
        {"from": "them", "name": "Cousin Jay", "text": "🦃", "at_line": 12, "dt": 0.8},
        {"from": "them", "name": "Grandma", "text": "Paid, sweetheart.", "at_line": 15, "dt": 0.1},
        {"from": "them", "name": "Grandma", "text": "Now about the $3,000 you borrowed in 2019 💅", "at_line": 16, "dt": 0.2},
    ]},
}
for text, sh, extra in L:
    extra = dict(extra); extra.setdefault("gap", 0.26 if text.endswith((".", "?")) else 0.14)
    STORY["lines"].append(dict(text=text, shot=sh, **extra))

if __name__ == "__main__":
    build(STORY)
