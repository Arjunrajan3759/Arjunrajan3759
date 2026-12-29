"""Render individual project plates in wide and phone compositions."""
from math import sin
from textwrap import wrap
from typing import NamedTuple

from utils import (BORDER, GREY, INK, LINE, PALE, WHITE, WIDTH, PAD,
                   PHONE, INSET, dot, group, label, path, save)


class Project(NamedTuple):
    key: str
    repo: str
    title: str
    hook: str
    detail: str
    tools: str


PROJECTS = [
    Project("tether", "Tether.AI", "Tether.AI",
            "Close the app. Keep the conversation.",
            "Chat with local models via Ollama. SQLite saves each thread.",
            "Go / Svelte / SQLite"),
    Project("route-reasoning", "Route-Reasoning", "Route Reasoning",
            "Does this task need a second opinion?",
            "Pick a reasoning strategy for the task and an optional reviewer.",
            "Agent Skills"),
    Project("gemma-cli", "GEMMA-CLI", "GEMMA-CLI",
            "Can a terminal review its own code?",
            "Gemma plans tasks, writes code and retries after test feedback.",
            "Python / Gemma / NVIDIA NIM"),
    Project("motor-driver", "ROS-compatible-motor-controller", "ROS-Compatible Motor Driver",
            "How does a wheel hold its speed?",
            "A PCB design for PWM motor control with encoder feedback.",
            "micro-ROS / PCB Design / PID"),
    Project("noise", "Noise-characterization-of-generative-engines", "Noise Characterization",
            "Ask twice. Do the citations change?",
            "Track answer and citation drift on a fixed fictional corpus.",
            "Python / Evaluation"),
    Project("geoguard", "GeoGuard_Harness", "GeoGuard",
            "Whose left, the camera’s or the robot’s?",
            "Validate a model’s request before it becomes a robot command.",
            "Go / Robotics"),
    Project("glovexr", "XR_HW_Diagnostic_Toolkit", "GloveXR Diagnostics",
            "Can two clocks agree on a gesture?",
            "Estimate clock drift with simulated device timestamps.",
            "Python / USB / MCAP"),
    Project("sdn", "SDN-enabled-Network-Traffic-Management", "SDN Traffic Management",
            "What if the shortest path slows down?",
            "Emulate three switches and reroute traffic around congestion.",
            "Mininet / OpenFlow / Python"),
    Project("iot-noise", "IoT-Based-Noise-Level-Monitoring-System", "IoT-Based Noise Monitoring",
            "What can a machine’s sound reveal?",
            "A dashboard uses a 256-point FFT to analyze ESP32 audio.",
            "ESP32 / FFT / DSP"),
]


def signal(route):
    return """<style>
@media (prefers-reduced-motion: no-preference) {
  .signal {animation: transmit 5s linear infinite}
  @keyframes transmit {0% {stroke-dashoffset:60} 80%,100% {stroke-dashoffset:-510}}
}
</style>
""" + path(route, WHITE, 4, attrs='class="signal" pathLength="500" '
           'stroke-linecap="round" stroke-dasharray="50 600" stroke-dashoffset="60"')


def coordinates():
    drawing = ""
    for i in range(-3, 4):
        drawing += path(f"M{125+20*i} {91+8*i}l-60 24m60 -24l60 -24"
                        f"M{125-20*i} {91+8*i}l60 24m-60 -24l-60 -24", BORDER)
    drawing += path("M125 12V91L238 136M125 91L12 136", GREY, 1.4)
    drawing += path("M65 61l60 -24 60 24 -60 24Z M65 61v53l60 24 60 -24V61M125 85v53",
                    PALE, 1.6)
    drawing += path("M125 91L185 61V114L125 91", GREY, 1, attrs='stroke-dasharray="4 3"')
    drawing += path("M125 91L185 61m-13 -1l13 1 -7 11", WHITE, 2.5)
    return drawing + dot(125, 91) + signal("M125 12V91L185 61V114L125 91")


def waves():
    drawing = "".join(path(f"M{x} 14V148", BORDER) for x in range(5, 250, 20))
    for n in range(-3, 4):
        points = []
        for x in range(251):
            t = (x/250)**1.7
            y = 80 + (22+26*t)*sin(x/14 + n*t) + 6*sin(x/6) + n*5*t
            points.append(f"{x},{y:.1f}")
        drawing += path("M"+" ".join(points), WHITE if n == 0 else GREY, 1.6 if n == 0 else .9)
        if n == 0:
            drawing += signal("M" + " ".join(points))
    return drawing


def tether():
    drawing = ""
    for x in [58, 192]:
        for r in [52, 43, 34]:
            drawing += dot(x, 80, r, "none", GREY if r == 43 else LINE)
        drawing += dot(x, 80, 6)
    for i in range(-4, 5):
        drawing += path(f"M58 80C98 {80+i*32} 152 {80-i*32} 192 80", PALE, 1.4)
    return drawing + signal("M58 80C98 176 152 -16 192 80C152 176 98 -16 58 80")


def graph():
    drawing = ""
    for y in [24, 80, 136]:
        color = WHITE if y == 24 else GREY
        drawing += path(f"M10 80H32L82 {y}H168L218 80H240", color, 2 if y == 24 else 1)
        for x in (82, 168):
            drawing += dot(x, y, 6, INK, GREY)
    return drawing + dot(10, 80, 5) + dot(240, 80, 5) + signal("M10 80H32L82 24H168L218 80H240")


def clocks():
    drawing = ""
    for i in range(6):
        x = 5 + i*39
        drawing += path(f"M{x} 20V140", LINE, 1, attrs='stroke-dasharray="3 4"')
        drawing += path(f"M{x} 65v-36h18v36h21", WHITE, 2)
        drawing += path(f"M{x+i*3} 131v-36h18v36h24", GREY, 2)
        drawing += path(f"M{x} 65l{i*3} 30", GREY)
    return drawing + signal("M5 65" + "v-36h18v36h21"*6)


def pipeline():
    # A terminal feeds four stages, with a return path from review to writing.
    drawing = path("M12 18H146V96H12Z M12 36H146", GREY, 1.4)
    for x in (21, 29, 37):
        drawing += dot(x, 27, 1.7, GREY)
    drawing += path("M26 51l7 6 -7 6M41 57h33M51 69h51M51 81h20", WHITE, 2)
    drawing += path("M79 76h5v10h-5Z", WHITE, 1, WHITE)
    drawing += path("M146 57H228V121H33V96", GREY, 1.6)
    drawing += path("M63 121v23H209v-23", GREY, 1.4)
    drawing += path("M203 139l6 -7 6 7", WHITE, 2)
    for x in (63, 112, 160, 209):
        drawing += dot(x, 121, 8, INK, PALE)
    return drawing + dot(209, 121, 4) + dot(63, 121, 4) + signal("M146 57H228V121H33V96")


def motor():
    # PWM runs to the rotor above the board. Encoder ticks return below.
    drawing = path("M76 53V25h14v-12h9v12h14v-12h9v12h14v-12h9v12h49v17",
                   PALE, 1.6)
    drawing += path("M194 115v25H74v-24m-5 7 5 -7 5 7", GREY, 1.6)
    drawing += path("M9 78l65 -31 65 31v7l-65 31 -65 -31Z M9 78l65 31 65 -31M74 109v7",
                    PALE, 1.5, INK)
    for i in range(-2, 3):
        drawing += path(f"M{74+i*8} 78l-26 -13m26 13 26 13", GREY)
        drawing += path(f"M{74+i*8} 78l26 -13m-26 13 -26 13", GREY)
    drawing += path("M44 75l30 -14 30 14v6L74 95 44 81Z M44 75l30 14 30 -14",
                    PALE, 1.4, INK)
    drawing += path("M139 78H157", WHITE, 2)
    for r in (37, 28, 10):
        drawing += dot(194, 78, r, "none", PALE)
    for angle in range(0, 360, 15):
        drawing += group(f"rotate({angle} 194 78)", path("M194 41v5", GREY, 1.5))
    return drawing + dot(194, 78, 4) + dot(194, 140) + signal(
        "M76 53V25h14v-12h9v12h14v-12h9v12h14v-12h9v12h49v16A37 37 0 0 1 194 115V140H74V116")


def network():
    # Default Mininet topology: h1—s1—s2—h2, with s3 on the bypass.
    drawing = path("M19 53H231", WHITE, 2)
    drawing += path("M62 53L125 119 188 53", GREY, 1.5)
    for x in (19, 231):
        drawing += path(f"M{x-14} 42h28v22h-28ZM{x} 64v6m-9 0h18", GREY, 1.5, INK)
    for x, y in ((62, 53), (188, 53), (125, 119)):
        drawing += path(f"M{x-17} {y-12}h34v24h-34Z", PALE, 1.5, INK)
        drawing += path(f"M{x-10} {y-4}h20l-4 -4M{x+10} {y+4}h-20l4 4", PALE, 1.5)
    for x in (103, 119, 135):
        drawing += path(f"M{x} 50h8v6h-8Z", WHITE, 1, WHITE)
    return drawing + dot(94, 86, 3, INK, GREY) + dot(156, 86, 3, INK, GREY) + signal(
        "M19 53H62L125 119 188 53H231")


def spectrum():
    drawing = "".join(path(f"M4 {y}H246", BORDER) for y in range(30, 141, 25))
    for x in range(10, 101, 15):
        drawing += path(f"M{x} 20V136", BORDER)
    samples = []
    for x in range(106):
        envelope = sin(x/33.4)**2
        y = 80 + envelope * (33*sin(x*.48) + 16*sin(x*1.35))
        samples.append(f"{x},{y:.1f}")
    drawing += path("M" + " ".join(samples), WHITE, 1.7)
    drawing += path("M109 80h18l-6 -6m6 6 -6 6", GREY, 1.6)
    for x in (141, 193):
        drawing += path(f"M{x} 18V135", GREY, 1, attrs='stroke-dasharray="3 5"')
    for i in range(28):
        peak = max(height / (1 + (i-center)**2)
                   for center, height in ((1, 36), (6, 100), (12, 58), (18, 79), (24, 28)))
        height = round(peak + 6 + 7*sin(i*1.4)**2)
        drawing += path(f"M{135+i*4} 130v-{height}", WHITE if height > 40 else GREY, 2)
    return drawing + signal("M" + " ".join(samples) + "L109 80H127")


DRAW = {"gemma-cli": pipeline, "motor-driver": motor, "sdn": network, "iot-noise": spectrum,
        "geoguard": coordinates, "noise": waves, "route-reasoning": graph,
        "tether": tether, "glovexr": clocks}


def card(index, p, phone):
    w, h = (PHONE, 252) if phone else (WIDTH, 206)
    x = INSET if phone else PAD
    body = path(f"M1 1H{w-1}V{h-1}H1Z", BORDER, 2, INK)
    body += label(x, 34 if phone else 41, f"{index:02}  /  {p.tools}", 15 if phone else 17, GREY, mono=True)
    title = label(x, 78 if phone else 90, p.title, 30 if phone else 39, WHITE, 700, -1.2)
    if phone and p.key in {"motor-driver", "iot-noise"}:
        # Keep long titles inside the original insets across fallback fonts.
        fit = f'textLength="{w-2*x}" lengthAdjust="spacingAndGlyphs"'
        title = title.replace("<text ", f"<text {fit} ")
    body += title
    body += label(x, 116 if phone else 135, p.hook, 18 if phone else 24, PALE, 400, -.25)
    if phone:
        for i, line in enumerate(wrap(p.detail, 24)):
            body += label(x, 153+i*24, line, 18, GREY)
    else:
        body += label(x, 170, p.detail, 19, GREY)
    body += group("translate(270 140) scale(.51)" if phone else "translate(651 23)", DRAW[p.key]())
    body += path(f"M{w-44} 42l16 -16m-15 0h15v15", PALE, 2)
    save("project-" + p.key + ("-mobile" if phone else ""), w, h,
         p.title + " — " + p.hook, body)


if __name__ == "__main__":
    for index, project in enumerate(PROJECTS, 1):
        card(index, project, False)
        card(index, project, True)
