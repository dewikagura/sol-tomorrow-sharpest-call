#!/usr/bin/env python3
"""SOL Tomorrow: one sharp price call for 5 Dec 2026.

Writes the call to /output/entry.txt. No network, no randomness: the
call is a fixed string built from market data fetched at build time
(CoinGecko, 4 Dec 2026 ~11:40 UTC): SOL $67.08 (+4.40% 24h, range
$62.61-$70.68, 7d -8.76%), BTC $51,086 (-3.14% 24h, 7d -16.86%).
Driver: SOL's relative-strength bounce off the $62.61 low as spot
buyers absorbed the quantum-scare sell-off after the Solana
Foundation's post-quantum roadmap (mainnet target 31 Mar 2027).
"""

import os
import re

ENTRY = (
    "SOL closes tomorrow at $71. "
    "Spot buyers absorb the quantum-scare sell-off after the "
    "Foundation's March 2027 post-quantum roadmap, and a close below "
    "$62.61 proves the call wrong."
)


def main() -> None:
    text = ENTRY.strip()
    sentence_ends = re.findall(r"[.!?](?:\s|$)", text)
    assert 1 <= len(sentence_ends) <= 2, "entry must be 1-2 sentences"
    assert 1 <= len(text.encode("utf-8")) <= 300, "entry must be 1-300 chars"
    assert "$71" in text and "below" in text, "call needs a level and an invalidation"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
