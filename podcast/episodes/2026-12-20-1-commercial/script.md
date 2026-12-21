# Cold open

A company whose whole job is looking inside other people's AI models just got valued at about two billion dollars. And the same week, one of the biggest builders of AI data centers spent about twenty-four billion dollars more than it brought in. In three months.

Welcome to The Weekly Weights. This is the commercial episode for the week of December twenty-first. I'm your host, and as always, the goal is simple. Understand the technology well enough to judge the business.

# What's coming

Here's the plan for the next fifteen minutes or so.

We have two stories today. The first is a funding round. A startup called Goodfire raised two hundred million dollars to do something that sounds a bit like science fiction. It reads what's happening inside AI models. We'll cover what it actually does, why labs are paying for it, and what a skeptic would say.

The second story is a follow-up. Last week, in our week-ahead episode, we said to watch two earnings reports: Oracle and Micron. Both have now reported. So we'll go through the report card. What went well, what looks strained, and what it means if you're a young company renting compute.

Then a quick recap, and the idea to keep.

Let's start with Goodfire.

# Story one: Goodfire

So, story one. Goodfire.

On December fifteenth, Goodfire announced a two hundred million dollar Series C. The round was led by N-E-A. The valuation after the money came in was about two point one billion dollars, according to Semafor. New backers include Battery Ventures, Sound Ventures and Zanbato. Earlier investors came back too: Lightspeed, Juniper Ventures, Menlo and Salesforce Ventures.

Here's the context that makes that number interesting. In February of this year, Goodfire raised a hundred and fifty million dollars at about one and a quarter billion. So in roughly ten months, the valuation went up by about two thirds.

What does Goodfire do? It reverse-engineers AI models. It tries to figure out how they work on the inside.

That field has a name: interpretability. That's our big concept for this week, and we'll give it a full treatment in the concepts episode. For now, here's the short version. Interpretability means reading what's happening inside a model while it works, not just looking at what goes in and what comes out.

# How Goodfire looks inside

So how do you look inside a model at all?

Quick refresher first. Remember from earlier in the series: the weights are the model. A model is billions of numbers, and those numbers are the thing itself. That matters here, because to look inside a model, you need its weights. No weights, no look.

Goodfire works on what's called mechanistic interpretability. The idea is to find what it calls features. A feature is an internal pattern tied to a specific behavior. Think of it as a dial somewhere inside the model that lights up when the model is doing a particular thing. Goodfire finds those patterns, then changes them, turning them up or down, and watches what the model does differently.

That's the research side. Now the product side.

Goodfire sells something called activation probes. Let me unpack that. When a model runs, it produces internal activity. Numbers flowing from one layer to the next before any word comes out. That activity is called activations. A probe is a small detector that reads those activations as the model runs, and flags when something looks wrong. Misuse, say. Or the model misbehaving. You can think of it as a runtime monitor. It runs alongside the model, live, on real traffic.

And when a probe flags something, that traffic can be handed to a stronger AI judge for a closer look. So the probe is the cheap first screen, and the judge is the expensive second opinion.

Here's a concrete example. On December seventh, Goodfire released free monitors for a model called Kimi K-three point one Pro. That model comes from a lab called Moonshot, and it's open-weight. Quick refresher on that term, from when we talked about Amazon's model: open-weight is the cake without the recipe. You get the finished model to run and inspect, but not the full recipe for how it was made. Which is exactly what an outsider like Goodfire needs. The weights, to look inside.

Goodfire says these monitors flag over ninety-five percent of misuse. And they add only about one percent of extra compute on normal traffic. That cost number matters a lot, and we'll come back to it.

There was also an outside test. A group called FAR dot A-I ran a red-team exercise. Red-teaming means attacking a system on purpose to find its weak spots. They tried about fifteen hundred variations of jailbreaks. A jailbreak is a trick prompt that gets a model to ignore its safety rules. Without the monitors, a hundred and thirty-eight of those were what's called universal jailbreaks, tricks that work broadly. With the monitors blocking flagged traffic, that number went to zero.

One important note. FAR dot A-I ran the test, but those figures come to us through Goodfire. So treat them as company-reported.

Goodfire also says that training guided by interpretability cut hallucinations in some models by more than half. Hallucinations meaning confident, made-up answers. Again, that's Goodfire's own claim.

And there's a bigger goal. Goodfire talks about a "Human Genome Project for AI." Reverse-engineering an entire large model, end to end. In October it committed ten million dollars to studying Alibaba's open-weight Qwen models. The first target is what it calls interpretability scaling laws. In plain words: as models get bigger, how does the job of understanding them change?

# The OpenAI connection

Now, the part of this story that probably moved the valuation most.

In November, OpenAI named Goodfire as one of several outside groups embedded to examine its models before release. That's not a light-touch arrangement. It comes with deep access to internal models and to training runs. Goodfire calls this work "model forensics."

Also in November, The Information reported that OpenAI had explored buying Goodfire for more than five billion dollars. I want to be careful here. That is a report. No deal was announced, and it hasn't been confirmed. But if it's right, it tells you something. The company's best-known customer may have thought about simply owning it, at more than twice this new valuation.

Goodfire's chief executive and co-founder, Eric Ho, put the raise plainly. He told Semafor: "This is just more resources, more compute, more energy towards solving these problems."

One thing we don't know: revenue. Goodfire hasn't disclosed it.

# Why this matters commercially

So let's step back. Why would investors pay two billion dollars for this?

Three reasons.

First, interpretability is turning into something labs buy, not just study. There are now two clear products. One is outside auditing before a model is released. That's the model forensics work with OpenAI. The other is the runtime monitor, the probe that sits next to a live model.

Second, regulators and courts are starting to ask for outside safety checks. Just this week, four U-S states sued a group of AI companies, and one of the things they want is outside monitors. And in Europe, the Commission may be about to open proceedings against two frontier labs. We'll cover that in the week-ahead episode. A company that can show what's going on inside a model is selling straight into that demand.

Third, open-weight models make this business possible for outsiders. Remember, you need the weights to look inside. With an open-weight model like Kimi or Qwen, anyone can get them. With a closed model, you need the lab to let you in. Which is what OpenAI did.

And here's that cost point again. A monitor that adds about one percent of compute is something you can run on every request. A monitor that doubles your compute bill is something you run in a lab demo and then quietly turn off. If Goodfire's number holds, that's the difference between a research project and a product.

# The skeptic's view

Now, the skeptic.

Start with evidence. Almost every number in this story comes from Goodfire. The ninety-five percent detection rate. The jailbreaks going from a hundred and thirty-eight to zero. The hallucinations cut in half. None of it has been independently verified. And we have no revenue figure at all.

Then there's the customer question. Goodfire's most famous customer reportedly wanted to buy it. That's flattering. It's also a warning sign. If a lab wants this capability badly enough to buy it, it might also decide to build it in-house. And some labs already have. Anthropic has its own interpretability team. We'll hear a lot about their work in the concepts episode.

So the question for Goodfire is a classic one for a tools company. Can you stay ahead of customers who are bigger than you and could do this themselves?

If you're judging a company like this, ask three things. Does it actually have access to the weights it says it inspects? Are its results tested by someone independent? And what does it cost to run on live traffic?

That's Goodfire. Let's turn to the money behind the build-out.

# Story two: Oracle and Micron report

Story two is a follow-up. Last week, in our week-ahead episode, we flagged two earnings reports to watch: Oracle and Micron. We said they'd tell us whether the AI build-out was still on track. Here's what changed.

The one-sentence version: both beat expectations. But Oracle's backlog shrank and its cash burn got deeper. And Micron says its high-end memory is sold out for next year, but it also warned about risks to demand.

Let's take them one at a time. Oracle first.

# Oracle

Oracle reported on December fourteenth, for the quarter that ended November thirtieth.

The headline numbers were strong. Revenue was up about thirty-eight percent, to about twenty-two billion dollars. That beat what analysts expected, and it beat the top of Oracle's own forecast. Profit per share also came in ahead.

The engine was cloud infrastructure. That's Oracle renting out computing power, mostly the chips that train and run AI models. That business more than doubled. It grew about a hundred and forty-six percent, to about ten billion dollars in the quarter. Total cloud revenue was up about eighty percent. Meanwhile, Oracle's old software business shrank a little, about four percent. So the company is visibly turning into something else.

Oracle also named customers on the call. Alphabet will rent Oracle G-P-U clusters for Gemini, Google's model. And Meta has received more than a hundred thousand G-P-Us.

Oracle's chief executive, Clay Magouyrk, said: "We have a higher demand environment right now than we've actually ever seen."

# The backlog puzzle

Now the first strain. The backlog.

Quick refresher. Remember Oracle's reservation book from December thirteenth? The backlog, which Oracle reports as R-P-O, remaining performance obligations, is all the business customers have signed up for but haven't been billed for yet. Bookings on the calendar.

Oracle's reservation book now stands at about six hundred and thirty-eight billion dollars. That's up about a hundred and fifteen billion from a year ago. Good. But it's down from about six hundred and sixty-four billion just last quarter.

And here's the strange part. In that same quarter, Oracle signed about forty-two billion dollars of new cloud infrastructure contracts. So bookings went in, and the book still got smaller. That means something came off the books. Maybe a contract was cancelled, or shrunk, or re-counted. We don't know, because Oracle didn't say. One financial news site put it bluntly: the release does not explain the drop.

So hold that as an open question. The demand story is strong, but the biggest number in it moved the wrong way, and nobody has told us why.

# Cash burn and free cash flow

The second strain is cash. And here we need one new idea: free cash flow.

Free cash flow is the cash left over after you run the business and pay for new buildings and equipment. If it's negative, you're spending more than is coming in.

Let's extend last week's reservation book. Picture the restaurant. The bookings are real. But it's paying for a brand new dining room right now. So the bank account drains until the guests arrive and pay.

That's Oracle. In this one quarter, it spent about thirty-one billion dollars on buildings and equipment. Its business brought in about six billion dollars in cash from operations. So free cash flow was about negative twenty-four billion dollars. Analysts had expected something closer to negative fourteen.

Oracle says it spent early because capacity was delivered early, which pulled spending forward. Its full-year spending plan is unchanged, at around ninety to ninety-five billion dollars. And it laid out the path back. About negative five billion for the second half of this fiscal year. Positive free cash flow by the end of fiscal twenty twenty-eight. And over thirty billion dollars in fiscal twenty twenty-nine.

To pay for all this, Oracle raised about twenty billion dollars in stock and bonds. It calls that its final planned raise. It says it's fully funded through fiscal twenty thirty, not counting refinancing existing debt.

The forecast didn't change either. Oracle still expects at least ninety billion dollars of revenue this year, and at least two hundred and twenty-five billion by fiscal twenty thirty.

# Micron

Now Micron. Micron reported on December seventeenth, for the quarter that ended December third.

This was a record. Revenue was about sixty-four billion dollars. A year ago it was about fourteen billion. So revenue more than quadrupled. It also beat both Micron's own forecast and what analysts expected.

And look at the margin. Quick refresher on gross margin from December seventh: how much of each dollar is left after paying the direct cost of making the product. Micron's gross margin was about eighty-seven percent. A year ago it was about fifty-seven.

Prices tell the same story. The price of DRAM, the main working memory in computers, rose about ten percent from the quarter before. DRAM was nearly three quarters of Micron's revenue. Prices for NAND, the storage kind of memory, rose by around twenty percent.

Then the big one: H-B-M. Remember from December thirteenth: H-B-M is the counter space next to the stove. It's the very fast memory that sits right next to an AI chip, so the chip isn't kept waiting for ingredients. Micron says its H-B-M is sold out for all of calendar twenty twenty-seven. Prices and volumes are already set. And its newest generation, H-B-M four, should overtake the previous one in shipments early next year.

Micron expects next quarter to be bigger again, about sixty-eight billion dollars in revenue, with margins around the same level. And the board added thirty-six billion dollars to its share buyback. Micron has already bought back about nineteen billion dollars of stock since December ninth.

# Micron's warning

But Micron also gave a warning.

Its chief executive, Sanjay Mehrotra, named three things that, in his words, "have impacted our demand outlook." First, export-control licensing. That's government permission to sell chips abroad. Second, data center rules and financing. Third, weak consumer markets. He said these hit NAND more than DRAM.

He also said he still expects supply to stay tight through twenty twenty-eight, and that "industry fundamentals remain strong."

Notice the second item. Data center financing. Last week, in our December thirteenth episodes, we covered Nscale pausing a data center campus because it couldn't get the financing. Now Micron, which sells the memory next to AI chips, is naming financing as a demand risk. That's the same pressure showing up in a second place.

The market noticed. Micron's stock closed up about eight percent on the day, then fell about four percent after hours. It's still about thirty percent below its high from June.

The skeptic's read: when a company posts record numbers and a warning in the same breath, investors hear "this might be the peak."

# What it means for you

So what does all of this mean if you work with early-stage AI companies?

Demand is real. Both companies beat. Micron is sold out of H-B-M for next year. Oracle's cloud infrastructure more than doubled. Nobody is struggling to find customers.

The strain is money and timing. Oracle burned twenty-four billion dollars in a single quarter building capacity before customers pay for it. Its backlog fell for a reason it hasn't explained. And Micron named data center financing as a risk, right after Nscale paused a campus for lack of it.

For a startup renting compute, that cuts both ways. Capacity is coming. But the companies building it are stretched. And when builders are stretched, it can affect what you pay, and how reliably you get what you were promised.

# Recap

Let's recap.

Story one: Goodfire raised two hundred million dollars at about two point one billion. It reads what's going on inside AI models, and it sells that two ways: audits before release, and live monitors that cost about one percent extra compute. The numbers are mostly its own, revenue is undisclosed, and the reported OpenAI buyout interest is unconfirmed.

Story two: Oracle and Micron both beat. Oracle's cloud infrastructure more than doubled, but its backlog shrank without explanation and it burned about twenty-four billion dollars in a quarter. Micron set records and sold out its H-B-M for twenty twenty-seven, but flagged financing and other risks to demand.

New ideas this week: interpretability, activations, activation probes as runtime monitors, and free cash flow. Ideas we built on: weights, open weights, the reservation book of backlog, H-B-M as counter space, and gross margin.

In the concepts episode, we go deep on interpretability. And in the week-ahead episode, we look at whether Europe is about to open proceedings against OpenAI and Anthropic.

# The idea to keep

Here's the idea to keep.

A safety tool only becomes a business when it's cheap enough to leave switched on.

That's The Weekly Weights. See you in the next episode.
