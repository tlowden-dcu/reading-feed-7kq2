#!/usr/bin/env python3
"""Turn episode scripts into MP3s and a podcast RSS feed.

Layout (SITE = repo root):
  podcast/episodes/<slug>/script.md  spoken text only. '# ' headings are NOT read aloud;
                                     they mark a section break (a longer pause).
                                     Lines wrapped in _..._ or starting with '>' are skipped
                                     (producer notes). Markdown emphasis and links are stripped.
  podcast/episodes/<slug>/meta.txt   'title:', 'summary:', 'date:' (ISO 8601 UTC), optional 'voice:'
  podcast/episodes/<slug>/audio.json written after synthesis: bytes, seconds
  podcast/audio/<slug>.mp3           the episode audio (committed; served by GitHub Pages)
  podcast/cover.png                  generated once
  podcast.xml                        the RSS feed (output)

Episodes that already have audio.json are skipped, so reruns are cheap. Only the newest KEEP
episodes stay in the feed; older MP3s are deleted to keep the Pages site well under its 1 GB
limit (scripts stay, so audio can be rebuilt). This session type can't create GitHub releases,
which is why audio lives in the site itself. TTS: Kokoro (open-weights, runs on CPU, no API key). Model files are fetched from
GitHub releases into ~/.cache/kokoro on first run.

Usage: build_podcast.py SITE BASE_URL [--only SLUG]
"""
import argparse, datetime, email.utils, html, json, pathlib, re, subprocess, sys, tempfile, urllib.request

DEFAULT_VOICE = "af_heart"
SHOW = "The Weekly Weights"
AUTHOR = "Claude for Tom"
DESC = ("A private weekly AI briefing for the morning commute: what happened, the idea underneath it, "
        "and what it means commercially.")
MODEL_URL = "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/"
CACHE = pathlib.Path.home() / ".cache" / "kokoro"
KEEP = 24  # about 8 weeks at 3 episodes a week


def meta(d):
    m = {}
    f = d / "meta.txt"
    if f.exists():
        for line in f.read_text().splitlines():
            if ":" in line:
                k, v = line.split(":", 1); m[k.strip()] = v.strip()
    return m


def clean(line):
    line = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", line)      # links
    line = re.sub(r"(\*\*|__|\*|`)", "", line)                  # emphasis, code
    line = re.sub(r"(?<!\w)_(.+?)_(?!\w)", r"\1", line)
    line = re.sub(r"^\s*([-*+]|\d+\.)\s+", "", line)            # list markers
    return line.strip()


def segments(script):
    """Yield ('text', paragraph) and ('pause', seconds)."""
    para, first = [], True
    def flush():
        nonlocal para
        if para:
            yield ("text", " ".join(para)); yield ("pause", 0.55)
        para = []
    for raw in script.splitlines():
        s = raw.strip()
        if s.startswith("#"):
            yield from flush()
            if not first: yield ("pause", 1.4)
            continue
        if not s:
            yield from flush(); continue
        if s.startswith(">") or s.startswith("<!--") or re.fullmatch(r"_.*_", s) or re.fullmatch(r"\*[^*].*\*", s):
            continue
        first = False
        para.append(clean(s))
    yield from flush()


def kokoro():
    CACHE.mkdir(parents=True, exist_ok=True)
    for f in ("kokoro-v1.0.onnx", "voices-v1.0.bin"):
        p = CACHE / f
        if not p.exists() or p.stat().st_size < 1_000_000:
            print("downloading", f, file=sys.stderr)
            urllib.request.urlretrieve(MODEL_URL + f, p)
    from kokoro_onnx import Kokoro
    return Kokoro(str(CACHE / "kokoro-v1.0.onnx"), str(CACHE / "voices-v1.0.bin"))


def synth(k, script, voice, out_mp3):
    import numpy as np, soundfile as sf
    parts, sr = [], 24000
    for kind, val in segments(script):
        if kind == "pause":
            parts.append(np.zeros(int(val * sr), dtype=np.float32))
        else:
            # Long paragraphs: split on sentence ends to keep each chunk well inside the model's limit.
            for chunk in re.findall(r".{1,400}(?:[.!?]\"?\s|$)", val + " ", flags=re.S):
                if chunk.strip():
                    a, sr = k.create(chunk.strip(), voice=voice, speed=1.0, lang="en-us")
                    parts.append(a.astype(np.float32))
    audio = np.concatenate(parts)
    with tempfile.TemporaryDirectory() as td:
        wav = pathlib.Path(td) / "a.wav"
        sf.write(wav, audio, sr)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(wav), "-af", "loudnorm=I=-16:TP=-1.5",
                        "-ac", "1", "-ar", "44100", "-b:a", "64k", str(out_mp3)], check=True)
    return len(audio) / sr


def cover(path):
    from PIL import Image, ImageDraw, ImageFont
    im = Image.new("RGB", (1400, 1400), "#14213d")
    d = ImageDraw.Draw(im)
    try:
        big = ImageFont.truetype("DejaVuSans-Bold.ttf", 150); small = ImageFont.truetype("DejaVuSans.ttf", 64)
    except OSError:
        big = small = ImageFont.load_default()
    for i, w in enumerate(["The", "Weekly", "Weights"]):
        d.text((120, 330 + i * 190), w, font=big, fill="#fca311")
    d.text((124, 1010), "AI, one layer deeper.", font=small, fill="#e5e5e5")
    for i in range(12):
        d.ellipse((1150 - 6, 140 + i * 90 - 6, 1150 + 6, 140 + i * 90 + 6), fill="#fca311" if i % 3 else "#e5e5e5")
    im.save(path)


def rfc822(iso):
    dt = datetime.datetime.fromisoformat(iso.replace("Z", "+00:00"))
    return email.utils.format_datetime(dt)


def feed(site, base, eps):
    now = email.utils.format_datetime(datetime.datetime.now(datetime.timezone.utc))
    x = ['<?xml version="1.0" encoding="UTF-8"?>',
         '<rss version="2.0" xmlns:itunes="http://www.itunes.com/dtds/podcast-1.0.dtd" '
         'xmlns:podcast="https://podcastindex.org/namespace/1.0" xmlns:atom="http://www.w3.org/2005/Atom">',
         '<channel>', f'<title>{SHOW}</title>', f'<link>{base}/</link>',
         f'<atom:link href="{base}/podcast.xml" rel="self" type="application/rss+xml"/>',
         f'<description>{html.escape(DESC)}</description>', '<language>en-us</language>',
         f'<lastBuildDate>{now}</lastBuildDate>',
         f'<itunes:author>{AUTHOR}</itunes:author>', f'<itunes:image href="{base}/podcast/cover.png"/>',
         '<itunes:category text="Technology"/>', '<itunes:explicit>false</itunes:explicit>',
         '<itunes:type>episodic</itunes:type>', '<itunes:block>Yes</itunes:block>', '<podcast:locked>yes</podcast:locked>']
    for slug, m, a in eps:
        secs = int(a["seconds"])
        x += ['<item>', f'<title>{html.escape(m.get("title", slug))}</title>',
              f'<description>{html.escape(m.get("summary", ""))}</description>',
              f'<itunes:summary>{html.escape(m.get("summary", ""))}</itunes:summary>',
              f'<guid isPermaLink="false">{base}/podcast/{slug}</guid>',
              f'<pubDate>{rfc822(m["date"])}</pubDate>',
              f'<enclosure url="{base}/podcast/audio/{slug}.mp3" length="{a["bytes"]}" type="audio/mpeg"/>',
              f'<itunes:duration>{secs // 3600:02d}:{secs % 3600 // 60:02d}:{secs % 60:02d}</itunes:duration>',
              '<itunes:explicit>false</itunes:explicit>', '</item>']
    x += ['</channel>', '</rss>']
    (site / "podcast.xml").write_text("\n".join(x) + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("site"); ap.add_argument("base"); ap.add_argument("--only")
    o = ap.parse_args()
    site, base = pathlib.Path(o.site), o.base.rstrip("/")
    root = site / "podcast"
    (root / "audio").mkdir(parents=True, exist_ok=True)
    if not (root / "cover.png").exists():
        cover(root / "cover.png")
    k = None
    eps = []
    for d in sorted((root / "episodes").glob("*")):
        script = d / "script.md"
        if not script.exists(): continue
        m = meta(d)
        m.setdefault("date", datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))
        aj, mp3 = d / "audio.json", root / "audio" / f"{d.name}.mp3"
        if not aj.exists() and (not o.only or o.only == d.name):
            k = k or kokoro()
            print("synthesizing", d.name, file=sys.stderr)
            secs = synth(k, script.read_text(), m.get("voice", DEFAULT_VOICE), mp3)
            aj.write_text(json.dumps({"bytes": mp3.stat().st_size, "seconds": round(secs, 1)}, indent=1))
            print("wrote", mp3, f"{secs/60:.1f} min", file=sys.stderr)
        if aj.exists() and mp3.exists():
            eps.append((d.name, m, json.loads(aj.read_text())))
    eps.sort(key=lambda e: e[1]["date"], reverse=True)
    for slug, _, _ in eps[KEEP:]:
        (root / "audio" / f"{slug}.mp3").unlink(missing_ok=True)
        print("pruned old audio", slug, file=sys.stderr)
    feed(site, base, eps[:KEEP])
    print(f"podcast.xml: {len(eps[:KEEP])} episodes", file=sys.stderr)


if __name__ == "__main__":
    main()
