# The Weekly Weights: four roles

Each Sunday the loop runs as four separate roles. Each role has its own guide in this folder, and only that guide shapes its work. Changing one guide changes one role.

| Role | Guide | Reads | Writes |
|---|---|---|---|
| Researcher | `researcher.md` | the web, `briefs/` history, Tom's picks | `briefs/<Sunday date>.md` |
| Podcast editor | `podcast-editor.md` | the brief only | `podcast/episodes/<date>-<slot>/` |
| Writer | `writer.md` | the brief only | `editions/<date>/` |
| Clip editor | `clip-editor.md` | the brief only | `clips/<date>/` |

The hand-off is the brief (template: `brief-template.md`). The podcast editor, the writer and the clip editor never see each other's work, and neither does new research: if a fact isn't in the brief, it doesn't go in.

Order on Sunday:
1. Researcher posts the shortlist, takes Tom's picks (or its own recommendations at 10 PM Toronto), and writes the brief.
2. Podcast editor, writer and clip editor each work from the brief, separately.
3. Builds run, everything is pushed, Tom gets one message with links.

Feedback: tell Claude which role it's about ("the editor's cold opens are too long", "the researcher keeps picking big-lab news"). Claude edits only that role's guide and logs the change in the guide's Feedback log section.
