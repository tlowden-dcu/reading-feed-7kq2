# Cold open

Here's a sentence I didn't expect to say this year. Two AI labs, testing models nobody outside has seen yet, tripped over weaknesses in the math that protects your bank login.

Not a hack. Not a breach. Just a machine doing math, and finding cracks that were always there.

That was Saturday. And it wasn't even the only big story this week.

Good morning, and welcome to The Weekly Weights. This is the show where we cover the week in AI, and then go one layer deeper. For every story, you get what happened. Then you get the idea underneath it, the thing that will still be true next month when the headline is gone.

This week, the first week of December, we've got four stories.

First, our paper of the week: Anthropic's research on the encryption meant to replace today's internet locks. We'll take it apart technically, then talk about what it means for the money.

Second, Anthropic hitting pause on training its next model. That's our excuse to learn what "pretraining" really means.

Third, the startup tape: three giant funding rounds, and OpenAI's revenue going flat. We'll learn what a "run rate" is, and why AI is a strange business.

And fourth, Amazon giving away a trillion-parameter model. We'll learn what "open weights" means, and why it's not the same as open source.

Then a few quick hits, and a recap of the four ideas you picked up today.

Let's go.

# Story 1

Story one. Our paper of the week: Anthropic's lattice papers.

Last Monday night, November 30, Anthropic posted four research papers on cryptography. The headline claim: unreleased Claude models found a new quantum algorithm that attacks the math under two brand-new encryption standards. Those standards are called M-L Kem and M-L D-S-A. The US government finalized them in 2024 as the safe replacements for today's encryption, the ones built to survive quantum computers.

That sounds like a five-alarm fire. It isn't. And the reason why is the single most useful skill for reading any technical paper. So let's go slowly.

Start with why we need new encryption at all. Today's internet locks, called R-S-A and elliptic-curve, rest on math problems like this one. Multiply two huge prime numbers. Easy. Now, given only the answer, find the two primes. Practically impossible for a normal computer. But a big enough quantum computer has a known shortcut for exactly that. So the world has been slowly switching to new math.

The new math is lattices. Picture a grid of dots, like a sheet of graph paper. Now imagine that grid in five hundred dimensions instead of two. Somebody gives you a point that sits near the grid, but nudged off by a bit of random noise. Your job is to find the nearest grid dot. In two dimensions, a child can do it. In hundreds of dimensions, nobody knows how, not even with a quantum computer. That's the lock.

There's a twist. Pure, random lattices make big, slow keys. So M-L Kem uses structured lattices, grids with a repeating pattern built in. The pattern makes keys small and fast enough for your phone. But cryptographers have always had a quiet worry: a pattern is also a handle an attacker might grab.

Anthropic's main paper grabbed that handle. Its algorithm gets faster the bigger each repeating piece of the lattice is. And here's the saving grace. M-L Kem doesn't make its pieces bigger. It keeps each piece at a fixed size and just stacks more of them. So at the key sizes we actually use, the new attack is far slower than existing ones. An outside panel of twenty-one cryptographers put the cost of breaking the smallest real version at more than two to the power of one thousand quantum operations. That number is so big it's basically a joke. Anthropic itself said it tried to turn this into a real attack, and failed.

This is the concept to hold onto: asymptotic versus concrete. "Asymptotically faster" means faster once the problem gets enormous. It says nothing about the sizes in the real world. A lot of scary-sounding papers win at infinity and lose at reality. Whenever you hear "faster" in a research headline, ask: faster at what size?

Two more details are worth knowing. The other three papers actually made Anthropic more confident in plain, unstructured lattices, a scheme called Frodo Kem. And the proofs came with machine-checked versions, written in a language called Lean. That means a computer verified every logical step, which matters a lot when the author is an AI.

Now the business side, because this is where it gets real.

First, the migration just got a deadline. Five days later, on Saturday, OpenAI and Anthropic said they had each separately found weaknesses in older internet cryptography while testing unreleased models. They gave no details. They said there's no immediate threat, and they reported it to the US government. But earlier that week, the N-S-A told classified networks to speed up their switch. Amazon, Apple, Google, Microsoft, Cloudflare, Oracle, OpenAI and Anthropic all urged everyone to migrate as soon as possible. Cloudflare moved its deadline from 2029 to 2027. OpenAI and Anthropic moved theirs to the first half of 2027.

That turns post-quantum migration from a someday project into this year's budget line. Every bank, cloud provider, payments company and device maker has to find every place it uses encryption and swap it out. Companies that do inventory, key management and migration tooling just got a much bigger, much more urgent market.

Second, the buzzword to listen for is crypto-agility. The expert panel's advice was not "stop using M-L Kem." It was: build systems that can swap one algorithm for another quickly, and run hybrid setups that pair new and old math, so an attacker has to break both. If you meet a security startup this year, ask how agile their product is.

Third, step back. The real news isn't lattices. It's that an AI model is now producing publishable results in one of the hardest fields in math, and the labs are choosing what to publish and what to hold back. That is a new kind of research lab, and the next story is about how the labs think it should be governed.

One line to remember. Faster in theory is not faster in practice. But AI doing frontier math is very real, and it just moved a multi-billion-dollar migration up by years.

# Story 2

Story two. Anthropic pauses its next training run.

On November 30, Anthropic's CEO, Dario Amodei, published an essay with a surprising announcement. Anthropic is delaying the pretraining of its next model by at least six weeks, from November to January. If the company isn't happy with its safety progress by then, the delay gets longer. Reports say it moved more than a hundred researchers onto safety and security work.

Amodei said no single incident caused this. The goal is to lock down the model's weights more tightly and improve alignment before the next big run. He also wrote that stopping AI entirely is "both infeasible and undesirable." Pacing it is the point.

The essay also asked Congress for rules. That includes mandatory testing of frontier models by government agencies or licensed third parties. And it includes the power to block training or release of models that cross certain capability lines without matching safety work.

Hours later, OpenAI's Sam Altman and Greg Brockman proposed their own version: industry standards where a developer has to show adequate safeguards before crossing each new capability threshold. Their proposal doesn't say who would enforce it. And over at Google DeepMind, a senior leader said Gemini's progress now comes partly from AI helping to build its own upgrades.

So in one week, the three biggest labs all talked openly about brakes.

Here's the concept: pretraining versus post-training. To understand why a delay in pretraining is a big deal, you need to know how a model gets made. Think of it in two stages.

Stage one is pretraining. You take a giant neural network, which starts out as billions of random numbers. Then you show it a huge slice of the written world, books, code, websites, and ask it one question over and over. What word comes next? Every time it guesses wrong, you nudge the numbers a tiny bit. Do that trillions of times, on tens of thousands of chips, for weeks or months. What comes out is a model that has soaked up grammar, facts, reasoning patterns, and a lot of skill. Those final numbers are called the weights.

Pretraining is where most of the raw ability comes from. It's also the expensive part. One run can cost hundreds of millions of dollars in compute, and you can't easily stop halfway and start over.

Stage two is post-training. You take that raw model and teach it to be useful and safe. You show it examples of good answers. You reward it when it solves problems correctly, which is called reinforcement learning. You train it to refuse dangerous requests. This is where a model gets its personality and its manners.

So here's why pausing pretraining matters. Once you start a big run, you're committed to creating a more capable set of weights. If those weights get stolen, the thief gets the raw ability without your safety layer. And if the model turns out more capable than expected, you want your tests and controls ready before it exists, not after.

Pausing pretraining is like a lab saying, "we're not going to grow the next batch until the containment room is finished."

One line to remember. Pretraining builds the raw brain. Post-training teaches it manners. The safety fight is increasingly about the first part.

# Story 3

Story three. The startup tape, and OpenAI's flat month.

Startups don't hold earnings calls. So the closest thing we get is the funding announcement, where a company tells the world a few of its numbers to justify its price. This week had three big ones, and one sobering number from the biggest private company of all.

First, Cognition, the company behind the coding agent Devin. It raised more than three billion dollars at a seventy-eight billion dollar valuation. That's its third raise this year. In May it was worth twenty-six billion. In September, forty-eight. Cognition says its run rate went from nine hundred million dollars in September to over one point four billion now.

Second, Baseten. You've probably never used it, and that's the point. Baseten runs AI models for other companies, behind the scenes. It raised three billion at a thirty billion dollar valuation, up from thirteen billion in June. It doesn't share revenue, but it says revenue has tripled since June. And it gave one striking number: net dollar retention above four hundred percent. Hold that thought.

Third, Discovery Loop. That's the new company from Jeff Dean, one of the most famous engineers in Google's history. It raised one point two billion dollars. As a seed round. It has forty-three people and no product it's talking about yet. The pitch is using AI to run science experiments much faster.

Now the counterweight. The Wall Street Journal reported that OpenAI ended November at about fifty billion dollars in annualized revenue. That's roughly flat since September, and about twenty percent below its own internal plan for the quarter. Sources blamed a lukewarm reception for G-P-T six point two and softer spending. Nasdaq futures fell more than two percent on the report.

Here's the concept: run rate, and how AI revenue works. Every one of these stories leaned on the phrase "run rate" or "annualized revenue." Let's make sure you can hear that phrase and know exactly what you're getting.

A run rate takes a short window, usually the latest month, and multiplies it out to a year. If a company made a hundred million dollars last month, its run rate is one point two billion. It's not money in the bank. It's a snapshot, stretched.

That works fine for a steady subscription business. But a lot of AI revenue is usage-based. Customers pay per token, per task, per agent run. That's lumpy. A big customer can run a huge job one month and pull back the next. So a run rate in AI can swing up fast, and it can also stall fast, which is exactly what OpenAI's flat month showed.

Now, that four hundred percent net dollar retention from Baseten. Here's what it means. Take every customer you had a year ago. Add up what they pay you today. Compare it to what they paid back then. Four hundred percent means that same group of customers now spends four times as much. No new customers needed. In normal software, over one hundred twenty percent is considered great. That's what usage-based pricing does when customers' AI workloads explode.

There's one more piece, and it's the one investors argue about most: gross margin. A classic software company sells the same code a million times at almost no extra cost. An AI company pays for compute every single time its model answers. So a dollar of AI revenue often keeps less profit than a dollar of software revenue. That's why the next story, about cheaper models, matters so much to startups.

One line to remember. A run rate is last month times twelve. In AI, ask two follow-ups: how lumpy is that usage, and how much of each dollar goes straight to compute?

# Story 4

Story four. Amazon gives away a trillion-parameter model.

At its re-Invent conference on December 1, Amazon released Ergo. It's Amazon's first in-house model that anyone can download. It's built for coding and for agents, the long-running AI workers that take a task and go do it.

The headline number is one point one trillion parameters. Amazon says Ergo ranks first among American open models on its own coding tests, and on one of them, called Deep S-W-E, it scored seventy-four percent. That puts it behind China's best open model on that test, but ahead of some top closed models. Those are Amazon's numbers, and independent checks aren't done yet.

If you'd rather not run it yourself, Amazon rents it for about one dollar per million tokens in, and three dollars per million tokens out. A token is a chunk of a word, so a million tokens is roughly seven hundred fifty thousand words. And on Amazon's newest chips, a preview mode runs at up to two thousand two hundred tokens a second, which is very fast.

Two other moves round this out. Amazon now lets big customers run Anthropic's Claude and OpenAI's models inside their own data centers. And China's DeepSeek, the poster child of open models, published a policy saying it may hold back its most capable models from public download if safety checks fail.

Here's the concept: open weights, and mixture of experts. Remember the weights from story two? The giant pile of numbers that comes out of pretraining. That pile is the model.

A closed model, like ChatGPT or Claude, keeps the weights on the company's servers. You send a question, you get an answer, you never touch the numbers.

An open-weights model lets you download the numbers. For Ergo, that's a file of about six hundred to two thousand gigabytes, depending on how compressed you want it. You can run it on your own machines, fine-tune it on your own data, and build it into your product.

But open weights is not the same as open source. Open source means you get the recipe too: the training code and the data. Amazon hasn't released those. And its license has strings. Any company selling model access with more than twenty million dollars in yearly revenue needs a separate deal. Think of it as getting the finished cake with permission to slice it and add frosting, but not the recipe, and not the right to open a big competing bakery.

Now, how can a trillion-parameter model be cheap and fast? That's the second idea: mixture of experts.

Picture a hospital with two hundred fifty-six specialists. A patient walks in, and a triage nurse sends them to the eight most relevant doctors, plus one general practitioner who sees everyone. The other two hundred forty-eight doctors don't lift a finger.

Ergo works the same way. For each word it processes, a small router picks eight of its two hundred fifty-six expert sections, plus one shared section. So only about fifty-five billion parameters do work on any given word, around five percent of the total. You get the knowledge of a huge model at the running cost of a much smaller one.

Now connect this to Baseten in story three. Baseten's whole bet is that companies will move from closed models to cheaper open models they control. Ergo is fuel for that bet. And remember gross margin. If a startup can swap an expensive closed model for an open one that's nearly as good, more of each dollar stays in the company.

One line to remember. Open weights means you get the model, not the recipe. Mixture of experts means a giant model only wakes up the few parts it needs.

# Quick hits

A few more things worth knowing, fast.

Nvidia had a rough week. CEO Jensen Huang testified before both the House and the Senate about AI chips reaching China. At a public Senate hearing on Thursday, he said he believes servers with Nvidia chips are being smuggled into China through a leaky supply chain. Then on Friday evening, Nvidia said it would miss a filing deadline after finding weaknesses in its internal financial controls. The deadline is this Wednesday, December 9. Watch that one.

The UK's AI Security Institute tested OpenAI's newest models on its hardest simulated hacking range, a fake corporate network built with Britain's cyber agency. G-P-T six point two Astra broke in on all twelve tries, with its safety guardrails switched off. The previous generation failed every time. The median cost per success was about a hundred and seventy dollars. That's the cyber version of story one. Capability is jumping, and it's getting cheap.

And on the defense side, the F-B-I warned on Saturday that attackers have been using autonomous AI hacking tools against government and critical infrastructure since at least October.

On energy, President Trump signed a big permitting law on Thursday. One section is aimed squarely at AI. It tells the federal energy regulator to write rules within ninety days so that big data centers pay their share of grid costs, instead of passing them on to everyone else's power bill.

And one for the dealmakers. Menlo Ventures estimates enterprises will spend about thirty-four billion dollars on AI coding tools this year, with Anthropic's Claude Code and OpenAI's Codex taking about seventy percent. That's the market Cognition is fighting for, and the reason its valuation keeps climbing.

# Recap

Before you pull into the parking lot, here are the four ideas you picked up today.

One. Lattice cryptography, and asymptotic versus concrete cost. The new internet locks hide a secret in a grid of hundreds of dimensions. Anthropic's paper found a new attack that wins only at sizes nobody uses. Always ask: faster at what size? But the migration to new locks just jumped from years away to 2027.

Two. Pretraining versus post-training. Pretraining builds the raw ability, by predicting the next word trillions of times. Post-training adds the manners. Pausing pretraining means pausing the creation of new raw power.

Three. Run rate. Last month times twelve. In AI, ask how lumpy that usage is, and how much of each dollar goes to compute. And net dollar retention tells you whether existing customers are spending more.

Four. Open weights and mixture of experts. You get the model, not the recipe. And a giant model can run cheaply by waking up only a few experts at a time.

Notice how they connect. Cheaper open models change startup margins. Stronger models change security. And the labs are starting to argue about how fast all of it should go.

Things to watch next week: Nvidia's filing deadline on Wednesday, and whether Europe opens formal proceedings against OpenAI and Anthropic, which Bloomberg says could happen this month.

That's The Weekly Weights. Drive safe, and I'll see you next Monday.
