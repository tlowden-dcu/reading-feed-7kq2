# Reading feed

OPDS feed for an XTEINK X4 Pro. The feed URL is `https://tlowden-dcu.github.io/reading-feed-7kq2/opds.xml`.

- `editions/<date>/*.md` + `meta.txt`: one folder per weekly edition, files become chapters in name order.
- `books/*.epub`: other DRM-free / public-domain books. Don't put purchased books here: the site is public.
- Build: `python3 scripts/build_feed.py . https://tlowden-dcu.github.io/reading-feed-7kq2` (needs pandoc), then commit `epub/` and `opds.xml`.
