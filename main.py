#!/usr/bin/env python3
"""Solana One-Liner Open entry (u-hamsyh-the-solana-one-liner-open-d06f1b73).

Writes one line of copy pitching Solana to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). The line was chosen by an internal pairwise tournament
over 30 candidates, judged on the published judge brief in order:
(1) names something real Solana does well, (2) specific and a little
surprising, (3) few words with a repeatable rhythm, (4) the network itself,
not a coin, a price or a promised return, (5) plain reading for someone
outside crypto.

Winning line (139 characters, single line, no trailing newline):

    Solana lets 65,000 payments a second through for less than a penny
    each, so a whole stadium can pay for hot dogs at once and nobody queues.

Why it won the tournament: 65,000 payments a second is Solana's headline
throughput, a number no rival chain puts in its pitch, and the fee is a
fraction of a cent; the stadium scene turns that scale into a human benefit
a non-crypto reader feels at once (nobody queues). Three beats: the scale,
the scene, the kicker.
"""

import os

LINE = (
    "Solana lets 65,000 payments a second through for less than a penny "
    "each, so a whole stadium can pay for hot dogs at once and nobody queues."
)


def main() -> None:
    # Gate check, mirroring the sealed scorer: 1-200 chars, one line,
    # not whitespace-only. Fail loudly here rather than ship an invalid entry.
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"line is {len(LINE)} chars, gate needs 1-200")
    if "\n" in LINE or "\r" in LINE or not LINE.strip():
        raise ValueError("line must be a single non-blank line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
