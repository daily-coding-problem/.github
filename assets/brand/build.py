"""Build the avatar, banner, repository covers, and overview from the local brand sources."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile
from xml.sax.saxutils import escape

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

ROOT = Path(__file__).resolve().parent
TOKENS = json.loads((ROOT / "tokens.json").read_text())
C = TOKENS["colors"]
CURSOR = "_"
WORDMARK_COLUMNS, WORDMARK_ROWS = 7, 6
RETAINED = [
    "fonts/GeistVF.woff", "fonts/OFL.txt", "source/hero.png", "source/prompt.txt", "icons/LICENSE.md",
    "icons/python.svg", "icons/typescript.svg", "icons/react.svg", "icons/postgresql.svg",
]


@lru_cache(maxsize=8)
def font_at(weight):
    return instantiateVariableFont(TTFont(ROOT / "fonts/LibreFranklin.ttf"), {"wght": weight})


def text_width(value, size, weight, tracking=0):
    font = font_at(weight)
    names = [font.getBestCmap()[ord(char)] for char in value]
    return sum(font["hmtx"][name][0] for name in names) * size / font["head"].unitsPerEm + tracking * (len(value) - 1)


def text(value, x, y, size, color=None, weight=500, tracking=0, centered=False, max_width=None):
    font = font_at(weight)
    width = text_width(value, size, weight, tracking)
    if max_width is not None and width > max_width:
        raise ValueError(f"Lettering exceeds its space: {value}")
    if centered:
        x -= width / 2
    glyphs = font.getGlyphSet()
    pen = SVGPathPen(glyphs, ntos=lambda number: f"{number:.2f}".rstrip("0").rstrip("."))
    scale = size / font["head"].unitsPerEm
    for char in value:
        name = font.getBestCmap()[ord(char)]
        glyphs[name].draw(TransformPen(pen, (scale, 0, 0, -scale, x, y)))
        x += font["hmtx"][name][0] * scale + tracking
    return f'<path fill="{color or C["ink"]}" d="{pen.getCommands()}"/>'


def rect(x, y, width, height, fill, stroke=0):
    outline = f' stroke="{C["ink"]}" stroke-width="{stroke:g}"' if stroke else ""
    return f'<rect x="{x:g}" y="{y:g}" width="{width:g}" height="{height:g}" fill="{fill}"{outline}/>'


def place(body, x, y, scale=1):
    return f'<g transform="translate({x:g} {y:g}) scale({scale:g})">{body}</g>'


def square(x, y, size, letter, number=""):
    is_cursor = letter == CURSOR
    body = rect(x, y, size, size, C["cursor"] if is_cursor else C["square"], max(2, round(size * .035)))
    if number:
        body += text(number, x + size * .09, y + size * .27, size * .2, weight=600)
    if is_cursor:
        return body + rect(x + size * .24, y + size * .7, size * .52, size * .1, C["square"])
    return body + text(letter, x + size / 2, y + size * .74, size * .66, weight=800, centered=True)


def wordmark(size):
    """CODING runs down through PROBLEM and DAILY; its last square waits for an answer."""
    letters = {(2, row): letter for row, letter in enumerate("CODIN" + CURSOR)}
    letters |= {(column, 1): letter for column, letter in enumerate("PROBLEM")}
    letters |= {(column, 3): letter for column, letter in enumerate("DAILY")}
    numbers = {(2, 0): "1", (0, 1): "2", (0, 3): "3"}
    return "".join(
        square(column * size, row * size, size, letter, numbers.get((column, row), ""))
        for (column, row), letter in sorted(letters.items(), key=lambda item: item[0][::-1])
    )


def avatar():
    size, inset = 394, 118
    body = rect(0, 0, 1024, 1024, C["paper"])
    for index, letter in enumerate("DCP" + CURSOR):
        body += square(inset + index % 2 * size, inset + index // 2 * size, size, letter)
    return body


def banner():
    body = rect(0, 0, 1280, 640, C["paper"])
    body += text("Daily Coding", 64, 244, 76, weight=800, tracking=-2.5, max_width=480)
    body += text("Problem", 64, 318, 76, weight=800, tracking=-2.5, max_width=480)
    for index, (position, clue) in enumerate(TOKENS["clues"]):
        baseline = 392 + index * 44
        body += text(position, 64, baseline, 25, weight=800)
        body += text(clue, 184, baseline, 25, weight=400, max_width=360)
    size = 90
    return body + place(wordmark(size), 1280 - 60 - WORDMARK_COLUMNS * size, (640 - WORDMARK_ROWS * size) / 2)


def cover(project):
    body = rect(2, 2, 796, 396, C[project["background"]], 4)
    body += text(project["name"], 40, 84, 52, weight=800, tracking=-.8, max_width=720)
    body += text(project["description"], 40, 134, 34, weight=500, max_width=720)
    entry = project["entry"][:-1] + CURSOR
    size = min(92, 712 / len(entry))
    return body + "".join(
        square(42 + index * size, 352 - size, size, letter, "" if index else "1") for index, letter in enumerate(entry)
    )


def overview():
    body = place(banner(), 0, 0, .85)
    body += rect(1088, 0, 512, 544, C["square"])
    body += place(avatar(), 1184, 64, 320 / 1024)
    for x, size in [(1184, 96), (1312, 48), (1392, 32), (1456, 20)]:
        body += place(avatar(), x, 496 - size, size / 1024)
    body += rect(0, 544, 533, 576, C["cursor"])
    for index, value in enumerate(["There’s always", "one square left", "to fill in."]):
        body += text(value, 48, 640 + index * 58, 52, C["square"], 800, -1.4, max_width=440)
    body += text("Libre Franklin, extra bold and regular", 48, 1072, 20, C["square"], max_width=440)
    body += rect(533, 544, 534, 576, C["square"])
    for index, (name, color) in enumerate(C.items()):
        y = 592 + index * 124
        body += rect(581, y, 96, 96, color, 3)
        body += text(name.capitalize(), 705, y + 44, 28, weight=800) + text(color, 705, y + 76, 22, weight=400)
    body += rect(1067, 544, 533, 576, C["paper"])
    for index, project in enumerate(TOKENS["covers"][:2]):
        body += place(cover(project), 1115, 592 + index * 248, .54)
    return body


def compositions():
    name = TOKENS["name"]
    yield "avatar", avatar, 1024, 1024, f"{name} avatar: D, C, P and one open square"
    yield "social-preview", banner, 1280, 640, f"{name}, as a crossword with one square left to fill in"
    yield "brand-overview", overview, 1600, 1120, f"{name} brand system: {TOKENS['promise']}"
    for project in TOKENS["covers"]:
        yield f"covers/{project['slug']}", lambda project=project: cover(project), 800, 400, f"{project['name']}: {project['description']}"


def render(destination, name, svg, width, height):
    target = destination / name
    target.parent.mkdir(parents=True, exist_ok=True)
    target.with_suffix(".svg").write_text(svg)
    rendered = subprocess.run(
        ["rsvg-convert", "--width", str(width), "--height", str(height)], input=svg.encode(), capture_output=True, check=True
    )
    target.with_suffix(".png").write_bytes(rendered.stdout)


def export(destination):
    jobs = []
    for name, compose, width, height, title in compositions():
        svg = (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title">'
            f'<title id="title">{escape(title)}</title>{compose()}</svg>\n'
        )
        jobs.append((destination, name, svg, width, height))
    with ThreadPoolExecutor(max_workers=4) as pool:
        list(pool.map(lambda job: render(*job), jobs))
    return [name + suffix for _, name, *_ in jobs for suffix in (".svg", ".png")]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.check:
        with tempfile.TemporaryDirectory() as temporary:
            for name in export(Path(temporary)):
                if (Path(temporary) / name).read_bytes() != (ROOT / name).read_bytes():
                    raise SystemExit(f"Stale export: {name}")
        print("Every export matches its sources.")
    else:
        assets = export(ROOT) + ["fonts/LibreFranklin.ttf", "fonts/LibreFranklin-OFL.txt", "tokens.json", *RETAINED]
        manifest = {name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest() for name in assets}
        (ROOT / "checksums.json").write_text(json.dumps(manifest, indent=2) + "\n")
