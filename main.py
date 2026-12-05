"""make.fun entry for "Bitcoin Price Call: One Number, One Case".

One short BTC/USD forecast (at most 280 characters): a single price for
21:00 WIB on 5 December 2026, plus one brief case for that number.
Writes the forecast to /output/entry.txt and prints it.
Grounded in the market as of 4 December 2026: BTC fell roughly 12% on
3 December to about $50,800, its 90-session low, and was basing near
$52,000 on 4 December. The forecast is a modest relief bounce off that
low toward the $53,000 shelf, with the invalidation level stated.
One number, one case. This is a written prediction only: no trading,
no real money, no certainty claimed.
"""

import os

ENTRY = "BTC/USD $53,000 at 21:00 WIB, 5 Dec 2026. After the 3 Dec capitulation to ~$50,800 and a ~12% washout, sellers are exhausted and price is basing near $52,000; a relief bounce toward the $53,000 shelf is the likeliest next step. Wrong if $50,800 breaks again - then $48,000 opens."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
