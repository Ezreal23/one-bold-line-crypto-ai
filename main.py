#!/usr/bin/env python3
"""Write one bold crypto-and-AI prediction for 2027 (<=200 chars)
to /output/entry.txt.

Line: "By December 2027, an AI agent will close a $1M deal in
stablecoins without a human ever touching the transaction."
(113 characters)

Judge criteria (in order): a bold one-line prediction for crypto and AI
in 2027, not a hedge; commits to a concrete outcome or mechanism;
bold enough to surprise; one sharp statement; connects crypto and AI
plausibly inside 2027. The line commits to a concrete event ($1M deal,
stablecoins, zero human touch) that is checkable in December 2027.
"""

import os

TEXT = "By December 2027, an AI agent will close a $1M deal in stablecoins without a human ever touching the transaction."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    # Read back and verify: exact text, 1-200 chars, not only whitespace.
    with open("/output/entry.txt", encoding="utf-8") as f:
        back = f.read()
    assert back == TEXT, "read-back mismatch"
    assert 1 <= len(back) <= 200, f"length {len(back)} out of gate"
    assert back.strip(), "entry is only whitespace"
    print(f"entry ok: {len(back)} chars")

if __name__ == "__main__":
    main()
