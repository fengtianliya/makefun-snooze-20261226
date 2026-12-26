"""A sleepy negotiation over the morning timetable."""
import os
from pathlib import Path

LINE = "Nine more minutes. Take it out of my shower. How much shower do I have left?"


def render(bargain):
    if not 1 <= len(bargain) <= 160 or not bargain.isprintable() or bargain.strip() != bargain:
        raise ValueError("Expected one printable line of at most 160 characters")
    return bargain.encode("utf-8")


def main():
    output = render(LINE)
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_bytes(output)


if __name__ == "__main__":
    main()
