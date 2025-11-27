from pathlib import Path

from llama_index.core import VectorStoreIndex


class ChromaStore:
    """Placeholder for ChromaDB persistence logic."""

    def __init__(self, db_path: Path):
        self.db_path = db_path

    def save_index(self, index: VectorStoreIndex) -> None:
        """Persist the provided index. Implementation pending."""

    def load_index(self) -> VectorStoreIndex:
        """Load the stored index. Implementation pending."""
        raise NotImplementedError("Vector DB integration not implemented yet.")

