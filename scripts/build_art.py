#!/usr/bin/env python3
"""Generate hero banner and footer SVGs (onyx + dark shiny gold)."""

from utils import ASSETS, GENERATED, ONYX, GOLD, GOLD_DIM, GOLD_BRIGHT, TEXT, ensure_dirs

def write_hero():
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="220" viewBox="0 0 1200 220">
  <rect width="1200" height="220" fill="{ONYX}"/>
  <rect x="0" y="0" width="8" height="220" fill="{GOLD}"/>
  <text x="40" y="70" font-family="JetBrains Mono, monospace" font-size="28" fill="{GOLD}" font-weight="600">
    Arjun Karuthirumarajan
  </text>
  <text x="40" y="110" font-family="JetBrains Mono, monospace" font-size="18" fill="{TEXT}">
    AI systems  ·  Hardware-aware ML  ·  Robotics
  </text>
  <text x="40" y="150" font-family="JetBrains Mono, monospace" font-size="14" fill="{GOLD_DIM}">
    models × accelerators × physical agents
  </text>
  <text x="40" y="190" font-family="JetBrains Mono, monospace" font-size="12" fill="{GOLD_BRIGHT}">
    ❯ building at the edge of software and hardware
  </text>
</svg>'''
    (GENERATED / "hero.svg").write_text(svg, encoding="utf-8")
    print("✓ generated/hero.svg")

def write_footer():
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="800" height="40" viewBox="0 0 800 40">
  <rect width="800" height="40" fill="{ONYX}"/>
  <line x1="0" y1="20" x2="800" y2="20" stroke="{GOLD_DIM}" stroke-width="1"/>
  <text x="400" y="26" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="12" fill="{GOLD}">
    exit 0
  </text>
</svg>'''
    (GENERATED / "footer.svg").write_text(svg, encoding="utf-8")
    print("✓ generated/footer.svg")

if __name__ == "__main__":
    ensure_dirs()
    write_hero()
    write_footer()
