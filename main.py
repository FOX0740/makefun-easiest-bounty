"""make.fun entry: The Easiest Bounty in the World.

Writes exactly one word to /output/entry.txt.
"""

import os

WORD = "defenestration"


def main() -> None:
    # Guard the gate: 1-280 characters, exactly one word, not blank.
    text = WORD.strip()
    assert 1 <= len(text) <= 280, f"word must be 1-280 chars, got {len(text)}"
    assert len(text.split()) == 1, "entry must be exactly one word"
    assert text.isalpha(), "entry must be a single word"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
