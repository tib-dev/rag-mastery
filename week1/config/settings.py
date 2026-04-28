from dataclasses import dataclass, asdict


@dataclass
class Settings:
    # Text processing
    lowercase: bool = True
    min_length: int = 2

    # Chunking
    chunk_size: int = 10
    overlap: int = 2

    # Retrieval
    top_k: int = 3

    # Async / LLM processing
    max_concurrency: int = 3
    max_retries: int = 3
    timeout: int = 2

    # Future extensions
    embedding_model: str = "sentence-transformers/all-MiniLM-L6-v2"
    llm_model: str = "gpt-4o-mini"

    def __post_init__(self):
        if self.min_length < 1:
            raise ValueError("min_length must be >= 1")
        if self.chunk_size <= 0:
            raise ValueError("chunk_size must be > 0")
        if self.overlap >= self.chunk_size:
            raise ValueError("overlap must be smaller than chunk_size")
        if self.top_k <= 0:
            raise ValueError("top_k must be > 0")

    def to_dict(self):
        return asdict(self)


# Global instance
app_settings = Settings()