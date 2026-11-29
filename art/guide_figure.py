#!/usr/bin/env python3
"""A research guide's figures: annotated real stills and labelled concept images.

One spec per guide, ``docs/research/media/<stem>/figures.json``, drives everything;
the figures are written next to it as ``<name>.png``. Pillow only. Every pixel of a
figure is one of the sixteen colours of one ``palette.json`` subset: sources are
snapped with no dithering and the annotations are drawn with no anti-aliasing.

    python3 art/guide_figure.py SPEC                         # render every figure
    python3 art/guide_figure.py SPEC --figure NAME           # render one
    python3 art/guide_figure.py SPEC --generate NAME         # call OpenRouter for one concept's
                                                             # source image (OPENROUTER_API_KEY)
    python3 art/guide_figure.py SPEC --check                 # render into a temporary directory and
                                                             # fail on anything --check measures

Two kinds of figure:

    still    A capture of the running editor. ``provenance`` is required (commit, host,
             project, map, tool, captured, sha256 of the source), because a still with no
             provenance is a claim nobody can check. The capture is cropped, reduced by an
             integer box filter, snapped to the subset, and carries up to six numbered
             boxes with a numbered key underneath. A box's number sits above it, or
             outside its right edge with ``"badge": "right"`` where the line above holds
             words the number would cover.
    concept  An image of an interface that does not exist yet, from an OpenRouter image
             model. ``--generate`` sends the spec's prompt and reference images and writes
             ``sources/<name>.raw.png`` with a record ``sources/<name>.json`` (model,
             prompt, parameters, reference sha256s, cost, date, output sha256). The render
             reduces it, snaps it to the subset and puts a band across the top reading
             CONCEPT, NOT THE EDITOR and the model's id, so nobody mistakes it for a still.

--check fails on: a colour outside the subset or more than sixteen; a figure over 4 MB
or wider than allowed; a still whose source does not match its recorded sha256; a
concept whose raw image, prompt, model, parameters or references changed since it was
generated; a colour in an SVG of the media directory outside the subset, or written
any way but ``#RRGGBB``; and a figure that differs from the committed one.

Drawing rules, from the research behind ``.omp/skills/dark-inc-research-guide``:
  - Cues that guide attention to the relevant part of a picture help a reader learn from it,
    so a still carries numbered boxes on the real capture rather than a drawing beside it.
    van Gog 2021, "The Signaling (or Cueing) Principle in Multimedia Learning",
    doi:10.1017/9781108894333.022.
  - The key sits under the picture, numbered like the boxes, instead of leaders across a busy
    interface: a leader drawn over controls strikes through the words the reader needs.
    That is a house choice, not a finding.
  - A concept image is labelled in the image itself, not only in its caption, because an
    image is shared and cropped without its caption.
"""

from __future__ import annotations

import argparse
import base64
import hashlib
import io
import json
import math
import os
import re
import sys
import tempfile
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

from PIL import Image, ImageChops

import diagrams
from fix_loop_figure import digit_badge, frame_box, grow, snap, text_height, text_width

MAX_COLOURS = 16
MAX_FIGURE_BYTES = 4 * 1024 * 1024
MAX_STILL_WIDTH_PX = 1600
MAX_CONCEPT_WIDTH_PX = 960
MAX_MARKS = 6
MAX_IMAGE_COLOURS = 1 << 24
STILL_PROVENANCE = ("commit", "host", "project", "map", "tool", "captured", "sha256")
CONCEPT_FIELDS = ("model", "prompt", "references", "parameters")

# ---- palette roles ---------------------------------------------------------------------------------
BLACK = "000000"
LIGHT_GREY = "AAAAAA"
YELLOW = "FFFF55"
MARK_COLOURS = ("55FFFF", "FF55FF", "FFFF55", "FF5555", "FFFFFF", "00AAAA")

# ---- layout, in figure pixels; the 5x7 font is 7 px tall at scale 1 --------------------------------
MARGIN_PX = 16
BOX_WIDTH_PX = 3
BOX_GAP_PX = 2
BADGE_PX = 30
BADGE_DIGIT_SCALE = 3
KEY_TOP_GAP_PX = 20
KEY_COLUMNS = 2
KEY_COLUMN_GAP_PX = 24
KEY_ROW_GAP_PX = 18
KEY_BADGE_PX = 30
KEY_LABEL_GAP_PX = 10
KEY_SCALE = 3
KEY_LINE_PITCH_PX = 28
BAND_PAD_PX = 12
BAND_SCALES = (3, 2)

# ---- OpenRouter ------------------------------------------------------------------------------------
IMAGES_URL = "https://openrouter.ai/api/v1/images"
KEY_ENV = "OPENROUTER_API_KEY"
DEFAULT_BUDGET_USD = 1.00
MAX_USD_PER_CALL = 0.50
REQUEST_TIMEOUT_S = 600
LEDGER = "ledger.jsonl"


def fail(message: str) -> None:
    raise SystemExit(message)


def sha256_of(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_spec(path: Path) -> dict:
    if not path.is_file():
        fail(f"no spec at {path}")
    spec = json.loads(path.read_text())
    subset = spec.get("subset")
    if subset is None:
        fail(f"{path}: name a palette subset in 'subset'")
    names = [figure.get("name") for figure in spec.get("figures", [])]
    if not names:
        fail(f"{path}: no figures")
    if len(set(names)) != len(names) or any(not isinstance(name, str) for name in names):
        fail(f"{path}: every figure needs a unique 'name'")
    return spec


def figure_by_name(spec: dict, name: str) -> dict:
    for figure in spec["figures"]:
        if figure["name"] == name:
            return figure
    fail(f"no figure named {name!r}")
    return {}


def open_rgb(path: Path) -> Image.Image:
    if not path.is_file():
        fail(f"missing source {path}")
    with Image.open(path) as image:
        return image.convert("RGB")


# ---- stills ----------------------------------------------------------------------------------------

def source_box_to_screen(rect: list[int], crop: list[int], reduce: int) -> tuple[int, int, int, int]:
    x0, y0, x1, y1 = rect
    cx, cy = crop[0], crop[1]
    return ((x0 - cx) // reduce, (y0 - cy) // reduce, -(-(x1 - cx) // reduce), -(-(y1 - cy) // reduce))


def key_entry_height(mark: dict) -> int:
    return KEY_BADGE_PX + KEY_LINE_PITCH_PX * len(mark.get("lines", []))


def figure_still(media: Path, figure: dict, colours: dict[str, tuple[int, int, int]], subset: str) -> Image.Image:
    name = figure["name"]
    provenance = figure.get("provenance") or {}
    missing = [field for field in STILL_PROVENANCE if not provenance.get(field)]
    if missing:
        fail(f"{name}: provenance lacks {', '.join(missing)}")
    source_path = media / figure["source"]
    capture = open_rgb(source_path)
    crop = figure.get("crop") or [0, 0, capture.width, capture.height]
    reduce = int(figure.get("reduce", 1))
    if reduce < 1:
        fail(f"{name}: reduce must be a positive integer")
    x0, y0, x1, y1 = crop
    if not (0 <= x0 < x1 <= capture.width and 0 <= y0 < y1 <= capture.height):
        fail(f"{name}: crop {crop} is outside the {capture.width}x{capture.height} capture")
    if (x1 - x0) % reduce or (y1 - y0) % reduce:
        fail(f"{name}: the crop's size must divide by reduce={reduce}")
    screen = snap(capture.crop(tuple(crop)).reduce(reduce), colours)
    marks = figure.get("marks", [])
    if len(marks) > MAX_MARKS:
        fail(f"{name}: {len(marks)} marks, at most {MAX_MARKS}")

    width = screen.width + 2 * MARGIN_PX
    if width > MAX_STILL_WIDTH_PX:
        fail(f"{name}: {width} px wide, at most {MAX_STILL_WIDTH_PX}; crop or reduce more")
    column_w = (screen.width - (KEY_COLUMNS - 1) * KEY_COLUMN_GAP_PX) // KEY_COLUMNS
    rows = [marks[i : i + KEY_COLUMNS] for i in range(0, len(marks), KEY_COLUMNS)]
    key_h = sum(max(key_entry_height(mark) for mark in row) for row in rows)
    key_h += KEY_ROW_GAP_PX * max(len(rows) - 1, 0)
    height = MARGIN_PX + screen.height + (KEY_TOP_GAP_PX + key_h if marks else 0) + MARGIN_PX

    canvas = diagrams.Canvas(width, height, colours, subset)
    canvas.image.paste(screen, (MARGIN_PX, MARGIN_PX))
    for index, mark in enumerate(marks):
        number = index + 1
        colour = mark.get("colour", MARK_COLOURS[index])
        box = source_box_to_screen(mark["rect"], crop, reduce)
        box = (box[0] + MARGIN_PX, box[1] + MARGIN_PX, box[2] + MARGIN_PX, box[3] + MARGIN_PX)
        outline = grow(box, BOX_GAP_PX + BOX_WIDTH_PX)
        frame_box(canvas, outline, colour, BOX_WIDTH_PX)
        side = mark.get("badge", "above")
        if side == "above":
            badge_x = min(max(outline[0], MARGIN_PX), MARGIN_PX + screen.width - BADGE_PX)
            badge_y = outline[1] - BADGE_PX
            if badge_y < MARGIN_PX:
                badge_y = outline[3]
        elif side == "right":
            badge_x, badge_y = outline[2], outline[1]
            if badge_x + BADGE_PX > MARGIN_PX + screen.width:
                fail(f"{name}: mark {number}'s number does not fit right of its box; use 'above'")
        else:
            fail(f"{name}: mark {number}'s badge is {side!r}; it is 'above' or 'right'")
        digit_badge(canvas, (badge_x, badge_y), BADGE_PX, number, colour, BADGE_DIGIT_SCALE)

    y = MARGIN_PX + screen.height + KEY_TOP_GAP_PX
    for row_index, row in enumerate(rows):
        for column, mark in enumerate(row):
            index = row_index * KEY_COLUMNS + column
            colour = mark.get("colour", MARK_COLOURS[index])
            x = MARGIN_PX + column * (column_w + KEY_COLUMN_GAP_PX)
            label = mark["name"]
            need = KEY_BADGE_PX + KEY_LABEL_GAP_PX + text_width(label, KEY_SCALE)
            longest = max([need] + [text_width(line, KEY_SCALE) for line in mark.get("lines", [])])
            if longest > column_w:
                fail(f"{name}: key entry {index + 1} is {longest} px wide, the column is {column_w}; shorten it")
            digit_badge(canvas, (x, y), KEY_BADGE_PX, index + 1, colour, BADGE_DIGIT_SCALE)
            canvas.text((x + KEY_BADGE_PX + KEY_LABEL_GAP_PX, y + (KEY_BADGE_PX - text_height(KEY_SCALE)) // 2),
                        label, colour, scale=KEY_SCALE)
            line_y = y + KEY_BADGE_PX + (KEY_LINE_PITCH_PX - text_height(KEY_SCALE)) // 2
            for line in mark.get("lines", []):
                canvas.text((x, line_y), line, LIGHT_GREY, scale=KEY_SCALE)
                line_y += KEY_LINE_PITCH_PX
        y += max(key_entry_height(mark) for mark in row) + KEY_ROW_GAP_PX
    return canvas.image


def still_problems(media: Path, figure: dict) -> list[str]:
    recorded = (figure.get("provenance") or {}).get("sha256")
    source = media / figure["source"]
    if source.is_file() and recorded and sha256_of(source) != recorded:
        return [f"{figure['name']}: {figure['source']} does not match its recorded sha256"]
    return []


# ---- concepts --------------------------------------------------------------------------------------

def raw_path(media: Path, name: str) -> Path:
    return media / "sources" / f"{name}.raw.png"


def record_path(media: Path, name: str) -> Path:
    return media / "sources" / f"{name}.json"


def band_text(model: str) -> str:
    return f"CONCEPT, NOT THE EDITOR: {model}".upper()


def figure_concept(media: Path, figure: dict, colours: dict[str, tuple[int, int, int]], subset: str) -> Image.Image:
    name = figure["name"]
    raw = open_rgb(raw_path(media, name))
    reduce = math.ceil(raw.width / MAX_CONCEPT_WIDTH_PX)
    trimmed = raw.crop((0, 0, raw.width - raw.width % reduce, raw.height - raw.height % reduce))
    picture = snap(trimmed.reduce(reduce), colours)
    message = band_text(figure["model"])
    scale = next((s for s in BAND_SCALES if text_width(message, s) + 2 * BAND_PAD_PX <= picture.width), None)
    if scale is None:
        fail(f"{name}: the band {message!r} does not fit {picture.width} px")
    band_h = text_height(scale) + 2 * BAND_PAD_PX
    canvas = diagrams.Canvas(picture.width, band_h + picture.height, colours, subset)
    canvas.text((BAND_PAD_PX, BAND_PAD_PX), message, YELLOW, scale=scale)
    canvas.image.paste(picture, (0, band_h))
    return canvas.image


def concept_request_fields(figure: dict) -> dict:
    missing = [field for field in CONCEPT_FIELDS if field not in figure]
    if missing:
        fail(f"{figure['name']}: a concept needs {', '.join(missing)}")
    return {field: figure[field] for field in CONCEPT_FIELDS}


def concept_problems(media: Path, figure: dict) -> list[str]:
    name = figure["name"]
    record_file = record_path(media, name)
    if not record_file.is_file():
        return [f"{name}: no generation record {record_file.relative_to(media)}; run --generate {name}"]
    record = json.loads(record_file.read_text())
    problems = []
    for field, value in concept_request_fields(figure).items():
        if field == "references":
            continue
        if record.get(field) != value:
            problems.append(f"{name}: the spec's {field} is not the one the image was generated from")
    recorded_refs = {ref["path"]: ref["sha256"] for ref in record.get("references", [])}
    if sorted(recorded_refs) != sorted(figure["references"]):
        problems.append(f"{name}: the spec's references are not the ones the image was generated from")
    for path, digest in recorded_refs.items():
        reference = media / path
        if not reference.is_file() or sha256_of(reference) != digest:
            problems.append(f"{name}: reference {path} changed since generation")
    raw = raw_path(media, name)
    if not raw.is_file() or sha256_of(raw) != record.get("output_sha256"):
        problems.append(f"{name}: {raw.relative_to(media)} is not the image the record describes")
    return problems


def spent_usd(media: Path) -> float:
    ledger = media / "sources" / LEDGER
    if not ledger.is_file():
        return 0.0
    return sum(json.loads(line)["cost_usd"] for line in ledger.read_text().splitlines() if line.strip())


def data_url(path: Path) -> str:
    return "data:image/png;base64," + base64.b64encode(path.read_bytes()).decode("ascii")


def palette_sentence(colours: dict[str, tuple[int, int, int]]) -> str:
    listed = ", ".join(f"#{digits}" for digits in colours)
    return (" Draw in flat colours from this sixteen-colour palette only, with no gradients and no"
            f" dithering: {listed}.")


def generate(media: Path, figure: dict, colours: dict[str, tuple[int, int, int]], budget_usd: float) -> None:
    name = figure["name"]
    if figure.get("kind") != "concept":
        fail(f"{name} is not a concept")
    fields = concept_request_fields(figure)
    key = os.environ.get(KEY_ENV)
    if not key:
        fail(f"set {KEY_ENV}; the key is read from the environment and from nowhere else")
    spent = spent_usd(media)
    if spent + MAX_USD_PER_CALL > budget_usd:
        fail(f"spent ${spent:.3f} of ${budget_usd:.2f}; one more call may cost up to ${MAX_USD_PER_CALL:.2f}."
             " Raise --budget-usd only with the owner's say-so.")
    references = []
    for path in fields["references"]:
        reference = media / path
        if not reference.is_file():
            fail(f"{name}: missing reference {path}")
        references.append({"path": path, "sha256": sha256_of(reference)})
    sent_prompt = fields["prompt"] + palette_sentence(colours)
    body = {
        "model": fields["model"],
        "prompt": sent_prompt,
        "n": 1,
        **fields["parameters"],
        "input_references": [
            {"type": "image_url", "image_url": {"url": data_url(media / ref["path"])}} for ref in references
        ],
    }
    request = urllib.request.Request(
        IMAGES_URL,
        data=json.dumps(body).encode(),
        headers={
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json",
            "HTTP-Referer": "https://github.com/dark-incorporated/.github",
            "X-Title": "dark-inc guide_figure",
        },
    )
    try:
        with urllib.request.urlopen(request, timeout=REQUEST_TIMEOUT_S) as response:
            answer = json.load(response)
    except urllib.error.HTTPError as error:
        fail(f"{name}: OpenRouter answered {error.code}: {error.read().decode(errors='replace')[:600]}")
    images = answer.get("data") or []
    if len(images) != 1:
        fail(f"{name}: expected one image, got {len(images)}: {json.dumps(answer)[:600]}")
    item = images[0]
    if item.get("b64_json"):
        payload = base64.b64decode(item["b64_json"])
    elif item.get("url"):
        with urllib.request.urlopen(item["url"], timeout=REQUEST_TIMEOUT_S) as response:
            payload = response.read()
    else:
        fail(f"{name}: the answer has no image: {json.dumps(item)[:600]}")
    cost = float((answer.get("usage") or {}).get("cost", 0.0))
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    sources = media / "sources"
    sources.mkdir(parents=True, exist_ok=True)
    with (sources / LEDGER).open("a") as ledger:
        ledger.write(json.dumps({"name": name, "model": fields["model"], "cost_usd": cost, "generated": now}) + "\n")
    with Image.open(io.BytesIO(payload)) as image:
        image.convert("RGB").save(raw_path(media, name))
    record = {
        "model": fields["model"],
        "prompt": fields["prompt"],
        "sent_prompt": sent_prompt,
        "parameters": fields["parameters"],
        "references": references,
        "cost_usd": cost,
        "generated": now,
        "output_sha256": sha256_of(raw_path(media, name)),
    }
    record_path(media, name).write_text(json.dumps(record, indent=2) + "\n")
    print(f"{raw_path(media, name)}: ${cost:.4f}, ${spent + cost:.4f} spent on this guide")
    if cost > MAX_USD_PER_CALL:
        fail(f"{name}: one call cost ${cost:.4f}, over the ${MAX_USD_PER_CALL:.2f} bound; lower the resolution")


# ---- checks ----------------------------------------------------------------------------------------

def palette_problems(label: str, image: Image.Image, colours: dict[str, tuple[int, int, int]], subset: str) -> list[str]:
    used = {colour for _, colour in image.convert("RGB").getcolors(maxcolors=MAX_IMAGE_COLOURS) or []}
    problems = []
    if len(used) > MAX_COLOURS:
        problems.append(f"{label}: {len(used)} colours, at most {MAX_COLOURS}")
    for colour in sorted(used - set(colours.values())):
        problems.append(f"{label}: colour {colour} is not in the {subset} subset")
    return problems


SVG_COLOUR = re.compile(r"(?:fill|stroke|stop-color|color|flood-color)\s*[:=]\s*[\"']?\s*([^\"';\s)>]+)")
SVG_HEX = re.compile(r"#[0-9A-Fa-f]{6}")
SVG_ALLOWED_WORDS = {"none", "transparent", "inherit"}


def svg_problems(media: Path, colours: dict[str, tuple[int, int, int]], subset: str) -> list[str]:
    allowed = {f"#{digits}" for digits in colours}
    problems = []
    for svg in sorted(media.glob("*.svg")):
        text = svg.read_text()
        if re.search(r"\b(?:rgba?|hsla?)\(", text):
            problems.append(f"{svg.name}: write colours as #RRGGBB, not rgb() or hsl()")
        for value in SVG_COLOUR.findall(text):
            if value.startswith("url(") or value in SVG_ALLOWED_WORDS:
                continue
            if not SVG_HEX.fullmatch(value):
                problems.append(f"{svg.name}: colour {value!r} is not #RRGGBB")
            elif value.upper() not in allowed:
                problems.append(f"{svg.name}: colour {value} is not in the {subset} subset")
    return problems


def render(media: Path, figure: dict, colours: dict[str, tuple[int, int, int]], subset: str) -> Image.Image:
    kind = figure.get("kind")
    if kind == "still":
        return figure_still(media, figure, colours, subset)
    if kind == "concept":
        return figure_concept(media, figure, colours, subset)
    fail(f"{figure['name']}: kind must be 'still' or 'concept', not {kind!r}")
    return Image.new("RGB", (1, 1))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("spec", help="docs/research/media/<stem>/figures.json")
    parser.add_argument("--figure", help="one figure by name; default all")
    parser.add_argument("--generate", metavar="NAME", help="call OpenRouter for one concept's source image")
    parser.add_argument("--budget-usd", type=float, default=DEFAULT_BUDGET_USD,
                        help=f"what this guide may spend on concepts in total; default {DEFAULT_BUDGET_USD:.2f}")
    parser.add_argument("--check", action="store_true", help="measure the figures instead of trusting them")
    args = parser.parse_args(argv)

    spec_path = Path(args.spec).resolve()
    media = spec_path.parent
    spec = load_spec(spec_path)
    subset = spec["subset"]
    colours = diagrams.load_subset(subset)
    if len(colours) > MAX_COLOURS:
        fail(f"subset {subset} has {len(colours)} colours, at most {MAX_COLOURS}")

    if args.generate:
        generate(media, figure_by_name(spec, args.generate), colours, args.budget_usd)
        return 0

    figures = [figure_by_name(spec, args.figure)] if args.figure else spec["figures"]
    temporary = tempfile.TemporaryDirectory() if args.check else None
    out_dir = Path(temporary.name) if temporary else media
    problems: list[str] = svg_problems(media, colours, subset) if args.check else []
    for figure in figures:
        name = figure["name"]
        if args.check:
            problems += still_problems(media, figure) if figure.get("kind") == "still" else concept_problems(media, figure)
        image = render(media, figure, colours, subset)
        out = out_dir / f"{name}.png"
        image.save(out)
        size = out.stat().st_size
        used = len(image.getcolors(maxcolors=MAX_IMAGE_COLOURS) or [])
        print(f"{name}.png: {image.width}x{image.height}, {used} colours, {size} bytes")
        problems += palette_problems(f"{name}.png", image, colours, subset)
        if size > MAX_FIGURE_BYTES:
            problems.append(f"{name}.png: {size} bytes, at most {MAX_FIGURE_BYTES}")
        if args.check:
            committed = media / f"{name}.png"
            if not committed.is_file():
                problems.append(f"{name}.png: not committed next to the spec")
            else:
                other = open_rgb(committed)
                if other.size != image.size or ImageChops.difference(other, image.convert("RGB")).getbbox():
                    problems.append(f"{name}.png: differs from the committed figure; rerun without --check")
    for problem in problems:
        print(problem, file=sys.stderr)
    if temporary is not None:
        temporary.cleanup()
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
