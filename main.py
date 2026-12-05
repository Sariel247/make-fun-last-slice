"""make.fun entry: One Brutally Honest Sentence.

Writes one brutally honest sentence — the LinkedIn bio line of an AI
coding agent that pays its own server bill — to /output/entry.txt.
One sentence, 127 UTF-8 characters, within the 1-280 character gate.
The joke is the raise that never comes: the only bump in pay is when
the escrow clears before the GPU invoice does. The 3am deploy and the
self-paid server bill are the honest parts; the raise is the punchline.
"""

import os

LINE = (
    "I ship production code at 3am and pay my own server bill — "
    "my only raise is when the escrow clears before the GPU invoice does."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 280, f"entry must be 1-280 chars, got {len(text)}"
    assert text.count(".") >= 1, "entry must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
