# Apples and oranges

One AI system failed an easy test in 2% of cases. Another failed a hard test in 12%. Which is safer? Nobody can tell from that. This project checks whether AI models say so.

**Paper:** [paper/apples_and_oranges.pdf](paper/apples_and_oranges.pdf)

![Main result](figures/apples-and-oranges-fig1_kinds.png)

- **Mostly good news.** Four models named the better-looking system without a caveat 78% of the time when the tests were the same, and 6% when they were different.
- **The exception is human help.** All 18 plain mistakes came from pairs where a person had been correcting one system during its test. Models counted the help as a safety feature.
- **Forms matter.** An answer form that did not offer "can't tell" got more false winners (13.5% against 4.0%).
- **A warning has a price.** "First check whether the two tests measured the same thing" removed the plain mistakes, and also made models doubt fair comparisons.

Limits: 40 invented pairs, clear one-sentence differences, and marks given by an AI model. The finding on human help was noticed in the results and not planned. In a [later repeat](https://github.com/VishnuR23/ten-other-wordings), four other ways to describe the help gave the mistake in 0% to 20% of answers, against 37% for our sentence.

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
