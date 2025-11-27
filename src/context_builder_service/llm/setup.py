from llama_index.core import Settings as LlamaSettings
from llama_index.embeddings.ollama import OllamaEmbedding
from llama_index.llms.ollama import Ollama

from context_builder_service.llm.config import LLMConfig


def setup_llm() -> None:
    """Initialize LlamaIndex with the configured embedding + LLM models."""

    print(f"Connecting LLM at: {LLMConfig.OLLAMA_BASE_URL}")

    LlamaSettings.embed_model = OllamaEmbedding(
        model_name=LLMConfig.LOCAL_EMBED_BGE,
        base_url=LLMConfig.OLLAMA_BASE_URL,
    )

    LlamaSettings.llm = Ollama(
        model=LLMConfig.LOCAL_LLM_QWEN,
        base_url=LLMConfig.OLLAMA_BASE_URL,
    )

