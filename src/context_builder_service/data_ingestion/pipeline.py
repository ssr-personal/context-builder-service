from context_builder_service.data_ingestion.components import (
    DataReader,
    DocumentChunker,
)
from llama_index.core import VectorStoreIndex


class IngestionPipeline:
    """Read, chunk, and index documents from a file path."""

    def __init__(self, reader: DataReader | None = None, chunker: DocumentChunker | None = None):
        self.reader = reader or DataReader()
        self.chunker = chunker or DocumentChunker()

    def ingest(self, file_path: str) -> VectorStoreIndex:
        documents = self.reader.read_from_file(file_path)
        return self.chunker.chunk_and_index(documents)

