# What happened commercially

Week of December 7, 2026. This is the reading edition of Episode 1.

## Post-quantum migration gets a deadline

On November 30, Anthropic posted four cryptography papers. Unreleased Claude models had found a new quantum attack on the math under ML-KEM and ML-DSA, the encryption standards the US finalized in 2024 to survive quantum computers.

The attack doesn't work at the key sizes in use. The business news is what came next:

- On Saturday, OpenAI and Anthropic said each had separately found weaknesses in older internet cryptography while testing unreleased models. They gave no details, said there was no immediate threat, and reported it to the US government.
- Earlier in the week, the NSA told classified networks to speed up their switch.
- Amazon, Apple, Google, Microsoft, Cloudflare, Oracle, OpenAI and Anthropic all urged everyone to migrate as soon as possible.
- Cloudflare moved its deadline from 2029 to 2027. OpenAI and Anthropic moved theirs to the first half of 2027.

**Why it matters:** post-quantum migration goes from a someday project to this year's budget line. Banks, clouds, payments companies and device makers must find every place they use encryption and swap it out. Inventory, key management and migration tooling just got a bigger, more urgent market.

**Word to listen for:** crypto-agility. The experts' advice was to build systems that can swap algorithms quickly and run hybrid old-plus-new setups. Ask any security startup how agile their product is.

**The bigger point:** an AI model is producing publishable results in one of the hardest fields in math, and labs are choosing what to publish and what to hold back.

## The labs talk about brakes

Anthropic's CEO, Dario Amodei, said the company is delaying pretraining of its next model by at least six weeks, from November to January, and longer if safety progress isn't good enough. Reports say over a hundred researchers moved to safety and security work.

He called stopping AI entirely "both infeasible and undesirable." The aim is pacing: tighter security on the weights and better alignment before the next run.

He also asked Congress for mandatory testing of frontier models by government or licensed third parties, and for the power to block training or release past certain capability lines.

- OpenAI's Sam Altman and Greg Brockman proposed industry standards: show adequate safeguards before crossing each capability threshold. They didn't say who would enforce them.
- A senior Google DeepMind leader said Gemini's progress now comes partly from AI helping build its own upgrades.

## The startup tape

Startups don't hold earnings calls. Funding announcements are the closest thing.

**Cognition** (the Devin coding agent) raised more than $3B at a $78B valuation, its third raise this year. It was worth $26B in May and $48B in September. Run rate: $900M in September, over $1.4B now.

**Baseten** runs AI models for other companies behind the scenes. It raised $3B at $30B, up from $13B in June. Revenue has tripled since June. Net dollar retention is above 400%.

**Discovery Loop**, Jeff Dean's new company, raised $1.2B as a seed round. It has 43 people and no public product. The pitch: use AI to run science experiments much faster.

**The counterweight:** the Wall Street Journal reported OpenAI ended November at about $50B in annualized revenue. That's roughly flat since September and about 20% below its internal plan for the quarter. Sources blamed a lukewarm reception for GPT-6.2 and softer spending. Nasdaq futures fell more than 2% on the report.

## Amazon gives away a trillion-parameter model

At re:Invent on December 1, Amazon released Ergo, its first in-house model anyone can download. It's built for coding and agents.

- 1.1 trillion parameters.
- Amazon says it ranks first among American open models on its coding tests, with 74% on Deep SWE: behind China's best open model, ahead of some top closed ones. These are Amazon's numbers; independent checks aren't done.
- Hosted price: about $1 per million tokens in, $3 per million out. A preview mode on Amazon's newest chips runs at up to 2,200 tokens a second.
- The license has strings: a company selling model access with over $20M in yearly revenue needs a separate deal.

Also: Amazon now lets big customers run Claude and OpenAI models inside their own data centers. DeepSeek published a policy saying it may hold back its most capable models from public download if safety checks fail.

**Why it matters:** Baseten's whole bet is that companies move from closed models to cheaper open ones they control. Ergo is fuel for that bet, and for startup margins.

## Quick hits

- **Nvidia:** Jensen Huang testified to the House and Senate on chips reaching China and said he believes servers with Nvidia chips are being smuggled in. On Friday, Nvidia said it would miss a filing deadline after finding weaknesses in its internal financial controls.
- **UK AI Security Institute:** GPT-6.2 Astra broke into its hardest simulated corporate network on all 12 tries, with guardrails off. The previous generation failed every time. Median cost per success: about $170.
- **FBI:** attackers have used autonomous AI hacking tools against government and critical infrastructure since at least October.
- **Energy:** a new permitting law tells the federal energy regulator to write rules within 90 days so big data centers pay their share of grid costs.
- **Coding tools:** Menlo Ventures estimates enterprises will spend about $34B on AI coding tools this year, with Claude Code and Codex taking about 70%. That's the market Cognition is fighting for.
