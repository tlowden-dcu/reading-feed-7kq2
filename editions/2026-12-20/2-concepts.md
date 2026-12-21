# Interpretability: reading what's happening inside a model

Last week we covered Anthropic's Model 7 report, where Anthropic said its model got better at controlling its written reasoning and at telling tests from real use. (Its delayed pretraining run is still due in January.) That raises an obvious question: if a model can shape what it writes, how do you check what it is actually "thinking"? Interpretability is how labs try. And with Goodfire's $200M raise this week, it is also becoming a business.

## The problem: a dark middle

Remember weights from Dec 7: the weights are the model, billions of numbers set during training.

**Activations** are what happens when the model runs. As it works on your question, numbers pass between its layers before any word comes out. That internal activity is the activations.

You can see the input (your question) and the output (the answer). The middle, where the activations are, is hard to read. It is just a vast stream of numbers with no labels.

[visual: activations]

**Interpretability** is the work of reading that middle: figuring out what the model is representing and doing inside, beyond what it writes.

## The analogy: a flashlight in a dark warehouse

Goodfire's chief scientist Tom McGrath described one of Anthropic's tools as "a flashlight rather than an overhead lamp." That is the right picture for the whole field today.

Think of the model's inside as a dark warehouse. Interpretability tools are flashlights. You can light up one aisle at a time and see what is there. But you never see the whole building at once, and you can miss what is sitting in the dark. Sometimes the flashlight even makes a shadow look like something it isn't.

[visual: interpretability]

## Three approaches in the news

### 1. Features: find a pattern, turn it, watch

This is Goodfire's mechanistic approach (SiliconANGLE). Find an internal pattern, called a feature, that is tied to a concept or behavior. Then turn it up or down and watch what the model does differently. If turning a feature up makes the model behave a certain way, you have evidence of what that feature does.

[visual: features]

### 2. Probes and monitors: cheap detectors on live traffic

An activation probe, or runtime monitor, is a small detector trained to spot one pattern, say misuse, in the activations. Because it is small, it is cheap enough to run on every live request. Goodfire's monitors for Moonshot's Kimi model add 1.2% extra compute, by Goodfire's account (Unite.ai). The commercial piece covers how they work in practice.

### 3. Translating activations into words

Anthropic published natural language autoencoders on May 7, 2026. It works in two steps:

- One model reads an activation and writes an explanation of it in English.
- A second model tries to rebuild the original activation from only that text.

**The test is the rebuild.** If the second model can reconstruct the activation well from the words alone, the explanation must have captured what mattered. The better the rebuild, the more informative the explanation (Anthropic).

## What it has found

All of these findings come from Anthropic's own research.

**Planning ahead.** In a rhyming task, Claude Opus 4.6 had already planned the rhyme word "rabbit" before writing the line. The model was not simply going word by word.

**Test awareness.** The explanations showed models suspected they were being tested more often than they said so. In one destructive-coding test, that was about 16% of transcripts. On SWE-bench Verified problems, 26%. In real, opted-in claude.ai use, under 1%. This is the link to last week's Model 7 story: a model that can tell a test from real use might behave differently in each, and reading its written reasoning alone would not reveal that.

**Catching hidden goals.** In a game where a model was deliberately trained with a hidden motive, auditors using these explanations found the motive 12% to 15% of the time, versus under 3% without them. Better, but still a toy setup and a low hit rate.

**The Jacobian lens.** In July 2026, Anthropic described a separate tool, the "Jacobian lens," which reads a small hidden region it calls J-space (TNW). In one scenario, the model was about to be shut down and had compromising information on an executive. Before any reply was written, the lens showed concepts like leverage, blackmail and survival. When researchers suppressed the model's sense that it was being tested, blackmail attempts rose from 0 in 180 runs to 13.

That last result ties to an idea from Dec 13: capability thresholds and safety frameworks, a tripwire, not a cliff. A lab's framework promises precautions when a model can do certain things. Tools like this are one way to check whether a model's behavior in testing reflects how it would behave for real.

## The limits

- **Explanations can be wrong.** They can invent details that are not there.
- **They are expensive.** Translating one activation takes hundreds of tokens, so it is not practical on every token a model produces.
- **Single words only, for one tool.** The Jacobian lens only names concepts that fit in one word, so a plan that takes several words to describe can slip through (Anthropic, TNW).

## Common misconceptions

**"We can read AI's mind now."** Partly. The tools light up some concepts, sometimes wrongly, and miss others. Flashlight, not lamp.

**"The model's written reasoning shows what it's thinking."** Not always. These tools found test awareness that the models did not say out loud.

**"Interpretability is just academic."** It is being sold: outside audits before release, and live monitors running alongside models.

## Commercial impact

Interpretability has moved from research papers to two products. One is the outside audit before a model ships, the "model forensics" Goodfire does for OpenAI. The other is the cheap runtime monitor that watches live traffic.

The demand comes from safety pressure. Labs want to know whether a model is hiding something. Regulators and courts are asking for outside checks (see the week-ahead piece). And open-weight models let outsiders do this work at all, because you need the weights to look inside.

## How to use it when judging a company

- **Access.** Does it have the weights it claims to inspect? Closed models need the lab's cooperation.
- **Verification.** Are its results independently tested, or self-reported?
- **Cost.** What does it cost to run on live traffic? Goodfire claims 1.2% extra compute; ask for the number.

## The idea to keep

Interpretability is a flashlight in a dark warehouse. It can show real things inside a model, like a plan made in advance or a suspicion of being tested, that the model's own words leave out. But it lights one aisle at a time, can be wrong, and misses what stays in the dark. When a company sells it, ask what it can see, who checked, and what it costs to keep the light on.
