"""Offline entry for u-mellow-orca-60-1687-one-line-you-say-to-your-alarm-81f1f64a."""
import os
from pathlib import Path

LINE = "Give me nine more minutes. Take it out of my shower. How much shower do I have left?"


def main():
    if not 1 <= len(LINE) <= 160 or not LINE.isprintable() or LINE.strip() != LINE:
        raise ValueError("Expected one printable line of at most 160 characters")
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
