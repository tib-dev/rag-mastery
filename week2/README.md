1. What is LLM?

- An LLM (Large Language Model) is a machine learning model trained on a very large dataset of text to understand human language patterns and generate responses by predicting the most likely next word based on probability.

2. Token

- Tokens are how LLMs “see” text — like breaking sentences into Lego blocks.

3. Context Window

- Maximum number of tokens LLM can see at once
  **_ Retrieved_chunks + prompt + question → must fit context window_**

4. Temperature (Control creativity)

- Temperature is a setting in LLMs that controls how random or creative the model’s responses are.

🔥 Low temperature (e.g. 0.1 – 0.3)
Very focused and predictable
Chooses the most likely next word
Less creative, more factual

Use for:

Coding
Math problems
Factual answers
Structured outputs

Example behavior:

“The capital of France is Paris.” (almost always the same answer)

⚖️ Medium temperature (e.g. 0.5 – 0.7)
Balanced creativity and accuracy
Some variation, but still controlled

Use for:

General chat
Summaries
Explanations
Business content

🎨 High temperature (e.g. 0.8 – 1.2+)
More random and creative
Can produce unexpected or imaginative outputs
Higher risk of mistakes or hallucinations

Use for:

Story writing
Brainstorming ideas
Marketing copy
Creative tasks

Example behavior:

Instead of a standard answer, it might give a poetic or unusual response.

🧠 Simple intuition

Temperature controls how “risky” the model is when choosing the next word.

Low temperature → safe, stable, predictable
High temperature → creative, diverse, sometimes chaotic
⚙️ Why it matters

Because LLMs don’t “think” like humans—they choose words based on probability. Temperature adjusts how strictly they follow the highest probability choice.

| Value | Behavior      |
| ----- | ------------- |
| 0.0   | deterministic |
| 0.3   | balanced      |
| 1.0   | creative      |

- Real use in GenAI:
- chatbot → low temp
- content generation → high temp
- RAG system → low temp (important)

፟፟An LLM generates text by iteratively predicting the most probable next token based on the input context, using patterns learned from large-scale training data.

1. RAG done right (this is the biggest lever)
   ✅ a) Retrieve relevant chunks (not just similar ones)
   Use semantic search + filtering (by doc type, date, source)
   Prefer top-k = 3–5 high-quality chunks over dumping 20 noisy ones

Good

3 precise policy paragraphs about “refund rules”

Bad

15 mixed paragraphs about payments, shipping, terms, etc.

✅ b) Chunk your data properly
Chunk size: 200–500 tokens
Add overlap (10–20%) so context isn’t cut mid-thought
Keep chunks self-contained (title + section + content)
✅ c) Add metadata (this is underrated)

Store:

title
source
date
section

Then filter like:

“Only use documents after 2023”
“Only use official policy docs”

✅ d) Re-rank results (advanced but powerful)

After retrieval:

Re-score chunks using a stronger model
Keep only the most relevant 2–3
✅ e) Ground the model explicitly

Pass context like this:

[CONTEXT]
Doc 1: ...
Doc 2: ...
Doc 3: ...

[QUESTION]
...

[INSTRUCTIONS]
Answer ONLY using the context above.
If the answer is not in the context, say "I don’t know." 2) Prompting tricks that actually work
✅ a) Force grounding

Bad:

“Explain the refund policy”

Good:

“Answer using ONLY the provided context. Cite the exact sentence.”

✅ b) Add refusal behavior
If the answer is not explicitly stated in the context,
respond with: "Not found in the provided documents."

This alone kills a lot of hallucinations.

✅ c) Ask for citations
Include source references for each claim.

This forces the model to “stay honest.”

✅ d) Use structured output
Return:

- Answer
- Supporting evidence (quotes)
- Confidence (0–1)

When it can’t find evidence, it struggles to fake confidence.

✅ e) Decompose the task

Instead of:

“Analyze this contract”

Do:

Extract clauses
Classify clauses
Answer questions

Step-by-step reduces guessing.

3. Output validation (what most people skip)
   ✅ a) Post-check with another model (or same model)

Ask:

“Is this answer supported by the context? List unsupported claims.”

✅ b) Rule-based checks
If no citation → reject
If confidence < threshold → flag
If answer contains phrases like “generally”, “usually” → suspect
✅ c) Ask the model to critique itself
Review your answer.
Highlight any parts not directly supported by the context. 4) Control randomness
Use low temperature (0–0.3) for factual tasks
Avoid high creativity in knowledge-heavy systems 5) Limit the model’s “freedom”

Instead of:

“Answer the question”

Use:

You are a strict QA system.
You must ONLY answer using the provided context.
Do not use prior knowledge.
🔗 Putting it all together (simple pipeline)
User question
Retrieve top 5 chunks
Re-rank → keep top 3
Build strict prompt (with grounding + refusal rule)
Generate answer (low temperature)
Validate (citations + self-check)
🧠 Mental model
RAG fixes knowledge
Prompt fixes behavior
Validation fixes mistakes

If you skip one:

hallucinations come back

🔑 One-line takeaway

Hallucinations drop when the model is forced to look at the right data, follow strict instructions, and prove its answer.

An LLM is not truly intelligent; it generates language by predicting tokens based on learned patterns, but it can simulate intelligent behavior effectively.
-In RAG, retrieved context is the biggest token consumer, so optimizing retrieval and chunk size is critical.
-Chunk size controls the balance between depth (detail) and breadth (coverage) within a fixed context window.

Context window = total memory
Chunk size = size of each document piece
Retrieved chunks = how many pieces you load

- In RAG, you already provide the knowledge—low temperature ensures the model uses it faithfully instead of being creative.

Q12: What does temperature control?

Temperature controls how random or deterministic the model’s token selection is.

Low temperature (≈ 0–0.3) → picks the highest-probability tokens
High temperature (≈ 0.7–1+) → allows less probable tokens

👉 In simple terms:

It controls how “safe vs creative” the model is when choosing the next token.

Q13: When should you use low vs high temperature?
🔹 Low temperature (0–0.3)

Use when correctness and consistency matter.

Real use cases:
RAG question answering
“What is the company refund policy?”
Code generation
APIs, backend logic, SQL queries
Math / calculations
Legal / policy summarization
Data extraction
“Extract name, date, and amount”

👉 Why:

You want predictable, accurate, repeatable outputs

🔹 High temperature (0.7–1.2+)

Use when creativity and diversity matter.

Real use cases:
Story writing
Marketing copy
slogans, ads, branding ideas
Brainstorming
startup ideas, product names
Creative UX content
taglines, onboarding text

👉 Why:

You want variety and novel ideas, not the same answer every time

Q14: Why is low temperature preferred in RAG systems?

Because RAG is about grounded, factual answers, not creativity.

Key reasons:

1. Reduces hallucinations
   Model sticks to high-probability tokens
   Less chance of inventing facts
2. Better alignment with retrieved context
   It follows the provided documents closely
   Doesn’t “drift” into unrelated ideas
3. Consistency
   Same question → similar answer
   Important for production systems
4. Improves trust
   Outputs are stable and predictable
   Easier to debug and validate
   🔑 One-line takeaway

In RAG, you already provide the knowledge—low temperature ensures the model uses it faithfully instead of being creative.

Q15: Why do LLMs hallucinate?

Because the model’s goal is:

generate the most likely next token, not verify truth.

Main causes:
Missing knowledge
It doesn’t have the answer → it guesses
Ambiguous or weak prompt
Multiple plausible directions → it picks one
High temperature
More randomness → riskier choices
Poor or no grounding (no RAG)
Relies on internal patterns instead of facts

👉 Key idea:

When the model is uncertain, it still produces fluent text, which can be wrong.

Q16: Difference between hallucination vs wrong retrieval
🔹 Hallucination
The model makes up information
Not based on provided context

Example:

“The policy allows refunds within 30 days”
(but no such info exists anywhere)

🔹 Wrong retrieval
The system retrieves irrelevant or incorrect documents
The model may answer based on them

Example:
User asks about refund policy
Retriever returns shipping policy

🔑 Key difference:
Hallucination → problem in generation
Wrong retrieval → problem in data input (RAG pipeline)
Q17: How does RAG reduce hallucination?

RAG (Retrieval-Augmented Generation) gives the model external, relevant knowledge.

How it helps:

1. Grounding
   Model answers using real documents instead of guessing
2. Reduces uncertainty
   When facts are present → less need to “fill gaps”
3. Forces evidence-based answers
   Especially when prompting requires citations
4. Limits scope
   Model focuses only on retrieved context

👉 Simple idea:

No data → guess
With data → answer

Q18: What happens if your retriever returns irrelevant chunks?

This is a critical failure mode.

What breaks:

1. Wrong answers (but confident)
   Model uses irrelevant info as if it’s correct
2. Increased hallucination
   Missing real answer → model fills gaps
3. Context pollution
   Useful info is crowded out by noise
4. User trust drops
   Answers look fluent but are incorrect
   Example:

User:

“What is the refund policy?”

Retriever returns:

Shipping delays, delivery tracking info

Model:

Gives a confident but incorrect answer

🔑 Bottom line

In RAG, bad retrieval is often worse than no retrieval.

Because:

No retrieval → model might say “I don’t know”
Bad retrieval → model gives wrong answer confidently
🧠 Final mental model
Hallucination = model problem
Retrieval error = pipeline problem

Fix both to build reliable systems.

Q19: What are the 3 components of a good prompt?

A strong prompt usually has:

1. Instruction (what to do)
   Defines the task clearly

“Summarize the document”
“Answer the question using the context”

2. Context (what to use)
   Provides the data or knowledge

Retrieved documents, input text, user query

3. Constraints / Output format (how to respond)
   Controls behavior and structure

“Use bullet points”
“Cite sources”
“Limit to 100 words”

👉 Simple formula:

Task + Data + Rules = Good prompt

Q20: What is wrong with this prompt?

“Answer the question”

Problems:
❌ No context
❌ No clarity about which question
❌ No constraints
❌ No format
❌ No grounding

👉 Result:

The model guesses → vague or inconsistent output

Q21: Improve this prompt

Bad:

“Explain AI”

Improved version:
Explain Artificial Intelligence (AI) in simple terms for a beginner.

Include:

- a clear definition
- 2 real-world examples
- key benefits and limitations

Keep the explanation under 150 words.
Why this is better:
Clear task
Defined audience
Structured output
Controlled length
Q22: Why do we add this instruction?

“If answer is not in context, say ‘I don’t know’”

Purpose:

1. Prevents hallucination
   Stops the model from guessing
2. Forces grounding
   Model must rely only on provided context
3. Improves trust
   Honest uncertainty is better than confident wrong answers
4. Makes system predictable
   Easier to debug and validate outputs
   🔑 Key insight

Without this instruction:

Missing info → model invents answer

With it:

Missing info → model refuses safely

🧠 Final mental model
Good prompt = clear task + relevant context + strict rules
Weak prompt = freedom → guessing → errors

Q23: Explain full LLM flow
Basic pipeline:

Input → Tokenization → Model (prediction loop) → Detokenization → Output

Step-by-step:

1. Input
   Your prompt (text)
2. Tokenization
   Text is split into tokens

“I love AI” → ["I", "love", "AI"]

3. Model (prediction loop)
   Looks at all tokens
   Predicts next token based on probabilities
   Appends it
   Repeats until done
4. Detokenization
   Tokens are converted back into readable text
5. Output
   Final generated response
   🔁 In RAG systems (extended flow):

Input → Retrieval → Context building → Tokenization → Model → Output

Q24: Where do tokens get created in the pipeline?
Tokens are created during:

1. Tokenization (main step)
   Converts input text into tokens
2. After retrieval (RAG)
   Retrieved documents are also tokenized before being sent to the model
3. During generation
   The model produces tokens one by one

👉 So:

Tokens are both input (from text) and output (generated by the model)

Q25: Where can things go wrong? (at least 3)

Here are the most important failure points:

🔴 1) Retrieval failure (RAG systems)
Irrelevant or missing documents
Leads to wrong or hallucinated answers
🔴 2) Token limit / context overflow
Important info gets truncated
Model answers with incomplete context
🔴 3) Weak or ambiguous prompt
Model doesn’t understand the task
Produces vague or incorrect output
🔴 4) Hallucination (generation stage)
Model fills gaps with guesses
Sounds correct but is wrong
🔴 5) Poor chunking
Context split badly
Important meaning lost
🔴 6) High temperature (optional failure)
Too much randomness
Unstable or incorrect answers
🔑 Summary mental model
Tokenization → how the model reads
Model → how it thinks (predicts)
Retrieval → what it knows
Prompt → what it’s told to do

If any part fails:

output quality drops

Q26: If your output is too generic, what would you change first?
👉 First thing to change: the prompt

Because generic output usually comes from weak instruction.

What to fix in the prompt:

1. Add structure

Instead of:

“Explain AI”

Use:

“Explain AI in 3 bullet points with examples”

2. Add constraints
   word limit
   format (bullets, JSON, steps)
   depth level (beginner / expert)
3. Add role + intent

“You are a senior AI engineer explaining to beginners”

4. Add expected output shape

“Include definition, use cases, limitations”

👉 Key idea:

Generic output = unclear instructions, not model failure

Q27: If your answer is incorrect, how do you debug?

You debug in layers (like a system engineer):

🔴 Step 1: Check retrieval (RAG layer)
Are chunks relevant?
Is key information missing?
Is ranking correct?

👉 If retrieval is wrong → fix embedding / vector search

🔴 Step 2: Check prompt
Are instructions too vague?
Did you allow hallucination?
Is grounding enforced?
🔴 Step 3: Check model behavior
Too high temperature?
Model too small for task?
🔴 Step 4: Check context window
Was important data truncated?
Did history get cut off?
🔴 Step 5: Validate output
Compare with source documents
Ask model to justify answer with evidence

👉 Key idea:

Don’t blame the model first — debug pipeline first

Q28: If your system is expensive, what do you optimize?

You optimize tokens and calls, because cost = tokens × model usage.

🔵 1. Reduce input tokens (biggest win)
Better chunking (smaller, relevant chunks)
Top-k reduction (retrieve 3–5 not 20)
Context compression (summarize chunks)
Remove unnecessary chat history
🔵 2. Reduce model calls
Cache frequent queries
Avoid repeated retrieval + generation
Use lightweight model for simple tasks
🔵 3. Use smaller models where possible
Small model for:
classification
routing
filtering
Large model only for final answer
🔵 4. Shorten output tokens
Limit max response length
Structured output instead of long explanations
🔵 5. Improve retrieval quality

Better retrieval → fewer chunks needed → less tokens

🔵 6. Avoid redundant prompts
Remove verbose system instructions
Reuse prompt templates
🔑 Final mental model

Cost optimization = “send less, but better information”

Less tokens in
Less tokens out
Fewer model calls
Higher quality retrieval
🧠 One-line summary
Generic output → fix prompt
Wrong output → debug pipeline (retrieval → prompt → model → context)
Expensive system → reduce tokens + calls + improve retrieval

Q29: Why is RAG needed if LLMs are powerful?

Because LLMs are not reliable knowledge databases.

Key reasons:
Their knowledge is static (training cutoff)
They can hallucinate facts
They don’t know your private or domain data
They cannot guarantee up-to-date information

👉 RAG fixes this by:

injecting real, external, up-to-date knowledge into the model at runtime

Q30: What happens if you don’t use RAG for domain-specific data?

If you rely only on the base model:

1. Incorrect answers
   Model guesses based on general patterns
2. Hallucinations increase
   Especially in legal, medical, finance, internal company data
3. Outdated knowledge
   Model doesn’t know recent updates or internal changes
4. No access to private data
   It cannot see your documents, DBs, or APIs

👉 Result:

It sounds confident but becomes unreliable in specialized domains

Q31: In your pipeline, which part matters most?
Answer: Retriever
Why retriever is most important:

Because in RAG:

The model can only answer based on what you give it.

So:

Good prompt → improves style
Chunker → affects structure
Processor → helps preprocessing
Retriever → determines truth source
If retriever fails:
wrong context → wrong answer
even perfect prompt + model won’t help

👉 Key idea:

Retriever = “what the model knows at runtime”

🔥 BONUS
Q32: You have good prompt + strong model, but answers are still wrong. Where is the problem?
Most likely issue: Retrieval or context quality
Top causes:
🔴 1) Bad retrieval (most common)
irrelevant chunks
missing key documents
wrong embeddings
🔴 2) Poor chunking
context split incorrectly
meaning lost
🔴 3) Context contamination
too many irrelevant chunks mixed in
🔴 4) Missing grounding data
system simply doesn’t provide the right information

👉 Key insight:

Strong model cannot fix bad input context

Q33: Explain “Garbage in → garbage out” in LLM systems

If the input data (prompt + retrieved context) is wrong or low quality, the LLM will still produce fluent but wrong outputs.

In LLM terms:
Bad retrieval → wrong facts
Weak prompt → unclear instruction
Noisy context → confused reasoning

👉 The model doesn’t “fix” bad input—it amplifies it into fluent text

🧠 Final mental model
RAG = knowledge injection system
Retriever = truth source selector
Prompt = behavior controller
Model = text generator

If input is wrong:

output will be confidently wrong
