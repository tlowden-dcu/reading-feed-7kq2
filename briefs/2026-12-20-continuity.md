# Continuity note: Sunday 2026-12-20

First pass, written by the archivist before research. Source: `ledger/concepts.md` and `ledger/stories.md` as of the Dec 13 last pass. The changelog at the bottom gets filled in at the last pass.

## Concepts due for a callback (refresher level)

All 23 taught concepts are at refresher level. Each callback needs a one-sentence refresher.

**Closest to known (reinforced 1 of 3; two more uses each):**

| Concept | Reinforced | Callback |
|---|---|---|
| Crypto-agility / hybrid encryption | 1 | "crypto-agility, Dec 7" |
| Pretraining vs post-training | 1 | "raw brain versus manners, from Anthropic's training pause" |
| Weights | 1 | "the weights are the model" |
| Run rate | 1 | "run rate: last month times twelve, from Dec 7" |
| Gross margin (AI) | 1 | "how much of each dollar goes to compute" |
| Tokens | 1 | "tokens, the unit AI is priced in" |

**Reinforced 0 (taught once, never reused):**

| Concept | Callback |
|---|---|
| Lattice-based encryption (ML-KEM / ML-DSA) | "the new internet locks from the Anthropic lattice papers, Dec 7" |
| Asymptotic vs concrete cost | "remember: faster at what size?" |
| Machine-checked proofs (Lean) | "the Lean proofs from the lattice papers" |
| Reinforcement learning | "rewarding right answers, from the post-training discussion" |
| Usage-based revenue | "lumpy usage revenue, like OpenAI's flat month" |
| Net dollar retention | "Baseten's 400% retention" |
| Open weights vs open source | "the cake without the recipe, from Amazon's model" |
| Mixture of experts | "mixture of experts, from Amazon's trillion-parameter model" |
| Search for agents / embeddings | "a map of meaning, from Exa's search for agents" |
| Cost per task vs price per token | "the meter is not the bill, from OpenAI's Astra" |
| Persistent mode / long-running agents | "the take-home exam, from Astra's persistent mode" |
| Benchmarks and lab-reported scores | "a lab's own score is a claim until someone re-runs it" |
| Capability thresholds and safety frameworks | "a tripwire, not a cliff" |
| Automated AI R&D / recursive self-improvement | "the machines designing the next machines, from Anthropic's Model 7" |
| Remaining performance obligations (RPO / backlog) | "Oracle's reservation book" |
| HBM (high-bandwidth memory) | "counter space next to the stove, from Micron" |
| Take-or-pay contracts | "customers paying up front to reserve counter space, from Micron" |

Easy pairings this week: an Oracle results follow-up reuses RPO, gross margin and run rate. A Micron results follow-up reuses HBM, take-or-pay and gross margin.

## Known concepts

None yet. Nothing has reached 3 reinforcements, so every term above still gets its one-line refresher.

## Untaught backlog (slot B ideas)

These come from the curriculum doc ("AI Industry Curriculum for Commute Episodes (v1)") and aren't in the ledger yet. They're listed in curriculum order, with the storyline each one connects to:

- **Reasoning models and test-time compute** (curriculum #9). Follows naturally from Astra's persistent mode and cost per task.
- **Scaling laws** (#7). The thesis behind the pretraining runs and capex in the Anthropic, Oracle and Nscale stories.
- **Transformers and attention** (#4). A Unit 1 foundation that still hasn't been taught.
- **Context windows** (#11). Short-term memory, not learning. Useful for agents and Exa.
- **Data centers and power** (#17), plus **capex and the money loop** (#18). These tie into Nscale's paused campus, Nvidia's guarantees to partners and the grid-cost rules.
- **Contamination and evals you can trust** (#21). Follows the Astra benchmark dispute.

There are also untaught Unit 4 and 7 items for later: GPUs and CUDA (#14), the supply chain (TSMC/ASML) and custom chips (#16), and export controls (#27), which tie into the Nvidia smuggling testimony.

## Open storylines

**Known dates this week (Dec 20 to 26):** none in the ledger. The two dated items from last week have passed, so their results need checking:

- **Oracle earnings** (reported Mon Dec 14). Check the RPO figure and its concentration, capex, debt and free cash flow, any contract delays, and when the AI business turns cash-positive. *Why:* it shows whether the $664B order book is turning into cash.
- **Micron earnings** (reported Thu Dec 17). Check results against guidance ($61.5B revenue, about 86.25% gross margin, EPS $38.15), new long-term agreements, order delays and Micron's own capex. *Why:* HBM demand is the clearest signal of AI chip build-out.

Other open storylines, with what to check and why:

- **Anthropic training pause / Model 7.** Check for any restart news, a further risk report, Model 7 release news, Congressional action on testing rules, and the OpenAI and DeepMind brake proposals (still not covered). *Why:* it's the first major test of a lab's safety tripwire. A January restart is the next marker.
- **EU proceedings against OpenAI and Anthropic.** Check whether they've been opened. *Why:* Bloomberg said December was possible, so this is effectively a live deadline before year-end, but no exact date is known.
- **OpenAI GPT-6.3 Astra / cost per task.** Check for independent re-runs of OpenAI's numbers, an Anthropic pricing response, and agent-platform share data. The next OpenAI release is expected around mid-January. *Why:* the cost-per-task claim is unverified.
- **Nvidia.** Check for a restatement, more on the guarantees (about $118B, including about $105B for SB Energy's Ohio campus), neocloud financing delays, and more smuggling testimony. *Why:* it tests financing risk across the build-out.
- **Nscale Monarch campus for Anthropic.** Check whether financing has closed (hoped for Q1 2027), whether construction has restarted, and whether other build-outs face financing delays. *Why:* it's the same build-out financing story as Nvidia.
- **OpenAI revenue flat.** Check the next revenue reports. *Why:* it's a usage-revenue lumpiness test, and nothing new has come out since Dec 7.
- **Cognition.** Check for the next run-rate figure and Devin launches.
- **Baseten.** Check for revenue disclosures and competitor moves.
- **Amazon open-weights trillion-parameter model.** Check adoption and benchmarks.
- **Exa.** Check for independently confirmed revenue, new data products, and pressure from frontier labs' built-in search.
- **Data center grid-cost rules.** Check for the draft rule. The 90-day window runs to about early March.
- **AI coding tools market.** Check for new share data. Nothing new since Dec 7.

## Tom's overrides

None are recorded in the ledger since Dec 13. If Tom said "re-teach X" or "I've got X" this week, the coordinator should pass it on so it can be applied and logged at the last pass.

## Changelog

Last pass, written by the archivist on 2026-12-21 from what shipped: the brief, the three podcast scripts, the four edition pieces and the three clips.

**Concepts added (new → refresher, reinforced 0):**
- Interpretability (B): "a flashlight in a dark warehouse, not an overhead lamp"
- Activations (B, and A1): "the dark middle between question and answer"
- Activation probes / runtime monitors (A1 and B, plus a clip): "the motion sensor bolted to one aisle, from Goodfire's probes"
- Free cash flow (A2, plus a clip). The brief planned a one-liner, but it shipped with a definition, the dining-room analogy and a clip, so it counts as taught: "the restaurant paying for the new dining room before the guests arrive, from Oracle"
- General-purpose AI with systemic risk / AI Act testing exclusion (C): "the building inspector kept off the construction site"

**Concepts reinforced (+1 each, logged once per week however many slots used them):**
- Weights 1 → 2 (A1, B)
- Gross margin (AI) 1 → 2 (A2 Micron)
- Tokens 1 → 2 (B, a one-line refresher in the podcast only; not planned in the brief)
- Run rate 1 → 2 (C quick hit Databricks, edition only)
- Open weights vs open source 0 → 1 (A1)
- RPO / backlog 0 → 1 (A2 Oracle)
- HBM 0 → 1 (A2 Micron)
- Capability thresholds and safety frameworks 0 → 1 (B, C)

None reached known. Nearest (2 of 3): weights, gross margin, tokens, run rate.

**Planned but not used:** take-or-pay contracts (the brief said "only if used"; it wasn't). Stays at 0.

**Not counted, for next week:**
- Pretraining vs post-training: mentioned only as story status ("pretraining still due in January"), with no refresher. Stays at 1.
- Benchmarks and lab-reported scores: the idea ran through the week (SWE-bench was named, and the concepts episode said self-reported numbers aren't wrong, just "unproven"), but there was no callback. Stays at 0. An easy callback next time.
- Mixture of experts: implied in the Thinking Machines quick hit ("410B total, about 11.6B active at once", edition only) but not named. Stays at 0.
- Terms glossed in one sentence and not added as concepts: features / mechanistic interpretability (folded into interpretability), red-teaming, jailbreaks, hallucinations, test awareness, capex, DRAM vs NAND. Test awareness and red-teaming / jailbreaks could become their own concepts if they come back.

**Storylines:**
- Opened: Goodfire; US states' lawsuit to halt frontier training; Databricks; Perplexity; Thinking Machines Inkling Interaction.
- Updated: EU proceedings (slot C main story; still unopened); Oracle, renamed "Oracle backlog and cash burn" (earnings date passed; the backlog drop is unexplained; FCF -$24.4B); Micron, renamed "Micron: HBM sold out, demand warning" (earnings date passed); Anthropic training pause / Model 7 (B link-back, no new news); Nscale (linked to Micron's financing warning, no new news); Cognition (Zellic purchase, headline only); Nvidia (Perplexity investor only).
- Marked "no news Dec 20": OpenAI revenue, Baseten, Amazon model, grid-cost rules, AI coding tools, Exa, GPT-6.3 Astra.
- Closed: none. The two dated items (Oracle Dec 14, Micron Dec 17) are done, but both storylines stay open with new checks.

**Tom's overrides:** none received.
