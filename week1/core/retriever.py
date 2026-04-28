from typing import List, Tuple

class Retriever:

    """Retriever for searching through text chunks.
    - Input: list of text chunks (list of list of tokens)
    - Output: list of top-k relevant chunks based on query
    - Configurable via `config` dict for easy experimentation
    - Simple scoring based on token overlap between query and chunks
    - Designed for retrieval after full data ingestion in the pipeline
    - Can be easily extended with more advanced retrieval techniques in the future
    """
    def __init__(self, chunks: List[List[str]], config: dict):
        self.chunks = chunks
        self.config = config

    def _score(self, query_tokens: set, chunk_tokens: set) -> float:
        """Simple scoring function based on token overlap."""
        if not chunk_tokens:
            return 0.0

        overlap = query_tokens & chunk_tokens
        return len(overlap) / (len(query_tokens) + len(chunk_tokens))

    def search(self, query: str) -> List[Tuple[float, List[str]]]:
        query_tokens = {w for w in query.lower().split() if len(w) > 2}

        results = []

        for chunk in self.chunks:
            chunk_tokens = set(chunk)

            score = self._score(query_tokens, chunk_tokens)

            if score > 0:
                results.append((score, chunk))

        # 🔥 Move this OUTSIDE loop
        results.sort(key=lambda x: x[0], reverse=True)

        return results[:self.config["top_k"]]
