#!/usr/bin/env python3
"""Shared diagrams for The Weekly Weights, drawn from the visuals role's specs.

Spec: visuals/<Sunday date>/<slug>.md, 'key: value' lines.
  title:   on-screen title, under 40 characters (used by clips as the big title).
  tag:     small label above the title, e.g. "AI concept in 60 seconds".
  caption: one plain sentence under the diagram in print.
  type:    flow (default) or compare.
  steps:   flow only. 2 to 4 boxes, ' | ' between them, top to bottom with arrows.
  left:    compare only. Left column heading.     right: right column heading.
  rows:    compare only. 2 to 4 rows, ' | ' between rows, ' ; ' between left and right cell.
Each box (flow) or row (compare) is one "item": clips reveal items one at a time.

Two themes from the same spec:
  screen  navy and amber, drawn live into the 1080x1920 clip frames by build_clips.py.
  print   pure black on white, thick lines, large type, for the e-ink reader. PNGs go to
          visuals/<date>/print/<slug>.png and build_feed.py embeds them where an edition has
          a line '[visual: <slug>]'.

Usage: visuals.py SITE   (renders every print PNG that is missing or older than its spec)
"""
import pathlib, sys

FONT_DIR = pathlib.Path("/usr/share/fonts/opentype/inter")
THEMES = {
    # box fill, box edge, text, dim edge (unrevealed), arrow, background, heading text
    "screen": dict(fill="#2b3a5c", edge="#fca311", ink="#ffffff", dim="#2b3a5c", bg="#14213d", head="#fca311",
                   width=5, font=44, radius=28),
    "print": dict(fill="#ffffff", edge="#000000", ink="#000000", dim="#ffffff", bg="#ffffff", head="#000000",
                  width=6, font=46, radius=22),
}


def font(weight, size):
    from PIL import ImageFont
    for p in (FONT_DIR / f"Inter-{weight}.otf", f"DejaVuSans{'-Bold' if weight != 'Regular' else ''}.ttf"):
        try:
            return ImageFont.truetype(str(p), size)
        except OSError:
            pass
    return ImageFont.load_default()


def parse(path):
    m = {}
    for line in pathlib.Path(path).read_text().splitlines():
        if ":" in line:
            k, v = line.split(":", 1); m[k.strip()] = v.strip()
    m["type"] = m.get("type", "flow")
    m["steps"] = [s.strip() for s in m.get("steps", "").split("|") if s.strip()]
    m["rows"] = [[c.strip() for c in r.split(";")] + [""] for r in m.get("rows", "").split("|") if r.strip()]
    m["items"] = len(m["rows"]) if m["type"] == "compare" else len(m["steps"])
    return m


def wrap(d, text, f, width):
    lines, cur = [], ""
    for w in text.split():
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=f) <= width or not cur: cur = trial
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines


def _text(d, cx, y, h, text, f, width, ink, lh):
    lines = wrap(d, text, f, width)[:3]
    ty = y + (h - lh * len(lines)) // 2
    for ln in lines:
        d.text((cx, ty), ln, font=f, fill=ink, anchor="mt"); ty += lh


def draw(d, m, box, theme="screen", shown=None):
    """Draw the diagram of spec m into rectangle box=(x, y, w, h) on ImageDraw d."""
    t = THEMES[theme]
    shown = m["items"] if shown is None else shown
    x, y, w, h = box
    f = font("SemiBold", t["font"]); lh = int(t["font"] * 1.2)
    if m["type"] == "compare":
        rows = m["rows"]; n = len(rows)
        gap, head_h = 24, 90
        row_h = min(170, (h - head_h - gap * n) // max(n, 1))
        colw = (w - gap) // 2
        hf = font("ExtraBold", t["font"] + 4)
        for c, label in enumerate((m.get("left", ""), m.get("right", ""))):
            cx = x + c * (colw + gap) + colw // 2
            _text(d, cx, y, head_h, label, hf, colw - 20, t["head"], lh)
        ry = y + head_h + gap
        for i, (lt, rt, *_) in enumerate(rows):
            on = i < shown
            for c, txt in enumerate((lt, rt)):
                bx = x + c * (colw + gap)
                d.rounded_rectangle((bx, ry, bx + colw, ry + row_h), radius=t["radius"],
                                    fill=t["fill"] if on else t["bg"], outline=t["edge"] if on else t["dim"], width=t["width"])
                if on: _text(d, bx + colw // 2, ry, row_h, txt, f, colw - 40, t["ink"], lh)
            ry += row_h + gap
        return
    steps = m["steps"]; n = len(steps)
    arrow = 56
    box_h = min(170, (h - arrow * (n - 1)) // max(n, 1))
    by = y
    for i, s in enumerate(steps):
        on = i < shown
        d.rounded_rectangle((x, by, x + w, by + box_h), radius=t["radius"], fill=t["fill"] if on else t["bg"],
                            outline=t["edge"] if on else t["dim"], width=t["width"])
        if on: _text(d, x + w // 2, by, box_h, s, f, w - 80, t["ink"], lh)
        by += box_h
        if i < n - 1:
            col = t["edge"] if i + 1 < shown else t["dim"]
            cx = x + w // 2
            d.line((cx, by + 8, cx, by + arrow - 14), fill=col, width=7)
            d.polygon([(cx - 18, by + arrow - 24), (cx + 18, by + arrow - 24), (cx, by + arrow - 4)], fill=col)
            by += arrow


def print_png(m, out):
    """Grayscale e-ink figure: title, diagram, caption. 960 px wide, height fits the content."""
    from PIL import Image, ImageDraw
    W = 960
    n = m["items"]
    diag_h = (n * 170 + (n - 1) * 56) if m["type"] == "flow" else (90 + 24 + n * (170 + 24))
    im = Image.new("L", (W, 2000), 255)
    d = ImageDraw.Draw(im)
    y = 30
    tf = font("ExtraBold", 58)
    for ln in wrap(d, m.get("title", ""), tf, W - 80)[:2]:
        d.text((40, y), ln, font=tf, fill=0); y += 70
    y += 30
    draw(d, m, (40, y, W - 80, diag_h), theme="print")
    y += diag_h + 30
    cf = font("Regular", 40)
    for ln in wrap(d, m.get("caption", ""), cf, W - 80)[:3]:
        d.text((40, y), ln, font=cf, fill=0); y += 52
    im.crop((0, 0, W, y + 30)).save(out, optimize=True)


def main():
    site = pathlib.Path(sys.argv[1])
    for spec in sorted((site / "visuals").glob("20*/*.md")):
        out = spec.parent / "print" / f"{spec.stem}.png"
        if out.exists() and out.stat().st_mtime >= spec.stat().st_mtime: continue
        out.parent.mkdir(exist_ok=True)
        print_png(parse(spec), out)
        print("wrote", out, file=sys.stderr)


if __name__ == "__main__":
    main()
