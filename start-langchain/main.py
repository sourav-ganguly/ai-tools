"""Load a text file with `uv run main.py path/to/file.txt`."""

import argparse

from text_loader import load_text


def main() -> None:
    parser = argparse.ArgumentParser(description="Load and display a text file.")
    parser.add_argument("file_path", help="Path to the text file to load")
    parser.add_argument("--encoding", default="utf-8", help="File encoding (default: utf-8)")
    args = parser.parse_args()

    try:
        text = load_text(args.file_path, encoding=args.encoding)
    except (OSError, UnicodeError, LookupError) as error:
        parser.exit(1, f"Could not load text: {error}\n")

    print(text, end="")


if __name__ == "__main__":
    main()
