# LangChain

Learning project for LangChain document loading and text splitting.

## Setup

This project uses Python 3.14, managed with uv.

```sh
uv python install 3.14
uv sync --locked
uv run start-langchain resume.pdf
```

`.python-version` selects Python 3.14, and `pyproject.toml` requires Python 3.14
or later. `uv.lock` records the compatible dependency versions.

To refresh dependencies to the newest compatible releases:

```sh
uv lock --upgrade
uv sync --locked
uv pip check
```

## Notebooks

### `1.DocumentLoader.ipynb`

Load documents from different sources:

- Plain text files with `TextLoader`
- PDFs with `PyPDFLoader` (e.g. `resume.pdf`)
- Web pages and Wikipedia articles

### `2.TextSplitter.ipynb`

Split loaded documents and data into smaller chunks:

- **PDF** — split `resume.pdf` pages with `RecursiveCharacterTextSplitter` (chunk size 500, overlap 50).
- **HTML from a URL** — split a web page by `h1`–`h4` headers with `HTMLHeaderTextSplitter`, then further split long sections with `RecursiveCharacterTextSplitter` (chunk size 500, overlap 50).
- **JSON** — fetch the LangChain OpenAPI spec from `https://api.smith.langchain.com/openapi.json` and split it with `RecursiveJsonSplitter` (max chunk size 300). `create_documents` returns the chunks as LangChain `Document` objects, and the first 3 are printed in a loop.

### `3.Embedding.ipynb`

Convert text into a vector embedding:

- Load environment variables with `load_dotenv`.
- Expose `OPENAI_API_KEY` in the environment.
- Create `OpenAIEmbeddings` with the `text-embedding-3-large` model.
- Embed a sample query with `embed_query`.
- Create a Chroma vector store from documents with `Chroma.from_documents`.

## CLI

`start-langchain` displays text from a `.txt` file, a `.pdf` file, or an HTTP(S) URL:

```sh
uv run start-langchain transcript.txt
uv run start-langchain resume.pdf
uv run start-langchain https://example.com
```

Use `--encoding` to specify the file encoding for `.txt` files (default: `utf-8`).
