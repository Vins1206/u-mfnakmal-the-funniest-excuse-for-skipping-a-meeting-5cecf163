"""The Funniest Excuse for Skipping a Meeting.

Writes one hand-written line to /output/entry.txt (1-200 chars).

Rubric used to pick it (surprise + specificity + almost-works voice):
- "meeting about the meeting" -- relatable, but a familiar joke.
- "my calendar auto-accepted a meeting about why I have no time" -- relatable, medium surprise.
- "mandatory training on how to decline meetings, first lesson is skipping
  this one" -- sharpest surprise, fresh angle (no wifi/cat/dentist),
  and it almost works as a real corporate excuse. Winner.
"""

from pathlib import Path

EXCUSE = "Sorry, I'm in mandatory training on how to decline meetings \u2014 the first lesson is skipping this one."


def main() -> None:
    # Gate: 1-200 characters, one line, not only whitespace.
    assert 1 <= len(EXCUSE) <= 200, len(EXCUSE)
    assert "\n" not in EXCUSE and EXCUSE.strip()
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
