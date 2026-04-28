import asyncio
from week1.core.async_engine import AsyncEngine

def test_async_engine():
    engine = AsyncEngine(max_concurrency=2)

    chunks = [["ai"], ["engineer"]]

    results = asyncio.run(engine.process(chunks))

    assert len(results) == 2
