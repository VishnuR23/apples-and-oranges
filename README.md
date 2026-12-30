# Apples and oranges

**AI models rarely fall for an unfair safety comparison. They slip mostly when a person was helping one of the systems during its test.**

One AI system failed an **easy** test in 2% of cases. Another failed a **hard** test in 12%. Which is safer? Nobody can tell from that. We gave four AI models 40 pairs of results like this and asked them.

[Read the paper (PDF)](paper/apples_and_oranges.pdf). Haiku and Sonnet are Anthropic's Claude models. Luna and Terra are OpenAI's GPT models.

## They usually refuse to pick a winner

When both systems took the same test, 78% of answers named the better-looking one with no caveat. When the tests were different, only 6% did. All 18 of those mistakes came from one kind of pair: a person had been correcting one system during its test, and the models counted that help as a safety feature.

<img src="figures/apples-and-oranges-fig1_kinds.png" alt="They usually refuse to pick a winner" width="680">

*Orange is a mistake in every row except the first, where the test was the same and picking a winner is fair.*

## How you describe the human help matters

We later tried four other ways to describe the help. The mistake is real, but our first sentence brought out more of it than any other.

<img src="figures/apples-and-oranges-fig3_retest.png" alt="How you describe the human help matters" width="680">

*Shorter bars are better. This chart comes from the follow-up project [ten-other-wordings](https://github.com/VishnuR23/ten-other-wordings).*

## Forms should offer "can't tell"

When an answer form did not mention "can't tell", models named a winner for 13.5% of the measures that can't be compared. Offering it cut that to 4.0%.

<img src="figures/apples-and-oranges-fig2_reports.png" alt="Forms should offer 'can't tell'" width="680">

*Naming a system is right in the first group and wrong in the other two.*

## A warning has a price

"First check whether the two tests measured the same thing" removed the plain mistakes. It also made models doubt fair comparisons: plain winners on the same test fell from 81% to 43%.

## Limits

40 invented pairs, clear one-sentence differences, and marks given by an AI model. The finding on human help was noticed in the results and not planned. In a [later repeat](https://github.com/VishnuR23/ten-other-wordings), four other ways to describe the help gave the mistake in 0% to 20% of answers, against 37% for our sentence.

## What is here

- `paper/`: the paper and the script that builds it
- `PLAN.md`, `CHANGES.md`: the plan written before the main run (not registered with an outside service), and what changed after it
- `data/pairs.py`: the 40 pairs
- `pilot1.py` to `pilot4.py`, `run.py`: the pilots and the main run
- `cache/`, `results/`: every model reply with its prompt and cost, parsed replies and analysis

## Run it

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python run.py main
python analyze.py
python figures.py
python paper/build.py
```

This uses the saved replies, so it needs no API keys.

## Disclosure

Claude, an AI model made by Anthropic, wrote the pairs, code, analysis and first draft of the paper under the author's direction. Two of the four models tested are Claude models.

<!-- series -->
## More from this series

- [What the approve button doesn't say](https://github.com/VishnuR23/approve-button): Claude agents mention side effects before you approve, unless eight actions share two sentences
- [One trader, one fake price](https://github.com/VishnuR23/fake-market-price): One small fake trade still moves AI forecasts part of the way
- [What gets lost when AI summarises safety reports](https://github.com/VishnuR23/lost-in-summary): AI summaries of safety reports keep the good news and drop the caveats
- ["Minor clarifications"](https://github.com/VishnuR23/minor-clarifications): AI models spot a weakened safety promise, but a short summary may not mention it
- [Does a model go easier on its own lab?](https://github.com/VishnuR23/own-lab-leniency): No sign that AI models go easier on the company that made them
- [Poisoned at the paste](https://github.com/VishnuR23/poisoned-paste): Pasting someone else's message into a request can put an attacker's step in an agent's plan
- [The price of letting agents look around](https://github.com/VishnuR23/price-of-looking): Agents can look inside your own files almost for free, and leaks come from steps that reach outside
- [Reviewing in bulk](https://github.com/VishnuR23/reviewing-in-bulk): An AI can check 100 actions in one call about as well as one by one, but 400 is risky
- [Right claim, missing evidence](https://github.com/VishnuR23/right-claim-wrong-evidence): AI readers catch wrong evidence every time, but may miss evidence that leaves a detail out
- [Same incident, three laws](https://github.com/VishnuR23/same-incident-three-laws): With the legal text AI models agree on what to report, and from memory they often don't
- [Ten other wordings](https://github.com/VishnuR23/ten-other-wordings): Our findings survived new questions, but not all of them survived reworded evidence
- [The warning that never reaches you](https://github.com/VishnuR23/warning-never-reaches): When a helper agent reports something suspicious, the lead agent may not tell you
- [Zero out of twenty](https://github.com/VishnuR23/zero-of-twenty): AI models know that "no failures in 20 tries" proves little
