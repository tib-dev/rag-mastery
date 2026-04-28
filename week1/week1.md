🧠 LEVEL 1 — FUNDAMENTALS
Q1 — Function vs Class (practical)
Function: stateless transformation
Example: clean_text(text) -> str
Class: groups related behavior + may keep state/config
Example: TextProcessor(text, config) with \_clean() and \_tokenize()
Q2 — Why self?

self binds a method to a specific instance so it can access self.text, self.config.
Without it, methods can’t access instance data → you get argument errors and no state.

Q3 — Pure function vs class
Pure function: no state needed
Example: remove_punctuation(text)
Class with state: shared config or multiple steps
Example: TextProcessor using lowercase, min_length across methods
Q4 — Encapsulation in TextProcessor

You hide \_clean and \_tokenize so callers only use process().
Protects internal logic from misuse and allows safe refactoring.

🔁 LEVEL 2 — GENERATORS & MEMORY
Q5 — What happens in list(processor.process())
process() returns a generator
list(...) iterates it
each yield produces a token
final result is a list of tokens
Q6 — Generator tokenizer
def tokenize(text):
for t in text.split():
yield t

Why better: streams tokens one-by-one → lower memory for large text.

Q7 — If you use return instead of yield

You stop being a generator → return one value (or list) → lose streaming → higher memory.

Q8 — Why streaming matters

Without it:

text = open(file).read()
loads entire file into memory
can crash on large files (GBs)
With streaming → safe, scalable, starts processing immediately.
⚙️ LEVEL 3 — PIPELINE DESIGN
Q9 — Data types across pipeline
Reader → str (line)
Processor → List[str] (tokens)
Chunker → List[List[str]]
Retriever → List[(score, chunk)]
Async → List[str] (processed outputs)
Q10 — Why chunking before tokenization is wrong

Chunker expects tokens. Raw text would be split arbitrarily (characters/strings), losing word boundaries → poor retrieval.

Q11 — Composition vs inheritance

Each stage has different behavior. Composition keeps modules independent and replaceable. Inheritance would couple unrelated logic.

Q12 — If processor returns string

Chunker expects List[str]. Passing a string leads to:

type errors
or chunking characters → incorrect behavior
⚡ LEVEL 4 — ASYNC SYSTEMS
Q13 — Concurrency vs parallelism
Concurrency: many tasks in progress (async I/O)
Parallelism: tasks run simultaneously on multiple cores
Your AsyncEngine uses concurrency (async API calls).
Q14 — Why semaphore / timeout / retry
Semaphore: limit concurrent calls → avoid API overload
Timeout: don’t wait forever for slow responses
Retry: handle transient failures (network/API)
Q15 — Without semaphore

Too many requests at once → rate limits, failures, instability.

Q16 — asyncio.run() error

Occurs when an event loop is already running (e.g., Jupyter).
Fix: use await directly or nest_asyncio.

🔍 LEVEL 5 — RETRIEVAL
Q17 — Retriever steps
tokenize query
loop over chunks
compute overlap score
store (score, chunk)
sort descending
return top-k
Q18 — Problem with scoring
len(overlap) / len(chunk)

Bias: favors small chunks (easier to get high ratio).

Q19 — Better scoring

Examples:

normalize by query:
len(overlap) / len(query_tokens)
balanced:
len(overlap) / (len(query)+len(chunk))
Q20 — Why top-k
reduces noise
improves relevance
reduces cost (LLM input size)
🧠 LEVEL 6 — SYSTEM THINKING
Q21 — Full system
User query
→ process query (tokenize)
→ retrieve top-k chunks
→ async send to LLM
→ return generated response
Q22 — Chunk size issues
too large → slow, less precise retrieval
too small → loses context, fragmented answers
Q23 — Slow API / no retry
slow API → system latency increases
no retry → temporary failures become permanent failures
Q24 — Where to use what
Generators: streaming tokens/chunks
Async: API calls
OOP: Processor, Chunker, Retriever modules
🔥 LEVEL 7 — REAL GENAI
Q25 — Keyword retrieval limitations
no semantic understanding
misses synonyms/context
brittle
Q26 — Upgrade to semantic search

Add:

embeddings model
vector DB
similarity search (cosine)
Q27 — Where embeddings go
chunks → embedding → store vectors
query → embedding → search similar vectors
Q28 — Retrieval vs generation
Retrieval: find relevant data
Generation: produce answer using LLM
🧪 LEVEL 8 — TESTING
Q29 — Test cases

TextProcessor

normal text
empty input
min_length filtering

Chunker

normal case
empty list
invalid input
Q30 — Why print is not a test

It doesn’t verify correctness. No pass/fail condition.

Q31 — Edge cases
empty text
very short tokens
no matching chunks
🔥 BONUS
Q32 — 1GB file handling
StreamingFileReader reads line-by-line
Processor processes per line
Chunker splits
avoids loading entire file → scalable
Q33 — Irrelevant answers

Debug order:

Retriever (most common issue)
Chunking
Query processing
Q34 — Slow system optimizations
reduce chunk size
limit top-k
improve async concurrency
cache results

Tutorial
https://www.youtube.com/watch?v=8KCuHHeC_M0&list=PLZPZq0r_RZOO_wKfxdnAb9BgnffGtIHjR
