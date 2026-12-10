---
layout: post
permalink: /2026-11-27/eywalink-agent-memory-stack
title: Agent memory is a stack, not a database
date: 2026-11-27
tags:
  - ai-agents
  - agent-memory
  - rag
  - qdrant
  - knowledge-graph
  - mem0
  - self-hosted
  - eywalink
description: "Six million vectors, 75k distilled facts, and a 2,200-character profile file — three memory layers, one convention, running fully self-hosted. Here is the architecture behind EyWALink's Self-Improving Ontology: what the research predicted, what broke in production, and what is on the watchlist."
---
Two people type the same prompt into the same model and get different answers. The model is identical; the agents are same but the memory is not. Each agent carries a memory of its user — conventions, decisions, history — and that state is what the model reasons over. That state is agent memory, not model knowledge. An LLM's knowledge is parametric — frozen in weights, identical for everyone. Agent memory runs the other way: external, mutable, per-user. The model is the processor; memory is the state.

In an agentic process, memory runs as a loop, not a lookup. Each step retrieves — profile, mid-term facts, deep history on demand — the agent acts, and the outcome writes back. Recall shapes context, context shapes action, action produces memory. This is why "same model, same prompt" is not a fair comparison — the reasoning runs on the memory behind the words. It is also why memory is the most personal data an agent holds: everything it knows about you, in one place.

EyWALink agents remember across 6 million vectors, ~75K distilled facts, and 2,200 characters of standing profile. That is not one memory system — it is a compounding stack. Below is the architecture that shipped, what broke along the way, and where it goes next.

---

## The stack
Our Agents' memory architecture - Four layers, each with its own store and read path.

| Layer            | Store                                      | Technology                                                                        | Holds                                            | Read path                                             |
| ---------------- | ------------------------------------------ | --------------------------------------------------------------------------------- | ------------------------------------------------ | ----------------------------------------------------- |
| Short-term       | Context window + markdown layer + state.db | Markdown files (SOUL.md, prompts, agents, skills) + SQLite session store with FTS | Persona, conventions, procedures, live turns     | Injected at session start; skill_view; session_search |
| Standing profile | USER.md + MEMORY.md                        | Plain files, 2.2k-char budget                                                     | Who the user is, conventions, environment        | Injected into every prompt                            |
| Mid-term         | mem0 (Qdrant)                              | mem0 OSS + all-minilm:33m embeddings via Ollama                                   | ~75k atomic facts distilled from sessions        | mem0_search over MCP                                  |
| Long-term        | digital-twins_kb (Qdrant) + Neo4j          | ~6M points, BGE-small-en-v1.5 384-dim, 17.9k graph nodes                          | Everything: sessions, notes, email, docs, photos | kb_search; session-first, then KB                     |

### Short-term — working memory

The markdown layer is part of the short-term band, not a separate one. Everything it holds is injected into the context window — at session start for SOUL.md and the instruction files, on demand for skills. That is working memory in the literal sense. It is also what makes an agent *this* agent rather than a generic model with a database:

- **SOUL.md** — persona and domain identity: how the agent reasons, what it optimizes for, what it refuses. It decides what counts as worth remembering.
- **System prompts (CLAUDE.md, AGENTS.md)** — per-agent instruction files: conventions, tool rules, and the memory convention itself, mirrored across Hermes, codex, pi, and dsh.
- **Agent definitions** — profile and sub-agent role files (Hermes profiles, Claude Code agents/). Each pins a specialist's scope and output contract.
- **Skills** — procedural memory: the how-to layer that survives sessions. Facts decay; procedures compound. Loaded on demand via skill_view when a task matches.

Behind the window sits the SQLite session store — 443k messages with full-text search — persisting every turn and feeding compaction when the window overflows.

The convention is explicit in every agent's memory: profile files for standing facts, mem0 for mid-term, the digital-twins KB as the final long-term layer.

### Standing profile — facts that earn their characters

USER.md and MEMORY.md are two plain files under a hard 2,200-character budget, injected into every prompt. They hold who the user is, standing conventions, and environment facts — the state every agent needs before it reasons about anything else. The budget is the design: a consolidation pass fires at 80% and prunes, merges, and shortens, so every entry has to earn its characters. Standing facts cost nothing to retrieve — no search call, no scoring — which is what makes them standing.

### Mid-term — distilled facts

Between the profile and the full archive sits mem0: ~75k atomic facts distilled from sessions. A nightly auto-capture run — 50 facts across 7 clusters in one recent pass — turns session transcripts into atomic memories. The store is Qdrant (mem0 collection) with all-minilm:33m embeddings via Ollama, read through mem0_search over MCP. One convention is mirrored into every agent's instruction files, so Hermes, codex, pi, and dsh all share the same mid-term memory of you.

### Long-term — the digital-twins' knowledge

Everything else lives in the final layer: ~6M points in Qdrant (BAAI/bge-small-en-v1.5, 384-dim) plus a Neo4j graph of 17.9k source items with entities and relations. Eleven ingestion channels — sessions, notes, filesystem, email, GitHub, photos, video — feed an orchestrator. It chunks at ~500 tokens with 50-token overlap, embeds in-process on CPU, and upserts with deterministic uuid5 IDs, then reconciles renames and deletes. Peak ingestion: ~13k points a day. A flush bridge pushes distilled mem0 facts into the KB with content-hash dedup — 32k of the 6M points are mem0-sourced. Deep recall is one kb_search away: session-first, then KB.
The [how I built the digital twin that scales](https://terrygzhou.github.io/2026-08-21/digital-twin-that-scales.html) post covers the four-phase journey — single Qdrant source of truth, adaptive Mem0 layer, custom GraphRAG — that produced it.

![The agent memory stack: four bands from short-term working memory with its markdown layer, through standing profile and mem0 mid-term, to the digital-twins long-term KB — write paths down, retrieval loop back up](/assets/2026-11-27-eywalink-agent-memory-stack/memory-stack.png)
[`memory-stack.d2`](/assets/2026-11-27-eywalink-agent-memory-stack/memory-stack.d2)

The design rule: **retrieval follows the stack.** Short-term arrives by injection. Standing facts are free. Mid-term is one MCP call. Deep history is a scored query across 6M points with a graph pass for association. No layer does another layer's job.

### Restrictive and permissive constraints

Memory constraints come in two flavors, and the stack uses both deliberately.

- **Restrictive** — constraints qualified in JSON/YAML templates. The schema *is* the constraint: fields, enums, required sections. EyWALink Enterprise architecture products for business consultation are the canonical example — handoff schemas (`threat-model.yaml`, `change-request.yaml`, `*-handoff.schema.json`) and scoring rubrics shape every artifact an agent produces, so engagement memory comes back structured the same way every time. Exact retrieval, no drift by construction; the cost is flexibility.
- **Permissive** — constraints held as convention, not schema. Markdown files under a character budget, atomic facts in mem0, chunks in the KB. The constraint is a rule of thumb — standing facts must earn their characters, no layer does another layer's job — and judgment operates inside it. Nuance survives; the cost is that nothing enforces consistency.

The rule of thumb: permissive constraints for personal memory, where judgment is the point; restrictive templates for product artifacts, where consistency is the point.

## Tuning retrieval: what actually moved the needle

The digital-twins KB is a fine-tuning exercise that does not touch weights. Four changes mattered.

1. **Real embeddings, not hash projections.** An early sidecar used SHA256-hash projected vectors; retrieval only worked when the query shared token overlap with the document. Swapping in an actual model — BAAI/bge-small-en-v1.5, 384-dim, ~130MB, CPU in-process — turned semantic search from a demo into a dependency. Cost: zero API calls, zero data leaving the box.
2. **Sentence-faithful chunking.** ~500-token chunks with 50-token overlap, split on sentence boundaries instead of fixed windows. A ground-truth hit-test methodology became the acceptance gate for every embedding or chunking change.
3. **Deterministic IDs.** uuid5-derived point IDs make ingestion idempotent — re-running a channel after an incident produces zero duplicate points — with a reconcile pass for renames and deletes.
4. **Corpus hygiene beats model upgrades.** Mojibake PDF chunks, near-duplicate documents, and 4.48M untagged legacy points invisible to search until an owner-tag backfill: none of that is fixed by a better embedder. Unglamorous payload-schema work — indexing the right fields, backfilling tags — moved recall more than any model swap.

---

## What broke and what held

**Held.**

- **Layering under load.** A 194-sub-agent ingestion run that OOM'd the box — documented in the [agentic resilience post-mortem](https://terrygzhou.github.io/2026-11-17/new-challenges-in-agentic-resilience) — proved the bounding principle: memory workloads are spiky, and the fix is bounds and checkpoints, not forecasting.
- **Idempotent ingestion.** Deterministic IDs plus reconcile meant re-running channels after incidents produced clean state, not duplicates.
- **Local everything.** CPU embeddings, Qdrant and Neo4j on one box, nightly distillation on a local model. No token bill for memory, no data egress.

**Broke — and the costs.**

- **Silent degradation.** When the embedding backend went down, a hash-based fallback kept "working" — returning token-overlap noise instead of failing. A fallback that degrades silently is worse than an outage.
- **Schema drift.** A wrapper that renamed one query argument broke semantic search in a way that looked like a retrieval-quality problem, not a plumbing problem.
- **Index blind spots.** Only two payload fields are keyword-indexed; date-range queries scan the collection. Untagged legacy points were invisible to search until backfilled.
- **Single-box scale.** ~6M points on one Qdrant instance is fine today. It is a replication and sharding decision waiting to happen.

---

## On the watchlist

- **Temporal reasoning.** LongMemEval shows simple designs fail time-aware questions; time-aware indexing and query expansion recovered 7–11% temporal recall. The KB has timestamps but no time-aware index yet.
- **Granularity tuning.** Fact compression helps multi-session reasoning and loses detail; the stack keeps both, but the ratio is untested. An eval harness with ground-truth question sets is the next deliverable.
- **Embedding upgrade path.** bge-m3 at 1024-dim would improve cross-lingual ranking — the KB's weakest axis — at the cost of re-embedding 6M points. The decision waits for the eval harness to justify it.
- **Graph-assisted retrieval.** When does the Neo4j association pass beat plain vector search, and by how much? That question gets its own post.
- **Multi-tenant memory.** Per-tenant isolation in the Control Plane is a product requirement the personal stack never faced.

---

## Why this matters

When an agent's memory lives in a vendor's cloud, its understanding of you is somebody else's asset. Every component of this stack — the profile files, mem0, Qdrant, Neo4j, local embeddings — is open source and runs on one box. Your data stays yours; your memory costs scale with compute, not tokens. That is the bet behind EyWALink's Self-Improving Ontology: compounding knowledge as a private, self-hosted asset, not a subscription.

Let's talk. Where does your agent's memory live today — and who else can read it?

---

## What the research predicted

- [MemGPT](https://arxiv.org/abs/2310.08560) framed agent memory as OS paging: the context window is RAM, external storage is disk, and the agent pages between them. That is exactly the layering above — and the reason "just widen the context window" was never the answer.
- [Generative Agents](https://arxiv.org/abs/2304.03442) scored retrieval on relevance, recency, and importance, then ran reflection to consolidate observations into higher-level memories. My nightly auto-capture is that reflection loop — running on a local model endpoint instead of a frontier API.
- [LongMemEval](https://arxiv.org/abs/2410.10813) measured a 30% accuracy drop for commercial assistants and long-context LLMs on sustained-interaction memory. Its finding that compressing history into atomic facts helps multi-session reasoning while losing single-session detail is the empirical case for keeping both granularities: raw chunks in the KB, distilled facts in mem0.
- [Mem0](https://arxiv.org/abs/2504.19413) reports 26% improvement over OpenAI's memory on LLM-as-a-judge, with a graph-memory variant on top. The mid-term layer here is that architecture, self-hosted.
- [HippoRAG](https://arxiv.org/abs/2405.14831) and [A-MEM](https://arxiv.org/abs/2502.12110) point the same direction: memory as a linked network — hippocampal indexing, Zettelkasten-style dynamic linking — not a pile of embeddings. The Neo4j layer, 17.9k source items with entities and relations, is where that idea lands.

---

## References

- [MemGPT: Towards LLMs as Operating Systems](https://arxiv.org/abs/2310.08560) — backs the layered stack design.
- [Generative Agents: Interactive Simulacra of Human Behavior](https://arxiv.org/abs/2304.03442) — backs the nightly reflection/distillation loop.
- [LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory](https://arxiv.org/abs/2410.10813) — backs dual granularity and the temporal-reasoning watchlist item.
- [Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory](https://arxiv.org/abs/2504.19413) — backs the self-hosted mid-term layer.
- [HippoRAG: Neurobiologically Inspired Long-Term Memory for Large Language Models](https://arxiv.org/abs/2405.14831) and [A-MEM: Agentic Memory for LLM Agents](https://arxiv.org/abs/2502.12110) — back the graph-association direction.
