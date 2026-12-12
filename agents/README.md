# The Weekly Weights: a producer and six roles

Each Sunday the loop runs as six separate roles, run by a producer. Each role has its own guide in this folder, and only that guide shapes its work. Changing one guide changes one role.

The producer (`producer.md`) is the head agent: the Sunday session itself, never a subagent. It starts each role in the order below, checks the work at a gate after each step (`scripts/check_week.py` plus a fact check against the brief), sends weak work back to the role that made it (one retry), runs the builds, and tells Tom what shipped and what didn't. It never rewrites a role's work.

| Role | Guide | Reads | Writes |
|---|---|---|---|
| Producer | `producer.md` | every role's output, the gate results | `briefs/<date>-report.md`; runs the builds and publishes |
| Archivist | `archivist.md` | `ledger/`; at the end, everything the other roles wrote | `briefs/<date>-continuity.md`, `ledger/` (only role that changes it) |
| Researcher | `researcher.md` | the web, the continuity note, Tom's picks | `briefs/<Sunday date>.md` |
| Visuals | `visuals.md` | the brief only | `visuals/<date>/` |
| Podcast editor | `podcast-editor.md` | the brief only | `podcast/episodes/<date>-<slot>/` |
| Writer | `writer.md` | the brief, the visuals, `ledger/concepts.md` (glossary only) | `editions/<date>/` |
| Clip editor | `clip-editor.md` | the brief, the visuals | `clips/<date>/` |

The hand-off is the brief (template: `brief-template.md`). The visuals role draws diagrams from the brief; the writer and the clip editor use them but never change them. Otherwise the roles never see each other's work, and nobody does new research: if a fact isn't in the brief, it doesn't go in.

Order on Sunday:
0. Archivist (first pass) writes the continuity note: callbacks due, known concepts, open storylines.
1. Researcher posts the shortlist, takes Tom's picks (or its own recommendations at 10 PM Toronto), and writes the brief.
2. Visuals makes the week's diagrams from the brief.
3. Podcast editor, writer and clip editor each work from the brief (the last two also pick from the diagrams), separately.
4. Builds run, then the producer's last gate.
5. Archivist (last pass) updates `ledger/` from what the episodes, edition and clips actually said.
6. Everything is pushed, Tom gets one message with links and a line on the checks.

The producer runs a gate after every step: see the table in `producer.md`.

Feedback: tell Claude which role it's about ("the editor's cold opens are too long", "the researcher keeps picking big-lab news"). Claude edits only that role's guide and logs the change in the guide's Feedback log section.

Continuity: `ledger/` is the show's memory (concepts taught and how well known, storylines to follow). The archivist keeps it and hands the researcher a continuity note each week; the researcher puts what applies into the brief's Continuity section; the podcast editor, writer and clip editor follow it. See `ledger/README.md`.
