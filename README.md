# Context Builder Service

Lightweight ingestion service that reads local data, builds embeddings via Ollama for RAG workflows.

## Running

The project exposes a hatch/uv entry point called `service` (see `pyproject.toml`). run:

```bash
python 3.14
uv sync
uv run recipe-service
```

Ensure Ollama is running locally with the `LOCAL_EMBED_BGE` and `LOCAL_LLM_QWEN` models pulled.

## Roadmap

- Implement `ChromaStore.save_index/load_index`.
- Add CLI or API endpoints for triggering ingestion and serving RAG queries.
- Extend `AppSettings` to cover other data sources and remote vector stores.

