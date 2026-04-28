from typing import List


class Chunker:
    """Chunker for splitting token lists into overlapping chunks.
    - Input: list of tokens (list of strings)
    - Output: list of chunks (list of list of strings)
    - Configurable via `config` dict for easy experimentation
    - Designed for streaming processing in the pipeline
    - Can be easily extended with more advanced chunking techniques in the future
    - Robust error handling for invalid inputs
        - Validates that overlap is smaller than chunk size to prevent infinite loops
        - Handles edge cases like empty token lists gracefully
        - Uses a simple sliding window approach for chunking with configurable overlap

    """

    def __init__(self, config: dict):
        if config["overlap"] >= config["chunk_size"]:
            raise ValueError("overlap must be smaller than chunk_size")

        self.chunk_size = config["chunk_size"]
        self.overlap = config["overlap"]

    def chunk(self, tokens: List[str]) -> List[List[str]]:
      if not isinstance(tokens, list):
          raise ValueError("Input must be a list of strings")

      if not all(isinstance(t, str) for t in tokens):
          raise ValueError("All items must be strings")

      if not tokens:
          return []

      chunks = []
      start = 0
      step = self.chunk_size - self.overlap

      while start + self.chunk_size <= len(tokens):
          end = start + self.chunk_size
          chunks.append(tokens[start:end])
          start += step

      return chunks
