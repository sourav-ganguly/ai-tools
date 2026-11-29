"""Display text from a .txt or .pdf file with `uv run main.py FILE`."""

import argparse
from pathlib import Path

from pypdf.errors import PyPdfError

from text_loader import load_pdf, load_text


def main() -> None:
    parser = argparse.ArgumentParser(description="Load and display text from a .txt or .pdf file.")
    parser.add_argument("file_path", type=Path, help="Path to a .txt or .pdf file")
    parser.add_argument("--encoding", default="utf-8", help="File encoding (default: utf-8)")
    args = parser.parse_args()

    extension = args.file_path.suffix.lower()
    if extension not in {".txt", ".pdf"}:
        parser.error("Unsupported file type. Use a .txt or .pdf file.")

    try:
        if extension == ".txt":
            documents = load_text(args.file_path, encoding=args.encoding)
        else:
            documents = load_pdf(args.file_path)
    except (OSError, UnicodeError, LookupError, ValueError, RuntimeError, PyPdfError) as error:
        parser.exit(1, f"Could not load file: {error}\n")

    print("\n\n".join(document.page_content for document in documents), end="")


if __name__ == "__main__":
    main()
