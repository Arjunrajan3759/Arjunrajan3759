"""Exploded axonometric package and closing signal trace."""
from utils import (BLACK, BORDER, GREY, INK, LINE, PALE, WHITE, PHONE, INSET,
                   WIDTH, PAD, dot, group, label, path, save)

NAME = "Arjun Karuthirumarajan"
FIELDS = "AI systems   /   Accelerators   /   Robotics"
LINE_ONE = "From neural networks to the silicon beneath them."


def layer(radius, y, depth, surface):
    # Project the local square onto the same two axes on every level.
    r, h = radius, radius * .45
    sides = path(f"M{-r} 0L0 {h}V{h+depth}L{-r} {depth}Z", GREY, .8, LINE)
    sides += path(f"M{r} 0L0 {h}V{h+depth}L{r} {depth}Z", GREY, .8, INK)
    top = path(f"M{-r} 0L0 {-h}L{r} 0L0 {h}Z", PALE, 1.2, "url(#silicon)")
    scale = r / 200
    plane = group(f"matrix(1 .45 -1 .45 0 0) scale({scale})", surface)
    for i in range(1, 32):
        x = round(r*i/32, 2)
        z = round(h*(1-i/32)+1, 2)
        sides += path(f"M{-x} {z}v{depth-2}", PALE, .8)
        sides += path(f"M{x} {z}v{depth-2}", LINE, 1.2)
    return group(f"translate(0 {y})", sides + top + plane)


def package():
    art = f"""<defs>
<linearGradient id="silicon" x2="0.86" y2="0.55">
<stop stop-color="{LINE}"/><stop offset=".4" stop-color="{INK}"/>
<stop offset="1" stop-color="{BORDER}"/></linearGradient></defs>
""" + """<style>
@media (prefers-reduced-motion: no-preference) {
  .signal {animation: transmit 11s linear infinite}
  @keyframes transmit {0% {stroke-dashoffset:80} 72%,100% {stroke-dashoffset:-530}}
}
</style>
"""
    for sign in (-1, 1):
        # The outer tracks fan out from the substrate to horizontal buses.
        fan = ""
        for i in range(7):
            x, y = 146 + i*9, 289 - i*4
            end = 236 + (i % 3)*12
            fan += path(f"M{x} {y}l{60-i*6} {27-i*3}H{end}", LINE, 1.4)
            fan += dot(end, y+27-i*3, 2, GREY)
        fan += path("M0 350L260 233M0 154L260 271", BORDER)
        fan += path("M172 80V286M132 40V310", LINE, 1, attrs='stroke-dasharray="4 5"')
        art += group(f"scale({sign} 1)", fan)

    pads, routes = "", ""
    for angle in range(0, 360, 90):
        edge, bus = "", ""
        for i in range(-8, 9):
            x = i*10
            edge += dot(x, 93, 2.4, GREY)
            edge += path(f"M{x} 87V74l{-i*2} -14V40", GREY, .8)
            bus += path(f"M{x} 93V72l{-i*3} -22V24", GREY, 1.2)
            bus += dot(x, 93, 1.8)
        pads += group(f"rotate({angle})", edge)
        routes += group(f"rotate({angle})", bus)
    art += layer(218, 248, 11, pads)
    for i in range(-6, 7):
        x = i*24
        y = round(256-abs(x)*.45, 1)
        art += path(f"M{x} {y}v49", GREY, .8, attrs='stroke-dasharray="2 5"')
        art += dot(x, y+49, 1.8)
    art += layer(178, 180, 7, routes)
    tiles = ""
    for i in range(6):
        for j in range(6):
            x, y = i*27-79, j*27-79
            fill = WHITE if (i, j) in [(1, 2), (2, 2), (2, 3), (3, 3)] else LINE
            tiles += path(f"M{x} {y}h23v23h-23Z", GREY, 1, fill)
            for a in (5, 9, 13, 17):
                tiles += path(f"M{x+4} {y+a}h15", GREY, 1.1)
    for angle in range(0, 360, 90):
        tiles += group(f"rotate({angle})", path("M-89 84H84V92H-89Z", GREY, 1, LINE))
    art += layer(150, 109, 13, tiles)
    track = "M-258 124H-198L-150 102L0 170V260L148 327H248"
    art += path(track, GREY, 1.2)
    art += path(track, WHITE, 4, attrs='class="signal" pathLength="500" stroke-dasharray="58 600" stroke-dashoffset="80"')
    for x, y in [(-258, 124), (0, 170), (0, 260), (248, 327)]:
        art += dot(x, y, 4, WHITE, BLACK)
    return art


def hero(phone):
    w, h = (PHONE, 452) if phone else (1200, 394)
    x = INSET if phone else 54
    body = group("translate(210 185) scale(.69)" if phone else "translate(906 4) scale(.98)", package())
    size = 40 if phone else 68
    for i, word in enumerate(NAME.split()):
        y = (58 + i*43) if phone else (113 + i*72)
        body += label(x, y, word, size, WHITE, 700, -size*.045)
    body += label(x, 146 if phone else 254, FIELDS, 20 if phone else 28, PALE, 400, -.3)
    body += label(x, 175 if phone else 303, LINE_ONE, 16 if phone else 22, GREY)
    save("hero-mobile" if phone else "hero", w, h, NAME + " — " + FIELDS, body)


if __name__ == "__main__":
    hero(False)
    hero(True)
    trace = path(f"M0 25H{WIDTH-4*PAD}l22 -12H{WIDTH-PAD}", GREY, 1.3)
    save("footer", WIDTH, 38, "Signal output", trace + dot(WIDTH-PAD, 13, 4))
