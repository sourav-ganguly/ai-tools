# ai-tools

## LangChain

### Document Loading
- [1.DocumentLoader.ipynb](start-langchain/1.DocumentLoader.ipynb)
  - Loading PDFs with `PyPDFLoader`
  - Loading web pages with `WebBaseLoader`
  - Loading Wikipedia articles with `WikipediaLoader`

### Text Splitting
- [2.TextSplitter.ipynb](start-langchain/2.TextSplitter.ipynb)
  - Splitting PDF text into chunks with `RecursiveCharacterTextSplitter`
  - Splitting HTML from a URL by headers and enforcing a chunk size

### Setup

This project uses Python 3.14, managed with uv. Run these commands from `start-langchain`:

```sh
cd start-langchain
uv python install 3.14
uv sync --locked
uv run start-langchain
```

`.python-version` selects Python 3.14, and `pyproject.toml` requires Python 3.14
or later. `uv.lock` records the compatible dependency versions.

To refresh dependencies to the newest compatible releases:

```sh
cd start-langchain
uv lock --upgrade
uv sync --locked
uv pip check
```
