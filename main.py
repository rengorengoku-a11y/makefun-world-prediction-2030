#!/usr/bin/env python3
"""Whose Turn — a one-line prediction about everyday life in 2030.

Entry for the make.fun bounty "Funniest One-Line World Prediction for
2030". The gate requires /output/entry.txt to hold UTF-8 text of 1 to
180 characters; the judge then compares the line pairwise for eerie
plausibility, wit, quotability, and originality.

The prediction: predictive baby monitors are a believable ordinary
detail of 2030, but the ten minutes they save get spent on the one
parental habit no technology fixes — arguing whose turn it is.
"""

from pathlib import Path

# The entry text: one line, English, SFW, 124 characters. It is plain
# ASCII, so it is also 124 UTF-8 bytes — relevant because an exact
# judge tie breaks toward the smaller text.
ENTRY = (
    "In 2030, the baby monitor will predict crying ten minutes early, "
    "giving parents ten extra minutes to argue whose turn it is."
)

OUTPUT_PATH = Path("/output/entry.txt")


def write_entry(path: Path = OUTPUT_PATH) -> None:
    """Write the prediction to ``path`` as UTF-8, creating its folder."""
    # Gate contract: 1–180 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    # The encoded form must round-trip, so the gate reads back exactly
    # the line the judge is meant to see — no trailing newline added.
    encoded = ENTRY.encode("utf-8")
    assert encoded.decode("utf-8") == ENTRY

    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(encoded)


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
