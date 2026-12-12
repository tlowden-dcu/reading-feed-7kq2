# The ideas underneath

Four ideas from this week, each tied to a story.

## 1. Lattices, and asymptotic versus concrete cost

**Why new locks.** Today's internet encryption (RSA, elliptic curves) rests on problems like factoring: multiplying two huge primes is easy, recovering them from the product is practically impossible for a normal computer. A big enough quantum computer has a known shortcut. So the world is switching to new math.

**The new math.** Picture graph paper, but in 500 dimensions. You get a point near the grid, nudged off by random noise. Find the nearest grid dot. In two dimensions a child can do it. In hundreds, nobody knows how, even with a quantum computer.

**The twist.** Purely random lattices make big, slow keys. ML-KEM uses structured lattices with a repeating pattern, which makes keys small and fast enough for phones. Cryptographers always worried the pattern was a handle for attackers.

**What Anthropic found.** Its attack gets faster as each repeating piece gets bigger. ML-KEM keeps the pieces a fixed size and stacks more of them. So at real key sizes, the attack is far slower than existing ones. A panel of 21 cryptographers put breaking the smallest real version at more than 2^1000 quantum operations. Anthropic tried to make a real attack and failed.

[visual: faster-at-what-size]

**The idea to keep.** "Asymptotically faster" means faster once the problem is enormous. It says nothing about real-world sizes. Many scary papers win at infinity and lose at reality. Always ask: faster at what size?

Two extras: the other three papers raised confidence in plain unstructured lattices (FrodoKEM). And the proofs were machine-checked in Lean, so a computer verified every step. That matters when the author is an AI.

## 2. Pretraining versus post-training

**Pretraining** builds the raw ability. Start with a giant network of random numbers. Show it a huge slice of the written world and ask, over and over, what word comes next. Each wrong guess nudges the numbers. Do that trillions of times on tens of thousands of chips for weeks or months. The final numbers are the **weights**. One run can cost hundreds of millions of dollars, and you can't easily stop halfway.

**Post-training** teaches the raw model to be useful and safe: examples of good answers, rewards for solving problems correctly (reinforcement learning), training to refuse dangerous requests. This is where personality and manners come from.

[visual: pretraining-vs-post-training]

**Why a pause matters.** Starting a run commits you to creating more capable weights. Stolen weights give a thief the raw ability without your safety layer. And if the model is more capable than expected, you want tests and controls ready before it exists. It's a lab saying: we won't grow the next batch until the containment room is finished.

## 3. Run rate, net dollar retention, gross margin

**Run rate** = the latest month times twelve. $100M last month is a $1.2B run rate. It's a snapshot, stretched, not money in the bank.

[visual: run-rate]

Fine for steady subscriptions. But much AI revenue is usage-based: per token, per task, per agent run. That's lumpy. A big customer can run a huge job one month and pull back the next. So AI run rates rise fast and stall fast, as OpenAI's flat month showed.

**Net dollar retention.** Take every customer from a year ago. Compare what they pay now to what they paid then. Baseten's 400% means the same customers spend four times as much, with no new customers needed. In normal software, over 120% is great.

**Gross margin.** Classic software sells the same code a million times at almost no extra cost. An AI company pays for compute every time its model answers. So a dollar of AI revenue often keeps less profit. That's why cheaper models matter so much to startups.

**Two follow-ups for any AI run rate:** how lumpy is the usage, and how much of each dollar goes straight to compute?

## 4. Open weights and mixture of experts

**Closed model:** the weights stay on the company's servers. You send a question, you get an answer.

**Open weights:** you download the numbers. For Ergo that's a file of about 600 to 2,000 GB depending on compression. You can run it, fine-tune it, and build it in.

**Not open source.** Open source would include the recipe: training code and data. Amazon hasn't released those, and the license has strings. You get the finished cake and permission to frost it, not the recipe, and not the right to open a big competing bakery.

[visual: open-weights-vs-open-source]

**Mixture of experts.** Picture a hospital with 256 specialists. Triage sends each patient to the 8 most relevant, plus one general practitioner who sees everyone. The other 248 do nothing. Ergo works the same way: for each word, a router picks 8 of 256 expert sections plus one shared section. Only about 55B parameters work on each word, around 5% of the total. You get a huge model's knowledge at a much smaller model's running cost.

[visual: mixture-of-experts]

## How they connect

Cheaper open models change startup margins. Stronger models change security. And the labs are starting to argue about how fast all of it should go.
