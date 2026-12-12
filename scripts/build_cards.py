#!/usr/bin/env python3
"""Generate simple project cards and a basic stats strip."""

from utils import GENERATED, ONYX, GOLD, GOLD_DIM, TEXT, ensure_dirs

PROJECTS = [
    ("Tether.AI", "Hot-swap local LLMs · zero cloud", "AI"),
    ("Route-Reasoning", "Agent reasoning skill", "AI"),
    ("Noise-characterization", "Answer + citation drift harness", "AI"),
    ("GeoGuard_Harness", "Geometry &amp; safety for robotics agents", "Robotics"),
    ("ROS-motor-controller", "micro-ROS · PWM · PID · encoders", "Robotics"),
    ("GEMMA-CLI", "Coding CLI on Gemma models", "Tooling"),
]

def card(title: str, subtitle: str, domain: str, idx: int) -> str:
    return f'''
  <g transform="translate(0, {idx * 70})">
    <rect width="580" height="60" rx="6" fill="{ONYX}" stroke="{GOLD_DIM}" stroke-width="1"/>
    <text x="16" y="28" font-family="JetBrains Mono, monospace" font-size="16" fill="{GOLD}" font-weight="600">{title}</text>
    <text x="16" y="48" font-family="JetBrains Mono, monospace" font-size="12" fill="{TEXT}">{subtitle}</text>
    <text x="520" y="35" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="11" fill="{GOLD_DIM}">{domain}</text>
  </g>'''

def write_cards():
    body = "\n".join(card(t, s, d, i) for i, (t, s, d) in enumerate(PROJECTS))
    height = 20 + len(PROJECTS) * 70
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="600" height="{height}" viewBox="0 0 600 {height}">
  <rect width="600" height="{height}" fill="{ONYX}"/>
  {body}
</svg>'''
    (GENERATED / "cards.svg").write_text(svg, encoding="utf-8")
    print("✓ generated/cards.svg")

def write_stats_placeholder():
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="600" height="80" viewBox="0 0 600 80">
  <rect width="600" height="80" fill="{ONYX}" stroke="{GOLD_DIM}" stroke-width="1" rx="6"/>
  <text x="30" y="35" font-family="JetBrains Mono, monospace" font-size="14" fill="{GOLD}">telemetry</text>
  <text x="30" y="58" font-family="JetBrains Mono, monospace" font-size="12" fill="{TEXT}">
    commits · PRs · stars  —  update via GraphQL later
  </text>
</svg>'''
    (GENERATED / "stats.svg").write_text(svg, encoding="utf-8")
    print("✓ generated/stats.svg")

if __name__ == "__main__":
    ensure_dirs()
    write_cards()
    write_stats_placeholder()
