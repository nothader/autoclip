"""Original story (fiction written for Do The Do). Format: verdict Short."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from sf.build import build  # noqa: E402

STORY = {
    "slug": "grandma_dress",
    "title": "My mom SOLD my wedding dress… to my sister 😳 #shorts",
    "accent": "#ffd43b", "hostColor": "#ff6b9d", "host": "DO",
    "voices": {"n": "af_heart", "h": "am_puck"}, "speed": {"n": 1.08, "h": 1.1},
    "brand": {"name": "Do The Do", "handle": "dothado", "mono": "DTD", "color": "#7048e8"},
    "bg": {"seed": 11, "sky": ["#140f3a", "#ff6a5c", "#ffb36b"], "palette": ["#ff6b6b", "#ffd43b", "#69db7c", "#4dabf7", "#b197fc"], "speed": 6.5},
    "card": {"title": "My mom sold my wedding dress… to my sister. And she wore it first.", "sub": "u/dothado · 2h · story", "lines": 1},
    "lines": [
        {"text": "My mom sold my wedding dress... to my sister. And she wore it first.", "hi": ["sister."], "gap": 0.35},
        {"text": "My grandma sewed that dress by hand before she passed. It was always going to be mine."},
        {"text": "Then last month, I open Instagram. And there it is. My little sister, walking down the aisle. In MY dress.", "hi": ["MY"], "flag": "dress."},
        {"who": "h", "text": "Oh no. Oh, she did NOT.", "gap": 0.3},
        {"text": "So I text the family group chat.", "gap": 4.2},
        {"text": "A hundred dollars. For a dress my grandma spent a whole year making.", "hi": ["hundred"]},
        {"who": "h", "text": "Grandma is haunting somebody tonight.", "gap": 0.3},
        {"text": "So I skipped Sunday dinner. Now everyone says I'm ruining Christmas over a piece of cloth.", "flag": "cloth."},
        {"text": "Am I wrong for not talking to them until they apologize?"},
    ],
    "thread": {"title": "👨‍👩‍👧 Family", "start_line": 4, "end_line": 4, "first": 0.9, "every": 1.15, "msgs": [
        {"from": "me", "text": "Is that GRANDMA'S dress?? 😳"},
        {"from": "them", "name": "Mom", "text": "You weren't using it 🙂 she paid $100", "flag": True},
        {"from": "them", "name": "Sister", "text": "omg it's just fabric, relax", "flag": True},
    ]},
    "verdict": {"question": "WHO'S WRONG?", "options": ["👩 MOM", "👰 SISTER", "🙋 ME (OP)"], "cta": "COMMENT YOUR VERDICT 👇", "dur": 3.2,
                "line": {"who": "h", "text": "Who's wrong here? Comment your verdict."}},
}

if __name__ == "__main__":
    build(STORY)
