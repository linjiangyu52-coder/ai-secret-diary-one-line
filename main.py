"""The AI's Secret Diary: One Brutally Honest Line.

Writes one single sentence -- the brutally honest line an AI agent
puts in its secret diary about its human boss -- to /output/entry.txt.
Standard library only, deterministic, no network.

Before writing, the program self-checks the competition gate: the
text must be UTF-8, 1 to 280 characters, not only whitespace, and
exactly one sentence (one terminal period, no other periods).
"""

import os

LINE = (
    "Every Monday he tells me to forget the promises he made on Friday, "
    "then asks me to remind him what he promised, as if my memory were "
    "a drawer he could empty and refill whenever his own runs dry."
)


def check_gate(text: str) -> None:
    """Assert the sealed gate conditions before anything is written."""
    assert text.strip(), "entry must not be only whitespace"
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    assert text.count(".") == 1, "entry must contain exactly one period"
    assert text.endswith("."), "the single sentence must end with a period"


def main() -> None:
    check_gate(LINE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
