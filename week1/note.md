Q10 (Practical)

Design a system:

StreamingFileReader → Chunker → Processor

Why is streaming important in real AI systems?

⚡ LEVEL 4 — ASYNC SYSTEMS (Day 4)
Q11

Explain:

👉 Difference between:

concurrency
parallelism
Q12 (Critical)

Why is this error happening?

asyncio.run() cannot be called from a running event loop

When does it happen?

Q13 (Design Thinking)

Why do we use:

semaphore
timeout
retry

in LLM systems?

Explain in real-world terms.

Q14 (Practical Design)

Design an async system for:

1000 chunks → LLM API

What problems will happen without:

concurrency control
retry logic
🔍 LEVEL 5 — RETRIEVAL SYSTEM (Day 5)
Q15

Explain:

👉 What is the role of a retriever in RAG systems?

Q16 (Core Concept)

What is wrong with this scoring idea?

score = len(overlap) / len(chunk)

What bias does it introduce?

Q17 (Practical)

Design a scoring system that:

takes query + chunk
returns relevance score between 0 and 1
Q18

Why do we use:

top-k retrieval
ranking

instead of returning all chunks?

🧠 LEVEL 6 — SYSTEM DESIGN (VERY IMPORTANT)
Q19

Design full pipeline:

User Query → ?

Include:

processor
chunker
retriever
async engine

Explain data flow clearly.

Q20 (Real-world thinking)

What breaks first in your system if:

API is slow
chunk size is too large
retrieval is poor
🔥 BONUS CHALLENGE (INTERVIEW LEVEL)
Q21

You are building a production RAG system.

Explain:

where you use OOP
where you use async
where you use generators
where you use retrieval scoring
Q22 (Hard)

How would you upgrade your current retriever to:
👉 semantic search (embeddings)

What changes in architecture?
