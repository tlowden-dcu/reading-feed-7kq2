# Paying to see inside AI, and the build-out's report card

Two stories this week. A startup that looks inside AI models raised a big round, and two of the companies building AI's physical backbone reported results. One is about understanding the machines; the other is about paying for them.

## Story 1: Goodfire raises $200M at $2.1B

### The deal

Goodfire, a startup that reverse-engineers AI models to understand how they work inside, raised a $200M Series C on Dec 15. NEA led it, at a $2.1B post-money valuation (per Semafor). New backers include Battery Ventures, Sound Ventures and Zanbato. Earlier investors Lightspeed, Juniper Ventures, Menlo and Salesforce Ventures also put money in (TNW, SiliconANGLE).

**The step up.** In February, Goodfire raised a $150M Series B led by B Capital at $1.25B. Going to $2.1B means the valuation rose about 68% in ten months (Unite.ai).

**Revenue:** not disclosed.

CEO and co-founder Eric Ho told Semafor (via TNW): "This is just more resources, more compute, more energy towards solving these problems."

### The OpenAI connection

In November 2026, OpenAI named Goodfire one of several outside groups embedded to examine its models before release. That means deep access to internal models and training runs. Goodfire calls this work "model forensics" (TNW, Unite.ai).

The same month, The Information reported that OpenAI explored buying Goodfire for more than $5B. That is a report, not a confirmed fact, and no deal was announced.

### What Goodfire actually does

Goodfire works on mechanistic interpretability. In plain words: it looks for "features" inside a model, meaning internal patterns tied to specific behaviors, and then changes them to see what the model does differently (SiliconANGLE). The concepts piece this week explains interpretability in full.

**You need the weights to do this.** Remember weights from Dec 7: the numbers inside a trained model, and the weights are the model. To look inside, you need them. That is why open-weight models matter here. Remember open weights from Amazon's model on Dec 7: the cake without the recipe. You get the model, not the code and data that made it. Both models Goodfire works on below, Moonshot's Kimi and Alibaba's Qwen, are open-weight, so outsiders can study them without a lab's permission.

**The product: activation probes.** When a model runs, it produces internal activity, called activations: the numbers passing between its layers before any word comes out. An activation probe (also called a runtime monitor) is a small detector that reads that activity as the model runs and flags signs of misuse or misbehavior. Flagged traffic can then go to a stronger AI judge for a closer look.

On Dec 7, Goodfire released free monitors for Moonshot's open-weight Kimi K3.1 Pro. Goodfire says they flag over 95% of misuse while adding only 1.2% extra compute on normal traffic. In an outside red-team test by FAR.AI, using 1,500 jailbreak variants, blocking flagged traffic cut universal jailbreaks from 138 to zero (Unite.ai). FAR.AI ran the test, but the figures come via Goodfire.

[visual: activation-probes]

**Other claims.** Goodfire says interpretability-guided training cut hallucinations in some models by more than half. That is a company claim.

**The big goal.** Goodfire talks about a "Human Genome Project for AI": reverse-engineering a whole large model. On Oct 26 it committed $10M to work on Alibaba's open-weight Qwen models. The first target is "interpretability scaling laws" (Unite.ai).

### Why this matters commercially

**Interpretability is becoming something labs buy.** There are now two products: outside auditing before release ("model forensics") and monitors that run alongside a model on live traffic.

**Demand from regulators and courts.** Regulators and courts are asking for outside safety checks. Four US states sued this week to force them, and the EU may open proceedings against OpenAI and Anthropic (see the week-ahead piece). A company that can show what is happening inside a model sells straight into that demand.

**Open weights open the door.** Outsiders can only look inside models whose weights they can get. Open-weight releases make an independent inspection business possible.

### The skeptic's view

- Every result above is Goodfire's own report. None has been independently verified. Revenue is not disclosed.
- Its best-known customer, OpenAI, reportedly wanted to buy it. That cuts both ways: it shows value, but a lab could also build this in house. Anthropic has its own interpretability team (more in the concepts piece).

## Story 2: Oracle and Micron report

Last week we flagged Oracle's and Micron's results as the ones to watch. Both are in. Both beat expectations. But Oracle's backlog shrank and its cash burn deepened, and Micron, while sold out of HBM for 2027, warned about demand risks.

### Oracle: fast growth, a shrinking reservation book

Oracle reported on Dec 14 for its fiscal second quarter, which ended Nov 30 (StockAnalysis, Motley Fool).

- **Revenue:** up 38% to $22.1B. That beat the $21.32B forecast and the top of Oracle's own guidance. Adjusted earnings per share were $2.04 versus $1.89 expected.
- **Cloud:** cloud infrastructure revenue up 146% to $10.04B. Total cloud up 80% to $14.3B.
- **Software:** revenue down 4%.
- **Customers named on the call:** Alphabet will rent Oracle GPU clusters for Gemini. Meta has received more than 100,000 GPUs.

**The backlog fell.** Remember Oracle's reservation book from Dec 13? RPO, or backlog, is signed contracts not yet delivered: booked, but not money yet. It stands at $638B. That is up $115B (22%) from a year earlier, but down from $664B last quarter, even though Oracle signed $42B of new cloud infrastructure contracts. Oracle did not say why. As StockAnalysis put it: "The release does not explain the drop."

CEO Clay Magouyrk: "We have a higher demand environment right now than we've actually ever seen."

### Oracle's cash: the dining room gets built first

**Free cash flow** is the cash left after running the business and paying for new buildings and equipment. Negative means more is going out than coming in.

Extend last week's reservation book: the restaurant is fully booked, but it is paying for the new dining room now, so the bank account drains until the guests arrive and pay.

Oracle's numbers:

- **Capex** (spending on buildings and equipment): $30.8B in the quarter. Oracle says early delivery of capacity pulled spending forward. The full-year plan is still $90B to $95B.
- **Operating cash flow:** $6.4B.
- **Free cash flow:** negative $24.4B, against about negative $14.4B expected.
- **The path back:** Oracle expects about negative $5B in the second half of the fiscal year, positive free cash flow by the end of fiscal 2028, and over $30B in fiscal 2029.

[visual: free-cash-flow]

**Funding.** Oracle raised $20B in stock and bonds, which it calls its final planned raise. It says it is fully funded through fiscal 2030, not counting refinancing.

**Guidance, unchanged at the top.** Third-quarter revenue growth of 36% to 40%. Full year at least $90B in revenue. Fiscal 2030 revenue of $225B or more.

**The stock** rose 3.2% after hours on results night. (A Motley Fool headline claimed a bigger weekly jump; that is a headline only and not verified.)

### Micron: record quarter, sold out, but cautious

Micron reported on Dec 17 for its fiscal first quarter, which ended Dec 3 (StockAnalysis, LetsDataScience).

- **Revenue:** a record $63.61B, up 366% from $13.64B a year earlier. Guidance had been $61.5B; analysts expected about $62.16B.
- **Earnings per share:** adjusted $39.93 versus $38.44 expected.
- **Gross margin:** adjusted 87.0%, up from 56.8% a year earlier. Remember gross margin from Dec 7: how much of each dollar is left after direct costs (for AI companies, how much goes to compute). Here, for a chipmaker, 87 cents of every revenue dollar is left after the direct cost of making the chips.
- **Prices:** DRAM prices rose about 10% from the prior quarter, and DRAM was 73% of revenue. NAND prices rose in the low 20s percent.

**HBM is sold out for 2027.** Remember HBM from Dec 13: counter space next to the stove, memory stacked right beside the AI chip so data reaches it fast. Micron says its HBM is sold out for calendar 2027, with prices and volumes finalized. It expects HBM4 shipments to pass HBM3E in early 2027, and it is sampling HBM4E.

**Next quarter:** guidance of $68.0B revenue (plus or minus $1.5B), gross margin about 87%, and earnings per share of $43.50.

**Buyback:** the board added $36B; about $19B has been repurchased since Dec 9.

**The warning.** CEO Sanjay Mehrotra named export-control licensing, data center rules and financing, and weak consumer markets as factors that "have impacted our demand outlook." NAND is hit more than DRAM. He still expects supply to stay tight through 2028 and said "industry fundamentals remain strong."

This lands the week after Nscale, which we covered on Dec 13, paused a campus for lack of financing. Micron is now naming data center financing as a demand risk too.

**The stock** closed up 7.6% on the day, then fell 4.3% after hours. It is still 31% below its June 25 high.

### What it means

**Demand is real.** Both beat. Micron is sold out of HBM for 2027. Oracle's cloud infrastructure revenue more than doubled.

**The strain is money and timing.** Oracle burned $24.4B in a quarter building capacity before customers pay. Its backlog fell for a reason it did not explain. Micron flagged data center financing as a risk to demand.

**For early-stage companies renting compute:** capacity is coming, but the companies building it are stretched. That affects pricing and how reliable supply is.

### The skeptic's view

- A backlog that shrinks while you sign $42B of new deals means something came off the books. Oracle did not say what.
- Micron's warning came alongside record numbers, so the market read it as a sign of a peak.

## The idea to keep

**Goodfire:** looking inside AI models is turning into a business, sold as audits before release and as cheap monitors on live traffic. The results so far are self-reported, and the biggest customer could build its own.

**Oracle and Micron:** AI demand is real; the strain is money and timing. Oracle is spending ahead of the guests, and both companies hinted at strain: a reservation book that shrank without explanation, and a memory maker naming financing as a risk.
