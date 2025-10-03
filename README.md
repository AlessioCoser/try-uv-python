# Agile Quote Server

A web server that displays random Agile/XP quotes with beautiful centering.

## Production

```bash
uv sync --no-dev
uv run uvicorn src.main:app --host 0.0.0.0 --port 8000
```

## Development

### Install all dependencies
```
uv sync
```

### Run Locally

```bash
uv run uvicorn src.main:app --reload
```
Then visit: http://127.0.0.1:8000/quote
Or visit the auto-generated openapi definition: http://127.0.0.1:8000/schema

### Run test suite
```bash
uv run pytest
```

### Code formatting
```bash
uv run ruff format .
```

### Code typecheck
```bash
uv run basedpyright
```

### Pycharm config for better Dev exp
- install LSP4IJ plugin
- install Pyright plugin
  - override in the pyright project configuration the `langserver` option with the basedpyright-langserver bin from the venv
  - override in the pyright project configuration the `running mode` option with LSP4IJ
- install Ruff plugin
  - override in the ruff configuration the `LSP client` option with LSP4IJ
