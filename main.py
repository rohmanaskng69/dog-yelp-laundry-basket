#!/usr/bin/env python3
"""One star for the laundry, five for the basket it exiled me to.

A dog reviews living with its owner the Yelp way: the blanket got
washed, three years of shared smells went down the drain in a single
cycle, and the only corner of the house that still smells like the
two of them is the laundry basket. This program writes that review
to entry.txt. Same bytes every run, no network, no secrets.
"""

import os

LINE = (
    "★☆☆☆☆ He washed my blanket and deleted three years of smells in one cycle. "
    "I live in his laundry basket now — the only place that still smells like us."
)


def check_gate(line: str) -> None:
    """The grader gate: UTF-8 text, 1-199 characters, a single line.

    It also refuses whitespace-only output; on top of that this entry
    insists its star rating survives, because a Yelp review without
    stars is just a complaint.
    """
    assert 1 <= len(line) <= 199, f"line is {len(line)} chars, gate is 1-199"
    assert "\n" not in line, "the review must fit on one line"
    assert line.strip(), "the review must not be only whitespace"
    assert "★" in line, "the review must carry its star rating"


def main() -> None:
    check_gate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    os.chmod(path, 0o644)
    # Read the file back: a truncated write or a re-encoding surprise
    # should fail loudly here, in the open, not silently at grading.
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == LINE, "entry.txt is not byte-identical to LINE"
    check_gate(written)


if __name__ == "__main__":
    main()
