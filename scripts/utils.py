"""Common ONYX drawing primitives. All coordinates are in viewBox units."""
from pathlib import Path
from html import escape
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "generated"
BLACK, INK, PANEL, BORDER = "#080808", "#101010", "#151515", "#292929"
LINE, GREY, PALE, WHITE = "#383838", "#B8B8B8", "#E5E5E5", "#FFFFFF"
SANS = "Helvetica Neue, Helvetica, Arial, sans-serif"
MONO = "SFMono-Regular, Consolas, Liberation Mono, monospace"
WIDTH, PAD = 960, 36
PHONE, INSET = 420, 24
USER = "Arjunrajan3759"


def label(x, y, value, size, color=WHITE, weight=400, tracking=0, mono=False):
    return (f'<text x="{x}" y="{y}" font-family="{MONO if mono else SANS}" '
            f'font-size="{size}" font-weight="{weight}" letter-spacing="{tracking}" '
            f'fill="{color}">{escape(value)}</text>\n')


def path(d, stroke=LINE, width=1, fill="none", attrs=""):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" {attrs}/>\n'


def dot(x, y, r=3, fill=WHITE, stroke="none"):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}"/>\n'


def group(transform, body):
    return f'<g transform="{transform}">\n{body}</g>\n'


def save(name, w, h, title, body, background=BLACK):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
           f'viewBox="0 0 {w} {h}" role="img">\n<title>{escape(title)}</title>\n'
           f'<rect width="{w}" height="{h}" fill="{background}"/>\n{body}</svg>\n')
    ElementTree.fromstring(svg)
    OUT.mkdir(exist_ok=True)
    target = OUT / f"{name}.svg"
    temp = target.with_suffix(".tmp")
    temp.write_text(svg, encoding="utf-8", newline="\n")
    temp.replace(target)
    print(target.name)
