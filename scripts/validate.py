"""Offline checks shared by local builds and Actions."""
import re
from xml.etree import ElementTree

from build_cards import PROJECTS
from utils import BLACK, BORDER, GREY, INK, LINE, OUT, PALE, PANEL, ROOT, USER, WHITE

PALETTE = {BLACK, BORDER, GREY, INK, LINE, PALE, PANEL, WHITE}


def validate():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    if re.search(r"^(<<<<<<<|=======|>>>>>>>)", readme, re.MULTILINE):
        raise ValueError("Unresolved README conflict")
    for project in PROJECTS:
        link = f"https://github.com/{USER}/{project.repo}"
        card = readme.split(f'<a href="{link}">', 1)[-1].split("</a>", 1)[0]
        if (readme.count(f'href="{link}"') != 1 or
                any(f'generated/project-{project.key}{suffix}.svg"' not in card
                    for suffix in ("", "-mobile")) or
                any(s not in card for s in (project.title, project.hook, project.detail))):
            raise ValueError(f"Check project link and alt text for {project.key}")

    refs = re.findall(r'(?:src|srcset)="([^"]+)"', readme)
    files = {f"generated/{file.name}" for file in OUT.glob("*.svg")}
    if files != set(refs):
        raise ValueError(f"Unexpected or missing assets: {files ^ set(refs)}")
    for ref in refs:
        xml = (ROOT / ref).read_text(encoding="utf-8")
        svg = ElementTree.fromstring(xml)
        if svg.tag != "{http://www.w3.org/2000/svg}svg" or not svg.get("viewBox"):
            raise ValueError(f"Invalid SVG root in {ref}")
        if set(re.findall(r"#[a-fA-F0-9]{6}", xml)) - PALETTE:
            raise ValueError(f"Unexpected color in {ref}")
        if re.search(r"<(?:script|foreignObject|image)\b|@import|\bhref=", xml):
            raise ValueError(f"Unexpected embedded content in {ref}")
    print(f"Validated {len(files)} SVGs and {len(PROJECTS)} project links")


if __name__ == "__main__":
    validate()
