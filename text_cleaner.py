"""Normalize whitespace in a text file using only the Python standard library."""

import argparse
import re
from pathlib import Path


def clean_text(text: str) -> str:
    """Normalize line endings and repeated whitespace."""
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def main() -> None:
    parser = argparse.ArgumentParser(description="Clean whitespace in a text file.")
    parser.add_argument("input", type=Path, help="Input text file")
    parser.add_argument("-o", "--output", type=Path, help="Optional output file")
    args = parser.parse_args()

    if not args.input.is_file():
        parser.error(f"Input file does not exist: {args.input}")

    cleaned = clean_text(args.input.read_text(encoding="utf-8"))
    if args.output:
        args.output.write_text(cleaned + "\n", encoding="utf-8")
        print(f"Saved cleaned text to {args.output}")
    else:
        print(cleaned)


if __name__ == "__main__":
    main()
