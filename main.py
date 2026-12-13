"""One-line product review of being human, written to the entry output."""

import os

LINE = (
    "Being human, 35 years in: tech support is my mother saying drink water, "
    "back warranty expired during a sneeze, "
    "toast earns the second star ★★☆☆☆"
)


def check(text):
    """Enforce the sealed gate: 1-180 characters, one line, non-blank."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if not 1 <= len(text) <= 180:
        raise ValueError("entry must be 1-180 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text


def main():
    output = os.environ.get("ENTRY_OUTPUT") or "/output/entry.txt"
    parent = os.path.dirname(output)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output, "w", encoding="utf-8", newline="") as handle:
        handle.write(check(LINE))


if __name__ == "__main__":
    main()
