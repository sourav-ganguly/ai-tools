"""Display text from a .txt file, .pdf file, or web URL."""

import argparse
from pathlib import Path
from urllib.parse import urlsplit

from pypdf.errors import PyPdfError

from text_loader import load_pdf, load_text, load_web


def main() -> None:
    parser = argparse.ArgumentParser(description="Display text from a .txt file, .pdf file, or web page.")
    parser.add_argument("source", help="Path to a .txt or .pdf file, or an HTTP(S) URL")
    parser.add_argument("--encoding", default="utf-8", help="File encoding (default: utf-8)")
    args = parser.parse_args()

    is_web = args.source.lower().startswith(("http://", "https://"))
    extension = Path(args.source).suffix.lower() if not is_web else ""
    if not is_web and extension not in {".txt", ".pdf"}:
        parser.error("Unsupported input. Use a .txt file, .pdf file, or HTTP(S) URL.")

    try:
        if is_web:
            if not urlsplit(args.source).hostname:
                raise ValueError("The URL must include a hostname.")
            documents = load_web(args.source)
        elif extension == ".txt":
            documents = load_text(args.source, encoding=args.encoding)
        else:
            documents = load_pdf(args.source)
    except (OSError, UnicodeError, LookupError, ValueError, RuntimeError, PyPdfError) as error:
        parser.exit(1, f"Could not load source: {error}\n")

    print("\n\n".join(document.page_content for document in documents), end="")


if __name__ == "__main__":
    main()
