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
    Project("geoguard", "GeoGuard_Harness", "GeoGuard",
            "Whose left, the camera’s or the robot’s?",
            "Validate a model’s request before it becomes a robot command.",
            "Go / Robotics"),
    Project("noise", "Noise-characterization-of-generative-engines", "Noise Characterization",
            "Ask twice. Do the citations change?",
            "Track answer and citation drift on a fixed fictional corpus.",
            "Python / Evaluation"),
    Project("tether", "Tether.AI", "Tether.AI",
            "Close the app. Keep the conversation.",
            "Chat with local models via Ollama. SQLite saves each thread.",
            "Go / Svelte / SQLite"),
    Project("route-reasoning", "Route-Reasoning", "Route Reasoning",
            "Does this task need a second opinion?",
            "Pick a reasoning strategy for the task and an optional reviewer.",
            "Agent Skills"),
    Project("glovexr", "XR_HW_Diagnostic_Toolkit", "GloveXR Diagnostics",
            "Can two clocks agree on a gesture?",
            "Estimate clock drift with simulated device timestamps.",
            "Python / USB / MCAP"),
]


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
    return drawing + dot(125, 91)


def waves():
    drawing = "".join(path(f"M{x} 14V148", BORDER) for x in range(5, 250, 20))
    for n in range(-3, 4):
        points = []
        for x in range(251):
            t = (x/250)**1.7
            y = 80 + (22+26*t)*sin(x/14 + n*t) + 6*sin(x/6) + n*5*t
            points.append(f"{x},{y:.1f}")
        drawing += path("M"+" ".join(points), WHITE if n == 0 else GREY, 1.6 if n == 0 else .9)
    return drawing


def tether():
    drawing = ""
    for x in [58, 192]:
        for r in [52, 43, 34]:
            drawing += dot(x, 80, r, "none", GREY if r == 43 else LINE)
        drawing += dot(x, 80, 6)
    for i in range(-4, 5):
        drawing += path(f"M58 80C98 {80+i*32} 152 {80-i*32} 192 80", PALE, 1.4)
    return drawing


def graph():
    drawing = ""
    for y in [24, 80, 136]:
        color = WHITE if y == 24 else GREY
        drawing += path(f"M10 80H32L82 {y}H168L218 80H240", color, 2 if y == 24 else 1)
        for x in (82, 168):
            drawing += dot(x, y, 6, INK, GREY)
    return drawing + dot(10, 80, 5) + dot(240, 80, 5)


def clocks():
    drawing = ""
    for i in range(6):
        x = 5 + i*39
        drawing += path(f"M{x} 20V140", LINE, 1, attrs='stroke-dasharray="3 4"')
        drawing += path(f"M{x} 65v-36h18v36h21", WHITE, 2)
        drawing += path(f"M{x+i*3} 131v-36h18v36h24", GREY, 2)
        drawing += path(f"M{x} 65l{i*3} 30", GREY)
    return drawing


DRAW = {"geoguard": coordinates, "noise": waves, "route-reasoning": graph,
        "tether": tether, "glovexr": clocks}


def card(index, p, phone):
    w, h = (PHONE, 252) if phone else (WIDTH, 206)
    x = INSET if phone else PAD
    body = path(f"M1 1H{w-1}V{h-1}H1Z", BORDER, 2, INK)
    body += label(x, 34 if phone else 41, f"{index:02}  /  {p.tools}", 15 if phone else 17, GREY, mono=True)
    body += label(x, 78 if phone else 90, p.title, 30 if phone else 39, WHITE, 700, -1.2)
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
