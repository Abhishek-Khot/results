Consider yourself as a Senior AI Engineer and Research Platform Architect.

I want you to generate a COMPLETE end-to-end Jupyter Notebook implementation (code + markdown explanations) for the following problem statement and architecture.

========================
PROBLEM STATEMENT (Image 1)
========================
Project Scope:
Build a deep research assistant that can handle research queries.

Architecture Overview:
Create a sophisticated multi-agent system where each agent has specialized responsibilities and tools.

Agent 1: Research Coordinator Agent
Purpose: Master orchestrator that manages the entire research workflow
Tools:
- Query decomposition tool (breaks complex queries into sub-tasks)
- Task prioritization tool (determines execution order)
- Progress tracking tool (monitors agent completion status)
- Result synthesis tool (combines outputs from all agents)

========================
MY ARCHITECTURE + FEATURES (Image 2)
========================
Notebook-1
- Use pgvector container extension (Postgres + pgvector)

Agent-1 Features:
1) Remove duplicates (deduplication at ingestion + retrieval)
2) Element-based chunking with metadata
3) RAG + Fine-tuning (fine-tuning only for output format consistency)
4) Cache retrieval + embeddings (with cache invalidation using kb_version/doc_hash)
5) Dynamic query reformulation into sub-queries + reranking
   - Normalize user query
   - Generate sub queries (4 to 6)
   - Retrieve top-k per sub query
   - Merge + deduplicate candidates
   - Select top N chunks
   - Reranking (rerank only top 30–50 candidates)

Generation pipeline:
- Example-based generation (few-shot) for final reporting

Monitoring:
- Cost monitor
- Monitoring/logging (store runs, tasks, timings, tokens estimate)

Multi-Agent Architecture:
- Orchestrator Agent
- Specialist Agents:
  - Web Agent (optional if internet not allowed; if not allowed then skip web and only do docs RAG)
  - Document RAG Agent
  - Comparison Agent
  - Report Writer Agent

Progress tracker and evaluation matrix:
- Store task status: pending/running/done/failed
- Evaluation: citations count, groundedness signal, time taken per agent

Citation Layer:
- Every answer must have citations and show differences between sources
- Add contradiction detector:
  - If sources disagree, flag contradiction and show both citations

========================
IMPORTANT REQUIREMENTS
========================
1) You MUST implement ALL features listed above. If any feature cannot be implemented in a Jupyter Notebook environment, clearly say WHY and give the closest working alternative.
2) Generate the notebook as a clean, executable sequence of steps (cells), in the correct order.
3) Each major section must include:
   - Markdown explanation (brief)
   - Code cell(s)
   - Example run / output
4) Use a clean modular design inside notebook using classes/functions, even if everything is in one notebook.
5) Use Postgres + pgvector for vector storage (assume Docker is available). Provide Docker commands in a notebook cell.
6) Store chunks with metadata: doc_name, page, element_type, section_title, chunk_id, kb_version, text_hash.
7) RAG must output citations in this exact format:
   [doc_name | page | chunk_id]
8) No hallucination: if evidence missing output "INSUFFICIENT CONTEXT" and list what is missing.
9) Add a final "Demo" section with 3 example queries and show:
   - Sub-queries generated
   - Retrieval cache hit/miss
   - Reranked top chunks
   - Progress tracker table
   - Final report output (executive summary, key findings, risks, recommendation, sources, confidence score)
10) Include a "Quick Troubleshooting" section at end (common errors + fixes).

========================
NOTEBOOK OUTPUT FORMAT
========================
Produce the notebook content in this order:

A) Title + Problem Statement (markdown)
B) Architecture Summary (markdown)
C) Install Dependencies
D) Start Postgres + pgvector via Docker
E) Create DB schema/tables:
   - documents
   - chunks
   - embeddings
   - runs
   - tasks
   - retrieval_cache
F) Ingestion Pipeline:
   - Load PDF/TXT
   - Element-based chunking (with fallback split for large elements)
   - Dedup at ingestion (text hash)
   - Insert into pgvector
G) Retrieval Pipeline (Multi-query):
   - normalize query
   - generate 4–6 sub-queries
   - retrieve top-k per sub query
   - merge + dedupe
   - take top 30–50 candidates
   - rerank
   - choose top N chunks
   - citations mapping
H) Caching:
   - embedding cache
   - retrieval cache
   - cache invalidation by kb_version
I) Agents:
   - Coordinator Agent (planner + prioritizer)
   - Document RAG Agent
   - Comparison Agent
   - Report Writer Agent (few-shot final report)
   - Contradiction Detector Agent
J) Orchestration loop:
   - create tasks
   - execute in priority order
   - progress status updates
K) Monitoring:
   - timings
   - token estimates
   - cost estimation
L) Evaluation Matrix
M) Final Demo Runs (3)
N) Conclusion + Next Steps

========================
CRITICAL RULE
========================
DO NOT skip features. If something is hard, implement a minimal working version.

Now generate the full notebook step-by-step with code blocks and markdown cells.
