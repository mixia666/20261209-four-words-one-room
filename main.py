#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes one line of at most 140 characters to /output/entry.txt: a sentence
actually said out loud to a room and immediately regretted, with at most one
sentence of context before it.
"""

import os

ENTRY = (
    "The new manager asked for honest feedback and the room went quiet. "
    "I said, 'Honestly? We all had money on you being gone by Christmas.'"
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, must be 1-140"
    assert text.strip(), "entry must not be only whitespace"
    # At most one sentence of context before the quoted line: exactly two
    # sentences, and the spoken line is wrapped in single quotes.
    assert text.count(".") + text.count("?") + text.count("!") >= 2
    assert text.count("'") == 2, "spoken line must be one quoted segment"
    assert text.rstrip().endswith("'") or text.rstrip().endswith(".'"), \
        "entry must end on the spoken line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
