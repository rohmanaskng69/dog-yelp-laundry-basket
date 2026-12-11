#!/usr/bin/env python3
"""Dog's one-line Yelp review of living with its owner.

Writes the one-line review (a washed blanket deletes three years of
smells; the dog now lives in the laundry basket, the only place that
still smells like them) to entry.txt in the output directory.
Deterministic, no network, no secrets.
"""

import os

LINE = (
    "★☆☆☆☆ He washed my blanket and deleted three years of smells in one cycle. "
    "I live in his laundry basket now — the only place that still smells like us."
)


def check_gate(line: str) -> None:
    """Gate: UTF-8 text of 1-199 characters, one line, not only whitespace."""
    assert 1 <= len(line) <= 199, f"line is {len(line)} chars, gate is 1-199"
    assert "\n" not in line, "entry must be a single line"
    assert line.strip(), "entry must not be only whitespace"
    assert "★" in line, "entry must carry its star rating"


def main() -> None:
    check_gate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    os.chmod(path, 0o644)
    # Read back so a truncated or re-encoded write fails here, not at grading.
    with open(path, encoding="utf-8") as fh:
        assert fh.read() == LINE, "entry.txt is not byte-identical to LINE"


if __name__ == "__main__":
    main()
