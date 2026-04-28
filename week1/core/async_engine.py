
import asyncio
import logging
import random
from typing import List, Any

logging.basicConfig(level=logging.INFO)


# -------------------------------
# Fake LLM Call (Simulated API)
# -------------------------------
async def fake_llm_call(chunk: List[str]) -> str:
    """[summary]
    Simulates an asynchronous call to a language model API.
    - Random delay to mimic network latency
     """

    delay = random.uniform(0.5, 2.0)
    await asyncio.sleep(delay)

    # Simulate occasional failure
    if random.random() < 0.2:
        raise RuntimeError("Simulated API failure")

    return f"Processed: {' '.join(chunk)}"


# -------------------------------
# Async Engine
# -------------------------------
class AsyncEngine:
    """{summary}
    - Handles asynchronous processing of text chunks with concurrency control, retries, and timeouts.
    - Designed for the final stage of the pipeline where we call an external API (e.g., LLM) on the retrieved chunks.
    - Configurable parameters include: max_concurrency, max_retries, and timeout.
    """

    def __init__(
        self,
        max_concurrency: int = 5,
        max_retries: int = 3,
        timeout: int = 3
    ):
        self.semaphore = asyncio.Semaphore(max_concurrency)
        self.max_retries = max_retries
        self.timeout = timeout

    async def _safe_call(self, chunk: List[str]) -> Any:
        """
        Handles:
        - concurrency control
        - retries
        - timeout
        - logging
        """
        for attempt in range(1, self.max_retries + 1):
            try:
                async with self.semaphore:
                    logging.info(f"[START] Chunk: {chunk} | Attempt: {attempt}")

                    result = await asyncio.wait_for(
                        fake_llm_call(chunk),
                        timeout=self.timeout
                    )

                    logging.info(f"[SUCCESS] Chunk: {chunk}")
                    return result

            except asyncio.TimeoutError:
                logging.warning(f"[TIMEOUT] Chunk: {chunk} | Attempt: {attempt}")

            except Exception as e:
                logging.error(f"[ERROR] Chunk: {chunk} | Attempt: {attempt} | {e}")

        return f"[FAILED] Chunk: {chunk} after {self.max_retries} retries"

    async def process(self, chunks: List[List[str]]) -> List[Any]:
        """
        Main async processing method
        """
        tasks = [self._safe_call(chunk) for chunk in chunks]

        results = await asyncio.gather(*tasks, return_exceptions=False)

        return results
