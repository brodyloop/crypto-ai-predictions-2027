#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold prediction for crypto and AI in 2027 to
/output/entry.txt. The entry is judged on that line alone.
"""

import os

PREDICTION = (
    "In 2027, the largest stablecoin issuer will be an AI agent collective, "
    "and banks will apply to it for liquidity."
)


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(PREDICTION)
    # Read back and verify: the gate requires UTF-8 text of 1-200 chars,
    # and the judge compares exactly what is in this file.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == PREDICTION, "entry.txt does not match the prediction"
    assert 1 <= len(written) <= 200, "entry.txt outside the 1-200 char gate"
    assert written.strip(), "entry.txt is blank"


if __name__ == "__main__":
    main()
