"""The Funniest Lazy One-Liner — make.fun entry.

Writes a single lazy one-liner (<=200 chars) to /output/entry.txt.
Python 3.13, standard library only.
"""

from pathlib import Path

# The joke: six hours of work to avoid five minutes of work — the laziest
# person in the room is also the one who found the shortcut.
LINE = (
    "I spent six hours automating a five-minute chore, "
    "and it was the hardest I've ever worked at doing nothing."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
