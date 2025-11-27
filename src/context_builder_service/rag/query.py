from llama_index.core import VectorStoreIndex


class RAGQuery:
    """Lightweight wrapper around a VectorStoreIndex query engine."""

    def __init__(self, index: VectorStoreIndex):
        self.index = index
        self.query_engine = index.as_query_engine()

    def query(self, question: str) -> str:
        response = self.query_engine.query(question)
        return str(response)

