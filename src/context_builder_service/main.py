from context_builder_service.config import settings
from context_builder_service.data_ingestion import IngestionPipeline
from context_builder_service.llm import setup_llm


def start():
    print("🚀 Starting Context Builder Service...")

    # 1. Setup Infrastructure
    try:
        setup_llm()
    except Exception as e:
        print(f"Failed to connect to Ollama: {e}")
        return

    # 2. Run the ingestion pipeline
    pipeline = IngestionPipeline()

    try:
        pipeline.ingest(str(settings.DATA_PATH))
        print("✅ Success! Ingested and indexed documents.")

        # Future: persist the index or expose it to a RAG layer.
        # from context_builder_service.vector_db import ChromaStore
        # store = ChromaStore(settings.DB_PATH)
        # store.save_index(index)
    except Exception as e:
        print(f"❌ Error during ingestion: {e}")
        raise e