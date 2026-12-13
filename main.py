"""Your Wallet's One-Line Yelp Review of Your Spending — make.fun entry.

Writes the wallet's review to /output/entry.txt.
"""

import os

ENTRY = (
    "★★☆☆☆ Since January I've paid $14.99/month for a gym he visited twice "
    "and $6.99 for Spanish lessons. He still never goes. "
    "Now he can say so fluently."
)


def main():
    # The gate wants 1-199 characters of UTF-8; fail loudly rather than
    # ship an entry the scorer would refuse.
    assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
