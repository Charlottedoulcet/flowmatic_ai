# flowmatic-ai

Python microservice (FastAPI) that will host the AI features of Flowmatic, to be called by the Spring backend over HTTP.

Status: skeleton only (`GET /health`), not connected to the backend yet. Project architecture: [ARCHI.md](https://github.com/Charlottedoulcet/flowmatic-back/blob/dev/ARCHI.md).

## Run

```
uv run fastapi dev app/main.py
```

Docs: http://localhost:8000/docs

## Test

```
uv run pytest
```

## Lint

```
uv run ruff check .
uv run ruff format .
```
