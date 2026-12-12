# Reading feed

OPDS feed for an XTEINK X4 Pro. The feed URL is `https://tlowden-dcu.github.io/reading-feed-7kq2/opds.xml`.

- `editions/<date>/*.md` + `meta.txt`: one folder per weekly edition, files become chapters in name order.
- `books/*.epub`: other DRM-free / public-domain books. Don't put purchased books here: the site is public.
- Build: `python3 scripts/build_feed.py . https://tlowden-dcu.github.io/reading-feed-7kq2` (needs pandoc), then commit `epub/` and `opds.xml`.

## Podcast feed

RSS for Pocket Casts (or any podcast app): `https://tlowden-dcu.github.io/reading-feed-7kq2/podcast.xml`.

- `podcast/episodes/<slug>/script.md`: the spoken text. `# ` headings are section breaks, not read aloud. Lines in `_..._` are skipped.
- `podcast/episodes/<slug>/meta.txt`: `title:`, `summary:`, `date:` (ISO 8601 UTC), optional `voice:` (Kokoro voice, default `af_heart`).
- Build: `pip install kokoro-onnx soundfile pillow` then `python3 scripts/build_podcast.py . https://tlowden-dcu.github.io/reading-feed-7kq2` (needs ffmpeg; first run downloads ~350 MB of Kokoro model files from GitHub). About 6 minutes of CPU per 20-minute episode. Then commit `podcast/` and `podcast.xml`.
- Only the newest 24 episodes keep audio; older MP3s are pruned to keep the site small.

## Short clips

Vertical 30 to 60 second videos, one per key concept, for TikTok-style sharing. Download page: `https://tlowden-dcu.github.io/reading-feed-7kq2/clips/`.

- `clips/<date>/<n>-<slug>.md`: which visual to use, suggested post caption, then the spoken text (format in `agents/clip-editor.md`).
- Build: `python3 scripts/build_clips.py . https://tlowden-dcu.github.io/reading-feed-7kq2` (same Kokoro setup as the podcast; about 25 seconds of CPU per clip). Then commit `clips/`.
- Only the newest 8 weeks keep their MP4s.

## Visuals

Diagrams shared by the clips and the reading edition.

- `visuals/<date>/<slug>.md`: title, caption, and a `flow` or `compare` diagram (format in `scripts/visuals.py` and `agents/visuals.md`).
- `python3 scripts/visuals.py .` writes black-and-white PNGs for the e-reader to `visuals/<date>/print/`. An edition line `[visual: <slug>]` embeds one. Clips draw the same spec in colour.
