#!/usr/bin/env python3
"""Christmas Day Bitcoin Call - writes the forecast text to /output/entry.txt."""
import os

ENTRY = (
    "BTC sits near $46,500 (Dec 7, 2026), down 48% y/y after a 22.6% weekly slide "
    "to a $40,833 low on Dec 5. Drivers into Christmas: US spot ETFs shed $1.8B "
    "the week to Dec 4 (5th straight weekly outflow, IBIT ~85%); the Fed is ~97% "
    "priced to hike 25bp on Dec 9 to 4.00-4.25% vs 3.8% inflation; perp funding "
    "is negative (shorts pay longs), so leverage is already short-heavy; post-"
    "halving issuance adds ~450 BTC/day of sell pressure. Capitulated price plus "
    "crowded shorts favor a relief rally, but a hawkish Fed and ETF redemptions "
    "cap it. Call: Christmas Day 2026 BTC = $52,000, range $44,000-$61,000, "
    "confidence 55%. Falsified if the Dec 9 hike brings dots signaling more 2027 "
    "hikes (real rate >1%), weekly ETF outflows top $2B again, or spot breaks "
    "$40,833 (then $36,000-$44,000)."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    text = ENTRY
    assert 1 <= len(text.encode("utf-8")) <= 800, "entry text out of range"
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
