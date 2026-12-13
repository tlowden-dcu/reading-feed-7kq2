# Cold open

A search engine whose customers are not people at all just got valued at seven billion dollars. It got there with fewer than ten real salespeople.

And in the same week, OpenAI said its newest model can finish a hard coding job for about four dollars. The rival model it compared against costs about fifty.

This is The Weekly Weights. I'm your host, and this is episode one of three for the week of December fourteenth. This one is about money. What happened commercially, and what it means if you work with early-stage AI companies.

# What's coming

Here's the plan for the next fifteen minutes or so.

First, Exa. It's a search engine built for AI agents instead of for humans. It just raised five hundred million dollars. We'll look at how it works under the hood, why it's growing so fast, and what a skeptic would say about the price.

Second, OpenAI's new model, G-P-T six point three Astra. The headline is not that it's smarter. The headline is what it costs to get a job done. That's a different number from the price you see on the menu, and by the end you'll know why that difference matters so much.

Then a short recap, and one idea to keep.

Let's start with search.

# Exa: the deal

So, story one. A company called Exa.

On December ninth, Exa announced a Series D round. Five hundred million dollars, at a valuation of seven billion dollars. The round was led by Menlo Ventures, with partner Matt Murphy. Fortune lists several other investors in the round too, including T-C-V, Tiger Global, Evantic Capital and Sapphire Ventures.

Now here's the part that makes people sit up. Seven months earlier, Exa raised its Series C. That was two hundred and fifty million dollars, led by a-sixteen-z, at about two point two billion dollars. So in seven months, the price roughly tripled.

One thing we don't know. The brief doesn't tell us whether that seven billion figure counts the new money or not. In investor language, whether it's pre-money or post-money. Exa hasn't said. So treat seven billion as the headline, not the precise number.

Exa was founded in twenty twenty-one by Will Bryk and Jeffrey Wang. Fortune says they were roommates at Harvard. Bryk says early investors were skeptical of a search engine for agents.

# Exa: what search for agents means

So what is search for agents, and why would anyone build it?

Think about how you use a search engine. You type a few words and get a page of blue links. It's designed around a human with eyes, and around showing that human some ads.

Now think about an AI agent. An agent is software that goes off and does a task for you. Research a market. Fix a bug. Book a trip. To do that, it has to look things up. Over and over. One task can mean dozens of searches.

The agent doesn't want blue links. It can't glance. It doesn't click ads. What it wants is the actual content of the right pages, in a form it can read and reason over straight away.

That's the new idea here. Search for agents is a search engine whose customer is a piece of software. The software wants page contents it can think with, not a list of places to go.

Exa built for that customer from the ground up.

# Exa: the technology

Now, how does it actually work? Exa does not wrap Google or Bing. It runs its own crawler, which is the program that goes out and reads the web. It runs its own embedding models. And it runs its own vector database. Two new terms there, so let's take them slowly.

Start with embeddings. An embedding model takes a piece of text, say a whole web page, and turns it into a long list of numbers. You can think of that list as an address. A point on a map. But it's not a map of places. It's a map of meaning.

Here's the clever part. Pages about similar things end up near each other on that map. Even if they share no words at all. A page about a puppy and a page about a young dog sit side by side. A page about interest rates and a page about mortgages are neighbours.

So when an agent asks a question, Exa turns the question into a point on the same map. Then it looks for the pages that sit closest to it. That's called semantic search. Search by meaning, instead of search by matching words.

The vector database is the warehouse that stores those points and finds the nearest ones fast.

Then Exa adds a second step. It re-ranks the results using both meaning and plain keywords. Keywords still matter. If you ask about a specific product name, you want that exact name. So it blends the two.

And finally, instead of a list of links, it hands back the page contents themselves, trimmed into a compact form an AI model can read directly.

Customers also get controls. They can filter by website, by keyword and by date. They can steer which parts of the web Exa crawls first. And they can trade speed against quality. A quick, cheap answer, or a slower, better one.

Menlo, the lead investor, claims Exa beats the search built into the big frontier models on quality, speed and cost. Keep in mind who's saying that. It's the investor. No one has independently tested it.

# Exa: the numbers

Now the business.

Menlo says Exa has passed one hundred million dollars in annual recurring revenue. That's A-R-R. It's a close cousin of run rate, which we covered on December seventh. Remember run rate: last month times twelve.

Menlo also says Exa grew more than ten times in each of the last three years.

Here's the caveat, and it's an important one. Exa itself does not disclose its revenue. That one hundred million dollar figure comes from the investor who just led the round. Investors have every reason to make their deals look good.

If you take the number at face value, a seven billion dollar price is roughly seventy times revenue. That's a very rich price. It only works if the growth keeps going.

How did they grow so fast? With fewer than ten fully ramped sales reps. That's what's called product-led growth. Developers find the product, sign up, plug it in and start paying, without a salesperson ever calling them. The product sells itself, one engineer at a time.

And the usage numbers back that up. Exa says more than a million developers and eight thousand companies build on it. At the Series C, seven months ago, it was about four hundred thousand developers and five thousand companies.

Menlo says about half the Fortune one hundred are customers. Named customers include Cursor, and Cognition, whose big raise we talked about last week. Fortune also names A-W-S, Firefox, Vercel and Mercor.

# Exa: beyond web pages

The other thing in this announcement is where Exa is heading. It's moving beyond web pages.

There's Exa Flights, with more than thirty-seven million scheduled flights and their live status. There's Exa for Finance, with more than two billion financial documents. There's Exa Library, with things like transit schedules, weather and live sports scores. And there's Connect, which lets customers buy premium data from other vendors through Exa's own interface.

The company has also hinted at going further. Into formats that aren't text, and into data about the physical world. That's a possible future, not a product today.

Why does this matter? Because it changes what Exa is. It's starting to look less like a search box and more like a data marketplace for agents.

Exa frames its business model this way. Customers pay for the data they need. And what customers need decides where the index grows next. Compare that with search paid for by advertising, where the real product is your attention. Exa is betting that agents don't have attention to sell. They have tasks to finish, and they'll pay for the inputs.

# Exa: what it means for you

So what does this mean if you work with early-stage AI companies?

First, search is a core input cost. Every agent startup is quietly paying for lookups. And because one task can run many searches, search for agents is billed by usage, much like the AI models themselves. When you look at a startup's costs, search belongs on the list next to the model bill.

Second, it's a dependency. If a startup's agent relies on Exa, or any search provider, that provider's pricing and quality become part of the startup's product.

Now the skeptic's view. Two points.

One. Seven billion dollars is about seventy times revenue, and that revenue figure comes only from the investor.

Two. The frontier labs ship their own built-in search. If that gets good enough, an independent search layer gets squeezed from above.

That's Exa. We're about halfway. Now let's turn to OpenAI, and to a very different kind of number.

# Astra: the launch

Story two. On December eleventh, OpenAI released G-P-T six point three Astra. It's in Chat G-P-T, in Codex, which is OpenAI's coding tool, and in the A-P-I, the interface developers use to build on the model.

Notice the timing. That's just twenty-four days after G-P-T six point two Astra came out on November seventeenth. OpenAI is now shipping roughly every month.

And the last version didn't go down well. Six point two drew sharp criticism from developers. Sam Altman said this time that OpenAI had, in his words, listened to our users.

One ground rule before we go on. Almost all the numbers in this story are OpenAI's own figures, reported by VentureBeat. I'll flag the one that comes from an independent source when we get to it.

# Astra: what changed

Let's do the headline changes first, quickly.

The price per token didn't move. Quick reminder on tokens: tokens are the unit AI is priced in. Astra costs eight dollars per million tokens going in, and forty dollars per million tokens coming out.

OpenAI says its standard and fast modes are about a quarter faster. And paying Chat G-P-T subscribers on the Plus, Pro and Business plans get three times more included usage.

There's also native audio and video. The model turns sound directly into tokens, and it encodes several video frames together instead of one by one. On a video test called L-V Bench, accuracy went up a little, from about eighty-nine and a half percent to about ninety-one percent. But the cost per answer fell from about five dollars to about twenty-six cents. Hold on to that pattern. Slightly better, dramatically cheaper. It's the theme of this whole story.

On safety, OpenAI's own ratings under its Preparedness Framework didn't change. Critical for cybersecurity. High for biological and chemical risk, and high for AI self-improvement. That last one connects to episode two this week, so keep it in your pocket.

# Astra: cost per task versus price per token

Now the big idea. Cost per task versus price per token.

Here's an analogy. Think about hiring a plumber. One plumber charges eighty dollars an hour. Another charges a hundred. The first one looks cheaper. But the first one takes five hours and comes back twice. The second one fixes it in an hour. Which one was cheaper? The second, by a long way.

The hourly rate is the meter. What you actually care about is the whole bill.

AI models work the same way. Price per token is the meter. Cost per task is the whole bill. And the whole bill depends on three things. How many tokens the model needs to get the job done. How many attempts it takes. And how long it thinks before it answers.

So a model with a more expensive meter can still be far cheaper per task. If it uses many fewer tokens, or gets it right first time, the bill comes out lower.

That's exactly the argument OpenAI is making.

On a coding test called Terminal Bench four point one, where the model has to do real work inside a computer terminal, OpenAI says Astra scored about sixty-seven percent. And it says the average task cost about four dollars and forty cents.

The comparison is Anthropic's top model, Claude Fable five point two. On the same test, OpenAI reports Fable at about sixty-six percent, at about fifty dollars per task.

So, nearly the same score. About a tenth of the cost. If those numbers hold up, that's the story.

# Astra: benchmarks and who's measuring

Which raises the question. How much should you trust those numbers?

A benchmark is a fixed set of test questions used to score models. Everyone takes the same exam, so you can compare. That's useful. But when a lab reports its own score on a benchmark, that's a claim. It becomes a fact when someone else re-runs the test and gets the same result.

Here's the independent check we do have. A group called Artificial Analysis publishes an Intelligence Index. On that index, Claude Fable five point two still narrowly leads, about sixty-five to sixty-four. But Artificial Analysis also finds Fable costs somewhere between about four point three and five point six times more per task.

So the independent number agrees on the shape. The two models are nearly tied on capability, and OpenAI is much cheaper per finished job. It just doesn't show the full tenfold gap that OpenAI's own test shows.

There are a couple of other skeptic's points.

OpenAI's price for cached input, that's text the model has already seen and can reuse, is forty cents per million tokens. That's double what Fable charges. For some workloads that reuse a lot of context, that matters.

And VentureBeat ran a survey on which platform companies use first for their agents. It showed OpenAI's share falling from about thirty-nine percent to about twenty-two percent. But the sample was small, about a hundred people, and the change wasn't statistically significant. So don't lean on it either way.

# Astra: persistent mode

One more feature, and it's a glimpse of where agents are going. OpenAI calls it persistent mode. It's in Codex and in the A-P-I.

The idea is simple. Instead of thinking for a few minutes, the model keeps working on one problem for hours. Sometimes more than a day.

Think of a student who gets to take the exam home for the weekend. Same brain, much more time.

OpenAI tested this on open math research problems. In its normal maximum-effort mode, spending about forty-four minutes per problem, it scored about sixty-seven percent. In persistent mode, averaging about thirteen hours per problem, it scored about seventy-eight and a half percent. The tests were capped at twenty-four hours.

So persistent mode trades time for accuracy. Same model, much longer working session, higher score. For a startup, that opens up a different kind of product. Not an assistant you chat with, but a worker you hand a hard problem to and check on tomorrow.

# Astra: what it means for you

So what does this mean commercially?

First, the unit that matters is cost per finished job. Not price per token. If you're judging a startup that builds on these models, ask what a finished task costs them. A tenfold gap there can decide which model they build on. It can decide whether their margins work at all.

Second, there's real pressure on Anthropic's pricing at the top end. When the top models are nearly tied on benchmarks, cost becomes the battleground.

Third, OpenAI now ships roughly monthly. For startups, that means the model underneath them can change fast. A product tuned for last month's model may behave differently on this month's. Good teams build to switch.

# Recap

Let's bring it together.

We covered two stories. Exa raised five hundred million dollars at about seven billion, roughly three times its price seven months ago. It's a search engine for agents. It turns pages into points on a map of meaning, finds the nearest ones, and hands back content a model can read. Its revenue figure comes from its investor, not from Exa, and the price is about seventy times that figure.

Then OpenAI shipped G-P-T six point three Astra, with the same price per token, and a claim that it finishes hard coding tasks for about a tenth of what Anthropic's top model costs. The independent check says the two are nearly tied on smarts, with OpenAI several times cheaper per task.

New ideas this week: search for agents and embeddings, cost per task versus price per token, persistent mode, and how to treat lab-reported benchmark scores. We built on two ideas from before: run rate, which led us to A-R-R, and tokens, the unit AI is priced in.

In episode two, we go to Anthropic, and to the question of what happens when AI starts to speed up the research that builds the next AI. In episode three, Oracle and Micron report, and we'll see whether the AI build-out is still paying its bills.

# The idea to keep

Here's the idea to keep. The price on the meter is not the bill: judge an AI product by what it costs to finish the job.

Thanks for listening to The Weekly Weights.
