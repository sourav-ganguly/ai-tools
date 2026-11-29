"""Helpers for reading text files."""

from pathlib import Path
from langchain_core.documents import Document
from langchain_community.document_loaders import TextLoader, PyPDFLoader


# def load_text(file_path: str | Path, encoding: str = "utf-8") -> str:
#     """Read a text file and return its contents."""
#     return Path(file_path).read_text(encoding=encoding)

def load_text(file_path: str | Path, encoding: str = "utf-8") -> list[Document]:
    """Read a text file and return its contents."""
    loader = TextLoader(file_path, encoding=encoding)
    return loader.load()

def load_pdf(file_path: str | Path) -> list[Document]:
    """Read a PDF file and return its contents."""
    loader = PyPDFLoader(file_path)
    return loader.load()
