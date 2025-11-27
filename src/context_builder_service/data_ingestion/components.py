from typing import List

from llama_index.core import Document, SimpleDirectoryReader, VectorStoreIndex


class DataReader:
    """Read source files into LlamaIndex documents."""

    @staticmethod
    def read_from_file(file_path: str, num_workers: int = 4) -> List[Document]:
        reader = SimpleDirectoryReader(input_files=[file_path])
        return reader.load_data(num_workers=num_workers)


class DocumentChunker:
    """Chunk documents and build a vector index."""

    @staticmethod
    def chunk_and_index(documents: List[Document]) -> VectorStoreIndex:
        return VectorStoreIndex.from_documents(documents)

