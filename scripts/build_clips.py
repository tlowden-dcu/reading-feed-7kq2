#!/usr/bin/env python3
"""Turn short clip scripts into vertical (9:16) videos with narration, captions and a diagram.

Layout (SITE = repo root):
  clips/<Sunday date>/<n>-<slug>.md   one clip spec (see below)
  clips/<Sunday date>/<n>-<slug>.mp4  the video (output, committed, served by GitHub Pages)
  clips/<Sunday date>/<n>-<slug>.json written after rendering: seconds, bytes, title, post caption
  clips/index.html                    download page for the phone (output)

Clip spec: header lines, a line '---', then the spoken text.
  title:   Big on-screen title, under 40 characters.
  tag:     Small label above the title, e.g. "Concept in 60 seconds".
  diagram: 2 to 4 short steps separated by ' | ', drawn as boxes with arrows, top to bottom.
  post:    Suggested caption for posting (with hashtags). Shown on the page, not in the video.
  voice:   optional Kokoro voice (default af_heart, same narrator as the podcast).
Spoken text: paragraphs. A line that is exactly '[step]' reveals the next diagram box at that
point (the first box shows from the start). With no markers, boxes appear evenly.
'{shown|spoken}' puts different text on screen and in the audio, e.g. '{ML-KEM|M-L Kem}'.

Clips that already have a .json are skipped. Only the newest KEEP_WEEKS weeks keep their MP4s.
Usage: build_clips.py SITE BASE_URL [--only <date>/<name>]   (needs ffmpeg, kokoro-onnx, pillow)
"""
import argparse, html, json, pathlib, re, shutil, subprocess, sys, tempfile

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from build_podcast import kokoro, DEFAULT_VOICE, SHOW  # same TTS setup and narrator as the podcast

W, H, FPS, SR = 1080, 1920, 30, 24000
KEEP_WEEKS = 8
NAVY, AMBER, WHITE, GREY, DIM = "#14213d", "#fca311", "#ffffff", "#e5e5e5", "#2b3a5c"
FONT_DIR = pathlib.Path("/usr/share/fonts/opentype/inter")


def font(weight, size):
    from PIL import ImageFont
    for p in (FONT_DIR / f"Inter-{weight}.otf", f"DejaVuSans{'-Bold' if weight != 'Regular' else ''}.ttf"):
        try:
            return ImageFont.truetype(str(p), size)
        except OSError:
            pass
    return ImageFont.load_default()


def parse(path):
    head, _, body = path.read_text().partition("\n---\n")
    m = {}
    for line in head.splitlines():
        if ":" in line:
            k, v = line.split(":", 1); m[k.strip()] = v.strip()
    m["steps"] = [s.strip() for s in m.get("diagram", "").split("|") if s.strip()]
    paras, cur = [], []
    for raw in body.splitlines():
        s = raw.strip()
        if s == "[step]":
            if cur: paras.append(" ".join(cur)); cur = []
            paras.append("[step]")
        elif not s:
            if cur: paras.append(" ".join(cur)); cur = []
        else:
            cur.append(s)
    if cur: paras.append(" ".join(cur))
    m["paras"] = paras
    return m


def both(text):
    shown = re.sub(r"\{([^|}]*)\|[^}]*\}", r"\1", text)
    spoken = re.sub(r"\{[^|}]*\|([^}]*)\}", r"\1", text)
    return shown, spoken


def sentences(p):
    return [s for s in re.split(r"(?<=[.!?])\s+(?=\S)", p) if s.strip()]


def synthesize(k, m):
    """Return audio array and timeline: words [(start, end, word)], step_times [t]."""
    import numpy as np
    voice = m.get("voice", DEFAULT_VOICE)
    parts, words, step_times, t = [np.zeros(int(0.3 * SR), np.float32)], [], [], 0.3
    for p in m["paras"]:
        if p == "[step]":
            step_times.append(t); continue
        for sent in sentences(p):
            shown, spoken = both(sent)
            a, _ = k.create(spoken, voice=voice, speed=1.0, lang="en-us")
            a = a.astype(np.float32)
            nz = np.where(np.abs(a) > 0.01)[0]  # trim edge silence so captions line up
            if len(nz): a = a[max(0, nz[0] - 600): nz[-1] + 1200]
            dur = len(a) / SR
            ws = shown.split()
            weights = [len(w) + 2 for w in ws]
            tot, acc = sum(weights), 0
            for w, wt in zip(ws, weights):
                words.append((t + dur * acc / tot, t + dur * (acc + wt) / tot, w)); acc += wt
            parts += [a, np.zeros(int(0.18 * SR), np.float32)]
            t += dur + 0.18
        parts.append(np.zeros(int(0.25 * SR), np.float32)); t += 0.25
    parts.append(np.zeros(int(0.6 * SR), np.float32)); t += 0.6
    return np.concatenate(parts), words, step_times, t


def chunks(words, max_words=4, max_chars=22):
    """Group words into caption lines; break after punctuation."""
    out, cur = [], []
    for i, w in enumerate(words):
        cur.append(i)
        text = " ".join(words[j][2] for j in cur)
        punct = re.search(r"[.!?,:;]$", w[2])
        nxt = words[i + 1][2] if i + 1 < len(words) else ""
        orphan = re.search(r"[.!?]$", nxt) and len(cur) < max_words + 1  # don't leave one word alone
        if punct or ((len(cur) >= max_words or len(text) >= max_chars) and not orphan):
            out.append(cur); cur = []
    if cur: out.append(cur)
    return out


def wrap(d, text, f, width):
    lines, cur = [], ""
    for w in text.split():
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=f) <= width or not cur: cur = trial
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines


def base_frame(m, shown_steps):
    from PIL import Image, ImageDraw
    im = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(im)
    d.text((90, 150), (m.get("tag") or "Concept in 60 seconds").upper(), font=font("Bold", 38), fill=AMBER)
    tf = font("ExtraBold", 92)
    y = 215
    for line in wrap(d, m.get("title", ""), tf, W - 180)[:3]:
        d.text((90, y), line, font=tf, fill=WHITE); y += 108
    # diagram
    steps = m["steps"]
    if steps:
        bf = font("SemiBold", 44)
        top, bottom = max(y + 50, 560), 1180
        n = len(steps)
        arrow = 56
        box_h = min(150, (bottom - top - arrow * (n - 1)) // n)
        by = top
        for i, s in enumerate(steps):
            on = i < shown_steps
            fill, edge, ink = (DIM, AMBER, WHITE) if on else (NAVY, DIM, NAVY)
            d.rounded_rectangle((90, by, W - 90, by + box_h), radius=28, fill=fill, outline=edge, width=5)
            lines = wrap(d, s, bf, W - 260)[:2]
            ty = by + (box_h - 54 * len(lines)) // 2
            for ln in lines:
                d.text((W // 2, ty), ln, font=bf, fill=ink, anchor="mt"); ty += 54
            by += box_h
            if i < n - 1:
                col = AMBER if i + 1 < shown_steps else DIM
                cx = W // 2
                d.line((cx, by + 8, cx, by + arrow - 14), fill=col, width=7)
                d.polygon([(cx - 18, by + arrow - 24), (cx + 18, by + arrow - 24), (cx, by + arrow - 4)], fill=col)
                by += arrow
    d.text((90, 1690), SHOW, font=font("SemiBold", 34), fill=GREY)
    return im


def caption(im, words, idxs, active):
    from PIL import ImageDraw
    d = ImageDraw.Draw(im)
    cf = font("Black", 84)
    toks = [words[j][2] for j in idxs]
    space = d.textlength(" ", font=cf)
    widths = [d.textlength(w, font=cf) for w in toks]
    # up to two lines
    lines, cur, cw = [], [], 0
    for j, w in zip(idxs, widths):
        if cur and cw + space + w > W - 160: lines.append(cur); cur, cw = [], 0
        cur.append(j); cw += (space if cw else 0) + w
    if cur: lines.append(cur)
    y = 1290 if len(lines) == 1 else 1240
    for line in lines:
        lw = sum(d.textlength(words[j][2], font=cf) for j in line) + space * (len(line) - 1)
        x = (W - lw) / 2
        for j in line:
            w = words[j][2]
            col = AMBER if j == active else WHITE
            d.text((x, y), w, font=cf, fill=col, stroke_width=6, stroke_fill="#0b1426")
            x += d.textlength(w, font=cf) + space
        y += 100
    return im


def render(m, audio, words, step_times, total, out):
    import numpy as np, soundfile as sf
    n = len(m["steps"])
    if n and not step_times:  # reveal evenly over the first 80%
        step_times = [total * 0.8 * i / n for i in range(1, n)]
    reveal = [0.0] + step_times[: max(0, n - 1)]
    groups = chunks(words)
    gstart = [words[g[0]][0] for g in groups]
    cache, bases = {}, {}
    with tempfile.TemporaryDirectory() as td:
        wav = pathlib.Path(td) / "a.wav"; sf.write(wav, audio, SR)
        cmd = ["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
               "-r", str(FPS), "-i", "-", "-i", str(wav), "-af", "loudnorm=I=-14:TP=-1.5",
               "-c:v", "libx264", "-preset", "medium", "-crf", "22", "-pix_fmt", "yuv420p",
               "-c:a", "aac", "-b:a", "128k", "-ar", "44100", "-shortest", "-movflags", "+faststart", str(out)]
        ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        g = 0
        for f in range(int(total * FPS)):
            t = f / FPS
            shown = sum(1 for r in reveal if r <= t) if n else 0
            while g + 1 < len(groups) and gstart[g + 1] <= t: g += 1
            idxs = groups[g] if groups and t >= gstart[0] - 0.05 else []
            active = next((j for j in idxs if words[j][0] <= t < words[j][1]), None)
            if active is None and idxs and t >= words[idxs[-1]][1]: active = -1  # line done, nothing lit
            key = (shown, g if idxs else -1, active)
            if key not in cache:
                if shown not in bases: bases[shown] = base_frame(m, shown)
                im = bases[shown].copy()
                if idxs: caption(im, words, idxs, active)
                cache = {key: np.asarray(im).copy()}  # keep only the current state
            fr = cache[key].copy()
            fr[1640:1652, 90:W - 90] = (43, 58, 92)
            fr[1640:1652, 90:90 + int((W - 180) * t / total)] = (252, 163, 17)
            ff.stdin.write(fr.tobytes())
        ff.stdin.close()
        if ff.wait(): raise SystemExit("ffmpeg failed")


def page(site, base):
    items = []
    for week in sorted((site / "clips").glob("20*"), reverse=True):
        rows = []
        for j in sorted(week.glob("*.json")):
            mp4 = j.with_suffix(".mp4")
            if not mp4.exists(): continue
            info = json.loads(j.read_text())
            rel = f"{week.name}/{mp4.name}"
            rows.append(f"""<article><video src="{rel}" controls playsinline preload="metadata"></video>
<h3>{html.escape(info['title'])}</h3><p class=meta>{int(info['seconds'])} s</p>
<a class=btn href="{rel}" download>Download video</a>
<p class=post>{html.escape(info.get('post', ''))}</p>
<button onclick="navigator.clipboard.writeText(this.previousElementSibling.textContent);this.textContent='Copied'">Copy caption</button></article>""")
        if rows:
            items.append(f"<h2>Week of {week.name}</h2>" + "\n".join(rows))
    (site / "clips" / "index.html").write_text(f"""<!doctype html><html lang=en><head><meta charset=utf-8>
<meta name=viewport content="width=device-width,initial-scale=1"><meta name=robots content="noindex,nofollow">
<title>{SHOW}: clips</title><style>
body{{font-family:system-ui,sans-serif;background:#14213d;color:#fff;margin:0 auto;max-width:520px;padding:16px}}
h1{{color:#fca311;font-size:1.4em}} h2{{border-top:1px solid #2b3a5c;padding-top:16px}}
article{{margin:0 0 32px}} video{{width:100%;border-radius:12px;background:#000}}
.meta{{color:#aaa;margin:4px 0}} .post{{background:#2b3a5c;padding:10px;border-radius:8px;white-space:pre-wrap}}
.btn,button{{display:inline-block;background:#fca311;color:#14213d;font-weight:700;padding:10px 16px;border-radius:8px;text-decoration:none;border:0;font-size:1em}}
</style></head><body><h1>{SHOW}: short clips</h1>
<p>Vertical clips from each week's episodes. Tap Download, then share from your phone.</p>
{''.join(items) or '<p>No clips yet.</p>'}</body></html>
""")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("site"); ap.add_argument("base"); ap.add_argument("--only")
    o = ap.parse_args()
    site = pathlib.Path(o.site)
    (site / "clips").mkdir(exist_ok=True)
    k = None
    weeks = sorted((site / "clips").glob("20*"), reverse=True)
    for spec in sorted(s for w in weeks[:KEEP_WEEKS] for s in w.glob("*.md")):
        name = f"{spec.parent.name}/{spec.stem}"
        js, mp4 = spec.with_suffix(".json"), spec.with_suffix(".mp4")
        if js.exists() or (o.only and o.only != name): continue
        m = parse(spec)
        k = k or kokoro()
        print("rendering", name, file=sys.stderr)
        audio, words, steps, total = synthesize(k, m)
        render(m, audio, words, steps, total, mp4)
        js.write_text(json.dumps({"title": m.get("title", spec.stem), "post": m.get("post", ""),
                                  "seconds": round(total, 1), "bytes": mp4.stat().st_size}, indent=1))
        print("wrote", mp4, f"{total:.0f}s {mp4.stat().st_size/1e6:.1f} MB", file=sys.stderr)
    for old in weeks[KEEP_WEEKS:]:  # older weeks: scripts stay, videos go
        for v in old.glob("*.mp4"): v.unlink(); print("pruned", v, file=sys.stderr)
        for j in old.glob("*.json"): j.unlink()
    page(site, o.base.rstrip("/"))
    print("clips/index.html written", file=sys.stderr)


if __name__ == "__main__":
    main()
