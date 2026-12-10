"""BTC tomorrow: one exact close call, one catalyst, nothing else.

The program writes the one-line entry to /output/entry.txt when that
directory is writable, and otherwise falls back to ./entry.txt.  It also
prints the entry so a plain `python3 main.py` shows exactly what was
submitted.
"""

import os

ENTRY = (
    "BTC/USD closes tomorrow at $51,240: Friday options expiry leaves "
    "dealers short gamma above $50,000, forcing hedge buying into that close."
)
MAX_CHARS = 160


def output_path() -> str:
    """Return the preferred entry path, creating /output if possible."""
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output/entry.txt"
    except OSError:
        return "entry.txt"


def write_entry(text: str) -> None:
    """Persist the entry text, falling back to the working directory."""
    try:
        with open(output_path(), "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text + "\n")


def main() -> None:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters")
    write_entry(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
