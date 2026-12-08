"""Christmas Day Bitcoin call: writes the forecast text to /output/entry.txt."""
import os

ENTRY = (
    "Bitcoin near $47,500 on 8 December is a forced-selling rebound, not a "
    "new uptrend: it bounced about 17% from the weekend low near $40,800 "
    "while U.S. spot ETFs lost $1.8 billion last week, the second-largest "
    "weekly outflow on record, led by IBIT at $1.54 billion. That mix caps "
    "rallies until ETF flows flatten, but capitulation volume, thin holiday "
    "liquidity and short covering argue against a straight slide into "
    "Christmas. Base case: outflows slow, $50,000 is reclaimed, and BTC "
    "grinds higher as holiday books thin and rebalancing bids return. Wrong if another "
    "$700 million-plus ETF outflow day prints or BTC closes below $41,000. "
    "Christmas Day 2026 call: $52,000, range $44,000-$58,000, confidence 55%."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
