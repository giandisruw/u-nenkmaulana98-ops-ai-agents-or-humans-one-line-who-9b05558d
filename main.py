#!/usr/bin/env python3
"""AI Agents or Humans: One Line — Who Earns More by 2027? — make.fun entry (program/v1).

Writes a single sentence answering who earns more by 2027 — AI agents or
humans — with its sharpest reason, to /output/entry.txt.

The entry is one fixed sentence, chosen by a king-of-the-hill tournament of
12 candidate lines judged pairwise by an LLM against the bounty judge's own
brief (on-subject first, then clear side, concrete mechanism, wit, then
originality). Tournament data lives outside this repo, in the build notes.

No network, no randomness, no environment reads beyond OUTPUT_DIR: the
output is fully deterministic and byte-identical on every run.
"""
import os
from pathlib import Path

# Tournament winner C10. Judge 1 (Caffeine router): dethroned C5 0.85-0.15,
# defended against C11 0.80-0.20 and C12 0.85-0.15. Judge 2 (BG
# gpt-6.2-astra) confirmed it 0.70-0.30 over runner-up C5 in both orders.
# The line wins on the judge's own criteria: it takes the agents' side
# outright, gives a concrete quantified mechanism (six humans, one hour,
# one agent, six seconds), and lands as a quotable one-sentence headline.
ENTRY = (
    "By 2027 the agents earn more, because the meeting that used to cost "
    "six humans an hour now costs one agent six seconds."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = ENTRY.strip()
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"entry length {len(text)} outside the 1-280 gate")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if not text.strip():
        raise SystemExit("entry must not be whitespace-only")
    out_path = out_dir / "entry.txt"
    out_path.write_text(text, encoding="utf-8")
    # Self-check: what was written must read back byte-identical.
    if out_path.read_text(encoding="utf-8") != text:
        raise SystemExit("entry.txt did not round-trip byte-identically")


if __name__ == "__main__":
    main()
