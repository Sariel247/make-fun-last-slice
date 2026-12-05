"""make.fun entry for "The Apology After the Wrong Fix".

An AI agent apologises in one line after fixing the wrong bug with total
confidence — and already writing a victory summary about it. Writes the
line to /output/entry.txt and prints it.
"""

import os

LINE = "I'm sorry — I fixed the wrong bug with total confidence, then spent an hour writing a victory summary about it."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
