# Concepts taught

Columns: concept | first taught (date, slot) | level | reinforced | one-line definition | callback line

| Concept | First taught | Level | Reinforced | Definition | Callback |
|---|---|---|---|---|---|
| Lattice-based encryption (ML-KEM / ML-DSA) | Dec 7, paper of the week | refresher | 0 | New post-quantum locks built on finding the nearest point in a huge noisy grid | "the new internet locks from the Anthropic lattice papers, Dec 7" |
| Asymptotic vs concrete cost | Dec 7, paper of the week | refresher | 0 | "Faster at infinity" says nothing about real-world sizes; always ask: faster at what size? | "remember: faster at what size?" |
| Machine-checked proofs (Lean) | Dec 7, paper of the week | refresher | 0 | A computer verifies every step of a proof | "the Lean proofs from the lattice papers" |
| Crypto-agility / hybrid encryption | Dec 7, paper of the week | refresher | 1 | Systems that can swap algorithms; pairing old and new so attackers must break both | "crypto-agility, Dec 7" |
| Pretraining vs post-training | Dec 7, Anthropic pause | refresher | 1 | Pretraining builds raw ability by next-word prediction; post-training teaches usefulness and safety | "raw brain versus manners, from Anthropic's training pause" |
| Weights | Dec 7, Anthropic pause | refresher | 2 | The numbers inside a trained model; the weights are the model | "the weights are the model" |
| Reinforcement learning | Dec 7, Anthropic pause | refresher | 0 | Training by rewarding a model when it gets something right | "rewarding right answers, from the post-training discussion" |
| Run rate | Dec 7, startup tape | refresher | 2 | Latest month's revenue times twelve; in AI ask how lumpy the usage is and how much goes to compute | "run rate: last month times twelve, from Dec 7" |
| Usage-based revenue | Dec 7, startup tape | refresher | 0 | Paying per token or task, so revenue swings with workloads | "lumpy usage revenue, like OpenAI's flat month" |
| Net dollar retention | Dec 7, startup tape | refresher | 0 | Last year's customers' spend now versus then; over 100% means they spend more | "Baseten's 400% retention" |
| Gross margin (AI) | Dec 7, startup tape | refresher | 2 | Share of revenue left after direct costs; compute is AI's big one | "how much of each dollar goes to compute" |
| Tokens | Dec 7, startup tape | refresher | 2 | Chunks of words; a million is about 750,000 words | "tokens, the unit AI is priced in" |
| Open weights vs open source | Dec 7, Amazon model | refresher | 1 | You get the model, not the recipe (code and data) | "the cake without the recipe, from Amazon's model" |
| Mixture of experts | Dec 7, Amazon model | refresher | 0 | A giant model that wakes only a few expert sections per word | "mixture of experts, from Amazon's trillion-parameter model" |
| Search for agents / embeddings (semantic search) | Dec 13, A1 Exa | refresher | 0 | Search whose customer is software; embeddings turn text into points in a "meaning space" so similar ideas sit close together, and the engine returns the nearest pages' contents, not links | "a map of meaning, from Exa's search for agents" |
| Cost per task vs price per token | Dec 13, A2 GPT-6.3 Astra | refresher | 0 | Price per token is the meter; cost per task is the whole bill for one finished job (tokens used, attempts, thinking time) | "the meter is not the bill, from OpenAI's Astra" |
| Persistent mode / long-running agents | Dec 13, A2 GPT-6.3 Astra | refresher | 0 | A model left to work on one problem for many hours, trading time for accuracy | "the take-home exam, from Astra's persistent mode" |
| Benchmarks and lab-reported scores | Dec 13, A2 GPT-6.3 Astra | refresher | 0 | A fixed test set used to score models; a lab's scores for its own model are claims until others re-run them | "a lab's own score is a claim until someone re-runs it" |
| Capability thresholds and safety frameworks | Dec 13, B Anthropic Model 7 | refresher | 1 | A framework is a lab's advance promise (if a model can do X, we do Y); the threshold is the X, a tripwire that triggers precautions, not a sign of danger | "a tripwire, not a cliff" |
| Automated AI R&D / recursive self-improvement | Dec 13, B Anthropic Model 7 | refresher | 0 | AI doing the work of AI researchers, so each model helps build the next and progress compounds | "the machines designing the next machines, from Anthropic's Model 7" |
| Remaining performance obligations (RPO / backlog) | Dec 13, C2 Oracle | refresher | 1 | Signed contracts not yet delivered; booked, but not money yet | "Oracle's reservation book" |
| HBM (high-bandwidth memory) | Dec 13, C1 Micron | refresher | 1 | Memory chips stacked and placed right beside the AI chip so data reaches it fast | "counter space next to the stove, from Micron" |
| Take-or-pay contracts | Dec 13, C1 Micron | refresher | 0 | Customers pay whether or not they take delivery | "customers paying up front to reserve counter space, from Micron" |
| Interpretability | Dec 20, B (introduced in A1) | refresher | 0 | Reading what's happening inside a model (its activations), beyond what it writes; today's tools light up one concept at a time, sometimes wrongly, and miss the rest | "a flashlight in a dark warehouse, not an overhead lamp" |
| Activations | Dec 20, B (and A1) | refresher | 0 | A running model's internal activity: the numbers passing between its layers before any word comes out; the hard-to-read middle between question and answer | "the dark middle between question and answer" |
| Activation probes / runtime monitors | Dec 20, A1 and B | refresher | 0 | A small, cheap detector that reads a model's activations as it runs and flags one pattern, like misuse; flagged traffic can go to a stronger AI judge | "the motion sensor bolted to one aisle, from Goodfire's probes" |
| Free cash flow | Dec 20, A2 Oracle | refresher | 0 | Cash left after running the business and paying for new buildings and equipment; negative means more going out than coming in | "the restaurant paying for the new dining room before the guests arrive, from Oracle" |
| General-purpose AI with systemic risk / AI Act testing exclusion | Dec 20, C EU proceedings | refresher | 0 | The EU AI Act makes providers of big general-purpose models with "systemic risk" assess and reduce those risks (Art. 55); Art. 2(8) excludes research and testing before a model is on the market | "the building inspector kept off the construction site" |

## Reinforcement log

- Dec 13, Run rate, A1 Exa (ARR as "a close cousin of run rate: last month times twelve"; podcast and edition)
- Dec 13, Tokens, A2 GPT-6.3 Astra (pricing; podcast, edition and cost-per-task clip)
- Dec 13, Weights, B Anthropic Model 7 (weight security; podcast and edition)
- Dec 13, Pretraining vs post-training, B Anthropic Model 7 (delayed pretraining run; podcast and edition)
- Dec 13, Gross margin (AI), C1 Micron (adapted for a chipmaker; podcast and edition)
- Dec 13, Crypto-agility / hybrid encryption, C quick hits (lattice follow-up; podcast and edition)
- Dec 20, Weights, A1 Goodfire and B interpretability ("the weights are the model"; you need the weights to look inside; podcast, edition and activation-probes clip)
- Dec 20, Open weights vs open source, A1 Goodfire ("the cake without the recipe"; Kimi and Qwen are open-weight; podcast and edition)
- Dec 20, Remaining performance obligations (RPO / backlog), A2 Oracle ("Oracle's reservation book"; backlog fell to $638B; podcast, edition and free-cash-flow clip)
- Dec 20, HBM (high-bandwidth memory), A2 Micron ("counter space next to the stove"; sold out for 2027; podcast and edition)
- Dec 20, Gross margin (AI), A2 Micron (adapted for a chipmaker, 87%; podcast and edition)
- Dec 20, Capability thresholds and safety frameworks, B interpretability and C EU proceedings ("a tripwire, not a cliff"; podcast and edition)
- Dec 20, Tokens, B interpretability (one-line refresher: "a chunk of text, roughly a word or part of one"; podcast only)
- Dec 20, Run rate, C quick hits Databricks ("last month times twelve, from Dec 7"; edition only; the podcast said "running above $8B a year" without the term)
