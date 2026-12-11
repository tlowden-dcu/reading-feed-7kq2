#!/usr/bin/env python3
"""Build the X4 Pro OPDS feed.

Layout of the site folder (SITE):
  editions/<slug>/*.md   one folder per weekly edition; files sorted by name become chapters.
                         The first file's first '# ' heading is ignored; set title in meta.txt
  editions/<slug>/meta.txt  'title: ...' and 'summary: ...' lines
  books/*.epub           any other DRM-free book to offer on the feed
Output: SITE/epub/<slug>.epub for each edition, and SITE/opds.xml (OPDS 1.2 acquisition feed).

Usage: build_feed.py SITE BASE_URL
"""
import datetime, html, pathlib, subprocess, sys, uuid

site, base = pathlib.Path(sys.argv[1]), sys.argv[2].rstrip("/")
now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
(site / "epub").mkdir(parents=True, exist_ok=True)
entries = []

def meta(d):
    m = {}
    f = d / "meta.txt"
    if f.exists():
        for line in f.read_text().splitlines():
            if ":" in line:
                k, v = line.split(":", 1); m[k.strip()] = v.strip()
    return m

css = site / "reader.css"
if not css.exists():
    css.write_text("body{font-family:serif;line-height:1.45;margin:0 .3em}h1{font-size:1.3em}"
                   "h2{font-size:1.1em}blockquote{margin:.5em 1em;font-style:italic}")

for d in sorted((site / "editions").glob("*"), reverse=True):
    chapters = sorted(d.glob("*.md"))
    if not chapters: continue
    m = meta(d); title = m.get("title", d.name)
    out = site / "epub" / f"{d.name}.epub"
    subprocess.run(["pandoc", *map(str, chapters), "-o", str(out), "--split-level=1",
                    "--toc", "--toc-depth=1", f"--css={css}",
                    "--metadata", f"title={title}", "--metadata", "author=The Weekly Weights",
                    "--metadata", "lang=en"], check=True)
    entries.append((title, m.get("summary", ""), f"epub/{d.name}.epub"))

for b in sorted((site / "books").glob("*.epub")):
    entries.append((b.stem.replace("_", " "), "", f"books/{b.name}"))

xml = ['<?xml version="1.0" encoding="UTF-8"?>',
       '<feed xmlns="http://www.w3.org/2005/Atom" xmlns:dc="http://purl.org/dc/terms/">',
       f'<id>urn:uuid:{uuid.uuid5(uuid.NAMESPACE_URL, base)}</id>',
       '<title>Tom\'s reading feed</title>', f'<updated>{now}</updated>',
       f'<link rel="self" href="{base}/opds.xml" type="application/atom+xml;profile=opds-catalog;kind=acquisition"/>',
       f'<link rel="start" href="{base}/opds.xml" type="application/atom+xml;profile=opds-catalog;kind=acquisition"/>']
for t, s, path in entries:
    xml += ['<entry>', f'<title>{html.escape(t)}</title>',
            f'<id>urn:uuid:{uuid.uuid5(uuid.NAMESPACE_URL, base + "/" + path)}</id>',
            f'<updated>{now}</updated>',
            f'<summary>{html.escape(s)}</summary>' if s else '',
            f'<link rel="http://opds-spec.org/acquisition" href="{base}/{path}" type="application/epub+zip"/>',
            '</entry>']
xml.append('</feed>')
(site / "opds.xml").write_text("\n".join(x for x in xml if x))
print(f"{len(entries)} entries -> {site/'opds.xml'}")
