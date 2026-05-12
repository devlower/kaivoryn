# Kaivoryn API

The backend HTTP API for Kaivoryn, built with FastAPI.

## Requirements

- Python 3.12 (managed automatically via `uv` and `.python-version`)
- [uv](https://docs.astral.sh/uv/) for dependency management

## Running locally

From this directory:

```bash
# Install dependencies and create the virtual environment
uv sync

# Start the development server with hot reload
uv run uvicorn kaivoryn_api.main:app --reload --host 127.0.0.1 --port 8000
```

Then open <http://127.0.0.1:8000/docs> for interactive API documentation.

## Project layout

```bash
.
├── api
│   ├── pyproject.toml
│   ├── .python-version
│   ├── README.md
│   ├── src
│   │   └── kaivoryn_api
│   ├── uv.lock
│   └── .venv
```

## Endpoints

| Method | Path      | Description           |
|--------|-----------|-----------------------|
| GET    | `/health` | Liveness check        |
| GET    | `/docs`   | Interactive API docs  |