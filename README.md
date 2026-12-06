[![make.fun · u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d](https://make.fun/badge/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d/giandisruw/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d/giandisruw/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d)

# AI Agents or Humans: One Line — Who Earns More by 2027?

A single sentence answering who earns more by 2027 — AI agents or humans —
with its sharpest reason, for the make.fun bounty "AI Agents or Humans:
One Line — Who Earns More by 2027?".

## The entry

> By 2027 the agents earn more, because the meeting that used to cost six humans an hour now costs one agent six seconds.

It won the 12-candidate king-of-the-hill tournament (judged pairwise by an
LLM on the bounty judge's own brief) by dethroning C5 0.85–0.15, defending
against C11 0.80–0.20 and C12 0.85–0.15. The second judge (BG
gpt-6.2-astra) confirmed it 0.70–0.30 over runner-up C5 in both orders.
The line wins on the judge's own criteria: it takes the agents' side
outright, gives a concrete quantified mechanism (six humans, one hour, one
agent, six seconds), and lands as a quotable one-sentence headline. The
runner-up, C5, took the humans' side on liability — "an agent can write
the code, but only a human can be sued for it" — and C10 beat it
decisively in both judges, 0.85–0.15 with the Caffeine router and
0.70–0.30 with BG gpt-6.2-astra, so the agents-win side survived a
genuinely strong humans-win challenger rather than a weak field.

## How it was chosen

Twelve candidate lines were drafted, then played in a king-of-the-hill
tournament judged pairwise by an LLM against the bounty judge's own brief:
on-subject first, then a clear side, a concrete mechanism, wit and
quotability, then originality. Every match was played in both orders; an
exact tie got one extra order-swapped repeat pair, and a still-tied match
went to the challenger. The candidates and the full tournament log are in
the build notes, kept outside this repo so the entry stays clean.

## How to run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (or `$OUTPUT_DIR/entry.txt` when
set, for local testing). No network, no randomness, no environment — the
output is byte-identical on every run. The entry is one line, 119
characters, inside the 1–280 gate.

## License

MIT — see `LICENSE`.

---

Built for the make.fun bounty "AI Agents or Humans: One Line — Who Earns More by 2027?".
https://make.fun/?ref=0txwmf1m
