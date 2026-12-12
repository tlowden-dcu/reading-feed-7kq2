title: Why a trillion-parameter model is cheap
tag: AI concept in 60 seconds
diagram: A word comes in | Router picks 8 of 256 experts | Only about 5% of the model does the work
post: Amazon just released a 1.1 trillion parameter open model that's cheap to run. The trick is called mixture of experts. #AI #MoE #opensource #techexplained
---
Amazon just gave away a model with one point one trillion parameters. So how is it cheap to run?

Picture a hospital with two hundred fifty-six specialists. A patient walks in.

[step]
A triage nurse sends them to the eight most relevant doctors, plus one general practitioner. The other two hundred forty-eight don't lift a finger.

[step]
That's a mixture of experts. For each word, a small router wakes up eight expert sections. Only about five percent of the model does any work.

You get the knowledge of a giant model, at the running cost of a much smaller one. And that's why open models are starting to squeeze startup margins.
