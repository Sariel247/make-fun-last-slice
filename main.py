"""One-line entry for the make.fun bounty "The One-Line Laugh-Off".

Writes a single funny line to /output/entry.txt and prints it.
The line is 86 UTF-8 characters, within the 1-200 character gate.
"""

LINE = "My to-do list has started ghosting me — I keep writing to it and it never writes back."


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
