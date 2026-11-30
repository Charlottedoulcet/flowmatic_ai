# flowmatic-ai

Python microservice (FastAPI) that will host the AI features of Flowmatic, called by the Spring backend over HTTP.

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
