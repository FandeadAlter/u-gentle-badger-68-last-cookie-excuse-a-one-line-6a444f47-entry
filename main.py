"""One-line excuse for eating the last Christmas cookie (max 120 characters).

Writes the line to /output/entry.txt for the make.fun program harness and
prints it. The joke: the recipe's own arithmetic turns eating the last
cookie into a duty -- correcting a clerical error, not committing a theft.
"""

import os

ENTRY = "Grandma's recipe said 'makes 24,' so the 25th was a clerical error I had to eat."
MAX_CHARS = 120


def validate(entry: str) -> None:
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} characters, limit is {MAX_CHARS}")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in entry:
        raise ValueError("entry must be a single line")
    entry.encode("utf-8")  # gate requires UTF-8 text


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
