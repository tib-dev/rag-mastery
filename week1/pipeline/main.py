import asyncio
from calendar import c

from week1.core.async_engine import AsyncEngine
from week1.core.chunker import Chunker
from week1.core.pipeline import Pipeline
from week1.core.retriever import Retriever
from week1.core.text_processor import TextProcessor
from week1.utils.path_resolver import resolve_path
from week1.utils.reader import StreamingFileReader
from week1.config.settings import app_settings

config = app_settings.to_dict()

path = resolve_path("data/sample.txt")

# Reader
reader = StreamingFileReader(path, min_length=config["min_length"])

# Components
chunker = Chunker(
config=config
)
all_chunks = []

# 🔥 Streaming pipeline
for text in reader.read():
    processor = TextProcessor(text, config=config)
    pipeline = Pipeline(processor.process, chunker.chunk)

    chunks = pipeline.run()
    all_chunks.extend(chunks)

# 🔍 Retrieval
retriever = Retriever(all_chunks, config=config)

results_search = retriever.search(
    "ai engineer"
)

if not results_search:
    print("No relevant chunks found.")
    exit()

top_chunks = [chunk for score, chunk in results_search]

# ⚡ Async Engine
engine = AsyncEngine(
    max_concurrency=config["max_concurrency"],
    max_retries=config["max_retries"],
    timeout=config["timeout"]
)

results = asyncio.run(engine.process(top_chunks))

for r in results:
    print(r)
