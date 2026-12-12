"""Reproduce GitHub's public contribution shades for the last 26 weeks including the current week."""
from datetime import date, timedelta
from html.parser import HTMLParser
from urllib.request import urlopen

from utils import BORDER, GREY, PALE, WHITE, USER, dot, label, save

URL = f"https://github.com/users/{USER}/contributions"
COLORS = [BORDER, GREY, GREY, PALE, WHITE]


def shade(x, y, level):
    cell = dot(x, y, 5.7, COLORS[level])
    return f'<g opacity=".58">{cell}</g>' if level == 1 else cell


class Calendar(HTMLParser):
    def __init__(self):
        super().__init__()
        self.days = {}

    def handle_starttag(self, tag, attrs):
        cell = dict(attrs)
        if tag == "td" and "data-date" in cell and "data-level" in cell:
            day = date.fromisoformat(cell["data-date"])
            level = int(cell["data-level"])
            if day in self.days or level not in range(len(COLORS)):
                raise ValueError("Unexpected GitHub calendar cell")
            self.days[day] = level


def render(html):
    calendar = Calendar()
    calendar.feed(html)
    last = max(calendar.days)
    if not 0 <= (date.today() - last).days <= 2:
        raise ValueError("Unexpected calendar date")
    # Align columns to Sunday and omit future cells in the current week.
    end = last
    start = last - timedelta(days=25*7 + (last.weekday()+1) % 7)
    body = label(12, 26, f"{start}  —  {end}", 15, PALE, mono=True)
    for i in range(len(COLORS)):
        body += shade(351 + i*16, 21, i)
    for offset in range((end-start).days + 1):
        level = calendar.days[start + timedelta(days=offset)]
        body += shade(16 + offset//7*16, 49 + offset%7*16, level)
    save("stats", 432, 162, f"Public contribution calendar, {start} to {end}", body)


if __name__ == "__main__":
    with urlopen(URL, timeout=20) as response:
        render(response.read().decode("utf-8"))
