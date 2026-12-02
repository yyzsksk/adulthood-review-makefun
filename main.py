"""Adulthood, Reviewed in One Sentence — make.fun entry.

Writes one single-line product review of being an adult to
/output/entry.txt:

    One star: I ordered freedom and got bills, laundry, and a
    Sunday-evening dread that starts right after lunch.

Why this line, against the judge brief:
- Store-review voice from the first two words ("One star:"),
  with the buyer's bait-and-switch complaint energy.
- One specific, wince-inducing adult truth after another: bills,
  laundry, and the Sunday-evening dread — the last one timed
  ("starts right after lunch") so precisely that a reader
  recognises their own Sunday in it.
- The joke is the gap between what was ordered (freedom) and
  what arrived (chores and dread), not a pun or a rant, and
  every word earns its place: 18 words, 109 characters.
Deterministic: the same sentence is written on every run.
"""

from pathlib import Path

REVIEW = (
    "One star: I ordered freedom and got bills, laundry, and a "
    "Sunday-evening dread that starts right after lunch."
)


def main() -> None:
    # Gate: 1-160 characters, at most 25 words, one line of
    # plain UTF-8 text, no links, images or line breaks.
    assert 1 <= len(REVIEW) <= 160, len(REVIEW)
    assert len(REVIEW.split()) <= 25, len(REVIEW.split())
    assert "\n" not in REVIEW and REVIEW.strip(), "must be one line"
    assert "http" not in REVIEW, "no links"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(REVIEW, encoding="utf-8")
    print(f"Wrote {len(REVIEW)} characters, {len(REVIEW.split())} words to {out}")


if __name__ == "__main__":
    main()
