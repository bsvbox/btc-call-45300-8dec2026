#!/usr/bin/env python3
"""Call the Bitcoin number.

Writes one Bitcoin price call to /output/entry.txt: a definite price
for 00:00 UTC on 8 December 2026, plus one sentence of reasoning.

No network, no data feed, no trading. The call is a fixed string:
the reasoning was built from market facts verified on 6 December 2026
(BTC ~$43,930, crash low $40,833, $3.9B forced liquidations, 24-hour
liquidations collapsed to $677M, RSI 15).
"""

import os

CALL = (
    "$45,300 at 00:00 UTC 8 December 2026. After $3.9B of forced "
    "liquidations flushed longs into the $40,833 low, 24-hour "
    "liquidations collapsed to $677M and RSI hit 15, so exhausted "
    "sellers let Bitcoin close the week at $45,300."
)


def main() -> None:
    # Self-check against the judge's gate before writing: the entry
    # must be UTF-8 text of 1-280 characters, not only whitespace.
    if not 1 <= len(CALL) <= 280:
        raise ValueError(f"call must be 1-280 characters, got {len(CALL)}")
    if not CALL.strip():
        raise ValueError("call must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CALL)


if __name__ == "__main__":
    main()
