from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
GENERATED = ROOT / "generated"

# Palette – onyx black + dark shiny gold
ONYX = "#0A0A0A"
GOLD = "#C9A227"
GOLD_DIM = "#8B7355"
GOLD_BRIGHT = "#E8D48B"
TEXT = "#E8E0D0"

def ensure_dirs():
    ASSETS.mkdir(exist_ok=True)
    GENERATED.mkdir(exist_ok=True)
