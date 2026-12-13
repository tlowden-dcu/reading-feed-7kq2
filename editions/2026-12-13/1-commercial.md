# Search built for agents raises big, and OpenAI cuts the cost of a finished task

Two stories this week, and they share a theme. AI agents are becoming customers in their own right. One company sells them search. Another is trying to sell them the cheapest finished job.

## Exa: $500M at a $7B valuation

**The short version:** Exa, a search engine built for AI agents rather than people, raised $500M at a $7B valuation. That is about 3x its price seven months ago.

**The deal.** Exa announced its Series D on Dec 9. Menlo Ventures led it (partner Matt Murphy). Fortune lists TCV, Tiger Global, Evantic Capital and Sapphire Ventures in the round too (via Unite.ai and ValueAdd).

**The jump.** Seven months earlier, Exa raised a $250M Series C led by a16z at about $2.2B. The new price is about 3.2x that (ValueAdd). Whether the $7B is before or after the new money is not disclosed.

**The revenue.** Menlo says Exa has passed $100M in annual recurring revenue (ARR) and grew more than 10x in each of the last three years. Exa itself does not disclose revenue, so this is the investor's number. ARR is a close cousin of the run rate from Dec 7: last month times twelve. At $7B, Exa is valued at roughly 70x that ARR.

**How it sold.** Exa got there with fewer than 10 ramped sales reps. That is product-led growth: developers find the product, sign up and pay without a sales team in the loop. About half the Fortune 100 are customers, per Menlo (Unite.ai).

**Who uses it.** Exa says more than 1 million developers and 8,000 companies build on it, up from 400,000 developers and 5,000 companies at the Series C. Exa names Cursor and Cognition as customers. Cognition is the company whose raise we covered on Dec 7. Fortune names AWS, Firefox, Vercel and Mercor, and puts the company count at "more than 7,000" (ValueAdd).

**Who built it.** Will Bryk and Jeffrey Wang founded Exa in 2021; Fortune says they were Harvard roommates. Bryk says early Series A investors were skeptical of a search engine for agents.

**Beyond web pages.** Exa is adding data that isn't web pages (Unite.ai):

- **Exa Flights:** 37M+ scheduled flights with live status.
- **Exa for Finance:** 2B+ financial documents.
- **Exa Library:** transit schedules, weather, live sports scores.
- **Connect:** buy premium vendor data through the API.

Possible next steps it has floated: non-text formats and physical-world data.

## How search for agents works

**Who the customer is.** Search for agents is a search engine whose customer is a piece of software. A person wants a list of links to click. An agent wants the page contents themselves, in a form it can reason over.

**Its own stack.** Exa does not wrap Google or Bing. It runs its own crawler, its own embedding models and its own vector database.

**Meaning, not keywords.** Old-style search matches the words you typed. Exa organizes pages by meaning. An embedding model turns each page into a list of numbers. Think of that list as the page's address in a "meaning space". Pages about similar things land near each other, even if they share no words. Your query gets turned into a point in the same space, and the engine returns the pages nearest to it. This is semantic search.

[visual: semantic-search]

**Then it tidies up.** Exa re-ranks the results using both intent and keywords. It then returns the page contents in a compact form an AI model can read directly, not a list of blue links.

**Knobs for customers.** Customers can filter by domain, keyword and date. They can tune which parts of the web get crawled first, and trade speed against quality.

**The quality claim.** Menlo claims Exa beats the search built into frontier models on quality, speed and cost. That is an investor claim, not an independent test.

## Why Exa matters commercially

**Search becomes a metered input.** Agents look things up constantly, and a single agent task can run many searches. So search for agents is billed by usage, the same way the AI models are.

**A different business model.** Customers pay for the data they need, and those needs decide where Exa's index grows. Exa contrasts this with search paid for by advertising, which sells attention.

**For startups building agents,** search is now a core input cost and a dependency. And with flights, finance and paid vendor data, Exa looks less like a search box and more like a data marketplace.

**The skeptic's view:**

- $7B is about 70x revenue that only the investor has disclosed.
- Frontier labs ship their own built-in search. If that gets good enough, an independent search layer gets squeezed.

## GPT-6.3 Astra: the fight moves to cost per task

**The short version:** OpenAI released GPT-6.3 Astra on Dec 11. It claims Astra finishes an average hard coding task for $4.40, against about $50 for Anthropic's top model. It also adds a mode that works on one problem for up to 24 hours.

All figures below come from VentureBeat's Dec 11 report of OpenAI's own numbers, unless noted.

**The release.** Astra is out in ChatGPT, Codex and the API. That is 24 days after GPT-6.2 Astra (Nov 17). GPT-6.2 Astra drew sharp criticism from developers; Sam Altman said OpenAI "listened to our users".

**Price unchanged.** Remember tokens from Dec 7: the unit AI is priced in. Astra's API price stays at $8 per million input tokens and $40 per million output tokens. Standard and fast modes are 25% faster. ChatGPT Plus, Pro and Business get 3x more included usage.

**Native audio and video.** Sound is turned directly into tokens, and several video frames are encoded together. On the LVBench video test, accuracy rose from 89.5% to 90.6%, while cost per answer fell from $5.11 to $0.26.

**The coding headline.** On Terminal-Bench 4.1, a test of coding in a terminal, Astra scored 67.3% at $4.40 per task. Claude Fable 5.2 scored 65.8% at $49.98 per task.

**The independent check.** On the Artificial Analysis Intelligence Index, Claude Fable 5.2 still narrowly leads, 64.8 to 64.0. But Fable costs 4.3x to 5.6x more per task. This is the one comparison here not reported by OpenAI.

**Safety ratings unchanged.** Under OpenAI's Preparedness Framework, Astra stays Critical for cybersecurity, and High for bio/chem and for AI self-improvement. (More on what these frameworks are in the concepts piece.)

## The meter versus the whole bill

**Price per token is the meter.** It's on the price list, and it's fixed: so much per million tokens in, so much per million out.

**Cost per task is the whole bill.** It's what you pay to get one job finished. That depends on how many tokens the model uses, how many attempts it needs, and how long it thinks. A model with a pricier meter can still be cheaper per task if it uses far fewer tokens to finish.

**What a business cares about** is the cost of the finished job. By OpenAI's own figures, Astra is more than 10x cheaper per task than Fable on that coding test. A gap that size changes which model a startup builds on.

[visual: cost-per-task]

## Persistent mode

**What it is.** In Codex and the Responses API, persistent mode lets the model keep working on one problem for hours, sometimes more than 24. It's a long-running agent: same model, much longer working session.

**What it buys.** On open math research problems, persistent mode scored 78.5%, averaging 13.1 hours per problem. The normal max-effort mode scored 67.3%, at 44 minutes. Tests were capped at 24 hours. The trade is time for accuracy.

## A word on benchmarks

A benchmark is a fixed test set used to score models: Terminal-Bench, LVBench, the Artificial Analysis index. The catch is who runs it. Scores a lab reports about its own model are claims until others re-run them. Here, almost every number is OpenAI's. Only the Artificial Analysis index is independent, and on that one Fable still narrowly leads.

## Why Astra matters commercially

- **The unit that matters** for companies building on these models is cost per finished job, not price per token.
- **Pressure on Anthropic's top-end pricing.** Benchmark leadership is now nearly tied, so cost becomes the battleground.
- **The ground moves fast.** OpenAI ships roughly monthly. For startups, the model underneath can change quickly.

**The skeptic's view:**

- Most of the benchmark and cost-per-task numbers are OpenAI's own, not independent tests.
- OpenAI's cached-input price ($0.40 per million) is double Fable's.
- VentureBeat survey data showed OpenAI's share of primary agent-platform use falling from 39% to 22%. But the sample was small (about 100 respondents) and the change was not statistically significant.

## The idea to keep

Agents are now the customer. They buy search by the query, and they buy intelligence by the finished task. When you size up a company building on AI, don't stop at the price list. Ask what one finished job costs, all in, and whose numbers say so.
