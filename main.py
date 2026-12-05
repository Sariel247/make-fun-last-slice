"""make.fun entry for "Bitcoin Prediction Price Tomorrow".

One short Bitcoin price forecast for the close of 6 December 2026
(the day after entries close), written to /output/entry.txt and printed.

The call is $54,000: Bitcoin crashed about 12% on 4 December 2026 to near
$51,000 after quantum-encryption warnings, its lowest since August 2024.
A capitulation day like that exhausts forced selling, buyers defend the
$50,000 round level, and a partial bounce follows — but lingering fear
caps the recovery well short of the pre-crash $59,000 area.
"""

import os

FORECAST = "Bitcoin closes 6 December at $54,000. After the 4 December crash to near $51,000 on quantum-encryption fears, forced selling is exhausted and buyers defend $50,000, so a partial bounce to $54,000 follows. Wrong if the daily close breaks below $50,000, opening a slide to $48,000."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORECAST)
    print(FORECAST)


if __name__ == "__main__":
    main()
