import re
from typing import Generator, Dict

import logging
logger = logging.getLogger(__name__)


class TextProcessor:
    """ Text Processing Module: cleaning + tokenization
    - Input: raw text string
    - Output: generator of cleaned tokens
    - Configurable via `config` dict for easy experimentation
    - Robust error handling and logging for better debugging
    - Designed for streaming processing in the pipeline
    - Cleaned text is yielded token by token to enable memory-efficient processing
    - Uses simple regex-based cleaning and whitespace tokenization for demonstration
    - Can be easily extended with more advanced NLP techniques in the future
    - Logging is added at key steps to trace the processing flow and identify bottlenecks or issues
    - Config options include:
        - `lowercase`: whether to convert text to lowercase (default: True)
        - `min_length`: minimum length of tokens to yield (default: 2)
        - `chunk_size`: size of chunks for streaming processing (default: 5)
        - `overlap`: overlap between chunks (default: 1)
        - `top_k`: number of top tokens to yield (default: 3)
    """
    def __init__(self, text: str, config: Dict):
        self.text = text
        self.config = config

    def process(self) -> Generator[str, None, None]:
        logging.info("Processing started")
        if not isinstance(self.text, str):
            raise ValueError(f"Invalid input type: {type(self.text)}")

        if not self.text.strip():
            return iter([])  # empty generator

        cleaned = self._clean()
        logging.info("Cleaning completed")

        yield from self._tokenize(cleaned)

        logging.info("Tokenization completed")

    def _clean(self) -> str:
        cleaned = re.sub(r"[^\w\s]", " ", self.text)

        if self.config.get("lowercase", True):
            cleaned = cleaned.lower()

        return cleaned.strip()

    def _tokenize(self, cleaned: str) -> Generator[str, None, None]:
        min_length = self.config.get("min_length", 1)

        for token in cleaned.split():
            if len(token) >= min_length:
                yield token
