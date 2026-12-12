#!/usr/bin/env python3
"""The producer's mechanical checks for one Sunday's work. Judgment checks (facts traced to the
brief, quality) are in agents/producer.md; this script only catches what a program can.

Usage: check_week.py SITE DATE STAGE     STAGE: brief | visuals | drafts | builds | all
Prints one line per problem, each starting with the role that must fix it, e.g.
  [clip-editor] clips/2026-12-07/2-x.md: visual 'foo' not found
Exit code 0 = all clear, 1 = problems found.
"""
import json, pathlib, re, sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import visuals

SLOTS = ("1-commercial", "2-concepts", "3-week-ahead")


def kv(path):
    m = {}
    if path.exists():
        for line in path.read_text().splitlines():
            if ":" in line:
                k, v = line.split(":", 1); m[k.strip()] = v.strip()
    return m


def check_brief(site, date, p):
    b = site / "briefs" / f"{date}.md"
    if not b.exists(): return p("researcher", f"{b} missing")
    s = b.read_text()
    for h in ("## A.", "## B.", "## C.", "## Continuity", "## Open questions"):
        if h not in s: p("researcher", f"brief has no '{h}' section")
    for part in re.split(r"(?m)^## ", s)[1:]:
        name = part.splitlines()[0]
        if name[:2] in ("A.", "B.", "C.") and not re.search(r"https?://", part):
            p("researcher", f"brief section '{name[:40]}' has no source links")
        if "<" in name and ">" in name:
            p("researcher", f"brief section '{name[:40]}' still has a template placeholder")
    if "(shared)" not in s:
        p("researcher", "brief marks no analogy as (shared)")
    if not (site / "briefs" / f"{date}-continuity.md").exists():
        p("archivist", f"briefs/{date}-continuity.md missing")


def check_visuals(site, date, p):
    d = site / "visuals" / date
    specs = sorted(d.glob("*.md"))
    if not specs: return p("visuals", f"no diagrams in visuals/{date}/")
    for f in specs:
        m = visuals.parse(f)
        for k in ("title", "caption"):
            if not m.get(k): p("visuals", f"{f.name}: no {k}")
        if len(m.get("title", "")) > 40: p("visuals", f"{f.name}: title over 40 characters")
        if not 2 <= m["items"] <= 4: p("visuals", f"{f.name}: {m['items']} items, want 2 to 4")
        cells = m["steps"] if m["type"] == "flow" else [c for r in m["rows"] for c in r[:2]]
        for c in cells:
            if len(c) > 60: p("visuals", f"{f.name}: box text over 60 characters: '{c[:30]}...'")
        if m["type"] == "compare" and not (m.get("left") and m.get("right")):
            p("visuals", f"{f.name}: compare needs left: and right:")
        if not (d / "print" / f"{f.stem}.png").exists():
            p("visuals", f"{f.name}: print PNG not built (run scripts/visuals.py)")


def check_drafts(site, date, p):
    vis = {f.stem: visuals.parse(f) for f in (site / "visuals" / date).glob("*.md")}
    for slot in SLOTS:
        d = site / "podcast" / "episodes" / f"{date}-{slot}"
        s = d / "script.md"
        if not s.exists(): p("podcast-editor", f"{d.name}/script.md missing"); continue
        words = len(re.sub(r"(?m)^#.*$", "", s.read_text()).split())
        if not 1800 <= words <= 3400: p("podcast-editor", f"{d.name}: {words} words, want about 2,200 to 3,000")
        m = kv(d / "meta.txt")
        for k in ("title", "summary", "date"):
            if not m.get(k): p("podcast-editor", f"{d.name}/meta.txt: no {k}")
        if re.search(r"\]\(https?://|\|.*\|", s.read_text()): p("podcast-editor", f"{d.name}: links or tables in spoken text")
    e = site / "editions" / date
    for f in ("1-commercial.md", "2-concepts.md", "3-week-ahead.md", "4-glossary.md", "meta.txt"):
        if not (e / f).exists(): p("writer", f"editions/{date}/{f} missing")
    for f in e.glob("*.md"):
        for slug in re.findall(r"(?m)^\[visual:\s*([^\]]+)\]\s*$", f.read_text()):
            if slug.strip() not in vis: p("writer", f"{f.name}: visual '{slug}' not found")
    clips = sorted((site / "clips" / date).glob("*.md"))
    if not 2 <= len(clips) <= 3: p("clip-editor", f"{len(clips)} clips, want 2 or 3")
    for f in clips:
        head, _, body = f.read_text().partition("\n---\n")
        m = kv_text(head)
        v = vis.get(m.get("visual", ""))
        if not v: p("clip-editor", f"{f.name}: visual '{m.get('visual', '')}' not found"); continue
        if not m.get("post"): p("clip-editor", f"{f.name}: no post caption")
        steps = len(re.findall(r"(?m)^\[step\]\s*$", body))
        if steps and steps != v["items"] - 1:
            p("clip-editor", f"{f.name}: {steps} [step] lines but the diagram has {v['items']} items (want {v['items'] - 1})")
        words = len(re.sub(r"\{([^|}]*)\|([^}]*)\}", r"\2", body).replace("[step]", "").split())
        if not 70 <= words <= 160: p("clip-editor", f"{f.name}: {words} spoken words, want 90 to 140")


def kv_text(t):
    return dict((k.strip(), v.strip()) for k, v in (l.split(":", 1) for l in t.splitlines() if ":" in l))


def check_builds(site, date, p):
    for slot in SLOTS:
        slug = f"{date}-{slot}"
        if not (site / "podcast" / "audio" / f"{slug}.mp3").exists(): p("build", f"podcast audio {slug}.mp3 missing")
        if slug not in (site / "podcast.xml").read_text(): p("build", f"podcast.xml does not list {slug}")
    if not (site / "epub" / f"{date}.epub").exists(): p("build", f"epub/{date}.epub missing")
    elif f"epub/{date}.epub" not in (site / "opds.xml").read_text(): p("build", "opds.xml does not list this week's edition")
    for f in sorted((site / "clips" / date).glob("*.md")):
        j = f.with_suffix(".json")
        if not j.exists() or not f.with_suffix(".mp4").exists(): p("build", f"clip {f.stem} not rendered"); continue
        secs = json.loads(j.read_text())["seconds"]
        if secs > 60: p("clip-editor", f"{f.stem}: runs {secs:.0f} s, over 60")
        if secs < 25: p("clip-editor", f"{f.stem}: runs {secs:.0f} s, under 25")
    if date not in (site / "clips" / "index.html").read_text(): p("build", "clips/index.html does not list this week")


def main():
    site, date, stage = pathlib.Path(sys.argv[1]), sys.argv[2], sys.argv[3]
    probs = []
    p = lambda role, msg: probs.append(f"[{role}] {msg}")
    stages = {"brief": check_brief, "visuals": check_visuals, "drafts": check_drafts, "builds": check_builds}
    for name, fn in stages.items():
        if stage in (name, "all"): fn(site, date, p)
    print("\n".join(probs) if probs else f"{stage}: all clear")
    sys.exit(1 if probs else 0)


if __name__ == "__main__":
    main()
