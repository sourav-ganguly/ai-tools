# LangChain

## Setup

This project uses Python 3.14, managed with uv.

```sh
uv python install 3.14
uv sync --locked
uv run start-langchain
```

`.python-version` selects Python 3.14, and `pyproject.toml` requires Python 3.14
or later. `uv.lock` records the compatible dependency versions.

To refresh dependencies to the newest compatible releases:

```sh
uv lock --upgrade
uv sync --locked
uv pip check
```
