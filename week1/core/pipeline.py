from typing import Callable, List


class Pipeline:
    """Pipeline to orchestrate the text processing flow.
    - Composes the TextProcessor, Chunker, and Retriever into a cohesive pipeline.
    - Designed for easy experimentation by allowing injection of different processing and chunking functions.
    - Can be extended in the future to include additional stages (e.g., post-processing, LLM calls).
    - Focuses on modularity and separation of concerns for maintainability and scalability.
    """
    def __init__(
        self,
        process_fn: Callable[[], list],
        chunk_fn: Callable[[list], list]
    ):
        self.process_fn = process_fn
        self.chunk_fn = chunk_fn

    def run(self) -> List[List[str]]:
        tokens = list(self.process_fn())
        chunks = self.chunk_fn(tokens)
        return chunks
