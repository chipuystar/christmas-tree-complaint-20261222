"""The Christmas tree finally gets its one sentence on Christmas morning."""

import os

MAX_CHARACTERS = 200

LINE = (
    "I've balanced a crooked star, blinking lights, 214 ornaments and one "
    "smug cat since December 1st, and the only present under me this "
    "morning is socks\u2014for the cat."
)


def validate(line: str) -> None:
    """Refuse anything the bounty gate would refuse."""
    if not line.strip():
        raise SystemExit("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be exactly one line")
    if len(line) > MAX_CHARACTERS:
        raise SystemExit(
            f"entry line is {len(line)} characters; the limit is {MAX_CHARACTERS}"
        )


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
