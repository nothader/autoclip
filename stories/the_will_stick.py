"""Stick-figure (hand-drawn line art on paper) version of the_will, for a style comparison."""
import importlib.util, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
spec = importlib.util.spec_from_file_location("the_will", Path(__file__).with_name("the_will.py")); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
from sf.build import build
STORY = dict(m.STORY, slug="the_will_stick", style="stick")
if __name__ == "__main__":
    build(STORY)
