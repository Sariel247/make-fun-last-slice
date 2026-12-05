"""make.fun entry for "The Router's Alibi".

One funny line, spoken by an overworked WiFi router, explaining why it
walked out on the whole household at exactly the wrong moment. Writes
the line to /output/entry.txt and prints it.
"""

import os

LINE = "I didn't drop you, I staged a walkout. Your meeting, the kids' cartoons, the fridge ordering milk — one router can only take so much."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
