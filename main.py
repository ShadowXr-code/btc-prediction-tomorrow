#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow.

Writes one short Bitcoin price forecast for the close of Saturday,
December 6, 2026 (the day after entries close) to
$MAKEFUN_OUTPUT_DIR/entry.txt. Stdlib only, deterministic, no network.

The call: Bitcoin closes Saturday, December 6 at $55,000. The Dec 3 flush
to $50,855 liquidated $2.64B and exhausted sellers, and the bounce is
retracing toward the $55,100 resistance. Wrong if $51,000 support breaks
- then $48,000-$49,000 follows.
"""

import os

# The forecast is one definite price for the stated close, grounded in
# concrete levels (Dec 3 low $50,855, resistance $55,100, support $51,000),
# with the invalidation named so the call is a call, not a hedge.
FORECAST = (
    "Bitcoin closes Saturday, December 6 at $55,000. "
    "The Dec 3 flush to $50,855 liquidated $2.64B and exhausted sellers, "
    "and the bounce is retracing toward the $55,100 resistance. "
    "Wrong if $51,000 support breaks - then $48,000-$49,000 follows."
)


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    text = FORECAST
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == text, "read-back mismatch"


if __name__ == "__main__":
    main()
