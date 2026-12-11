---
layout: post
permalink: /2026-11-27/eywalink-agent-memory-stack
title: "The Agent That Remembers: Four Layers of Self-Hosted Memory"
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
description: "Six million vectors, 75k distilled facts, a 2,200-character profile — the four memory layers behind EyWALink's self-hosted agent stack, and what broke."
image: /assets/2026-11-27-eywalink-agent-memory-stack/memory-stack-agents.png
---

Two people ask the same AI the same question and get different answers. The model didn't change. The memory did. Each agent carries its own memory of you — your conventions, your decisions, your history — and that's what it reasons over. That's the difference between agent memory and model knowledge, the theme of [Intelligence is a system, not a model](https://terrygzhou.github.io/2026-10-21/intelligence-is-a-system-not-a-model.html). A model's knowledge is parametric — baked in during training, frozen, identical for everyone. Agent memory runs the other way: external, changeable, personal to you. The model is the processor; memory is the state.

When an agent works, memory runs as a **loop**, not a **lookup**. Each step pulls in what it needs — your profile, recent facts, deep history on demand — the agent acts, and the outcome gets saved back. What it remembers shapes what it does; what it does becomes what it remembers. This is why "same model, same prompt" isn't a fair comparison: the reasoning runs on the memory behind the words. It's also why memory is the most personal data an agent holds — everything it knows about you, in one place.

EyWALink agents remember across 6 million stored memories, ~75K distilled facts, and 2,200 characters of standing profile. That's not one memory system — it's a compounding stack. Below is the architecture that shipped, what broke along the way, and where it goes next.

---

## The stack

The four layers work like human memory: a desk for what's in front of you (short-term), a name card for who you are (standing profile), a notebook of recent facts (mid-term), and a library of everything you've experienced (long-term). Each layer has its own store and its own way of being read. Here's the technical view:

| Layer | Store | Technology | Holds | Read path |
| --- | --- | --- | --- | --- |
| Short-term | Context window + markdown layer + state.db | Markdown files (SOUL.md, prompts, agents, skills) + SQLite session store with FTS | Persona, conventions, procedures, live turns | Injected at session start; skill_view; session_search |
| Standing profile | USER.md + MEMORY.md | Plain files, 2.2k-char budget | Who the user is, conventions, environment | Injected into every prompt |
| Mid-term | mem0 (Qdrant) | mem0 OSS + all-minilm:33m embeddings via Ollama | ~75k atomic facts distilled from sessions | mem0_search over MCP |
| Long-term | digital-twins_kb (Qdrant) + Neo4j | ~6M points, BGE-small-en-v1.5 384-dim, 17.9k source items | Everything: sessions, notes, email, docs, photos | kb_search; session-first, then KB |

![EyWALink agent memory stack: six harness agents — Hermes, Pi, Codex, DSH, OpenCode and Claude — each keeps a private short-term memory (context window, markdown layer, state.db) and standing profile, then shares a common mid-term mem0 layer and a long-term digital-twins knowledge base; distilled facts flush downward and deep recall loops back up](/assets/2026-11-27-eywalink-agent-memory-stack/memory-stack-agents.png)
[`memory-stack-agents.html`](/assets/2026-11-27-eywalink-agent-memory-stack/memory-stack-agents.html) — diagram source

### Short-term — working memory

Short-term memory is what the agent can see right now — its "context window." Everything here is loaded in automatically at the start of a session, or pulled in on demand when a task matches. A set of plain markdown files makes up most of it:

- **SOUL.md** — the agent's personality and boundaries: how it reasons, what it optimizes for, what it refuses. It decides what's worth remembering.
- **System prompts (CLAUDE.md, AGENTS.md)** — the rulebooks each agent follows: conventions, tool rules, and the memory convention itself, shared across Hermes, Codex, Pi, and DSH.
- **Agent definitions** — role files that pin a specialist's scope and what it should produce.
- **Skills** — the how-to layer that survives sessions. Facts fade; procedures compound. Loaded on demand when a task matches.

Behind this window sits a database of every past message — 443k and searchable — that keeps the full conversation history and gets summarized when the window overflows.

The convention is written into every agent: profile files for standing facts, mem0 for mid-term, the digital-twins KB as the final long-term layer.

### Standing profile — facts that earn their characters

Two plain files — USER.md and MEMORY.md — hold who you are, your standing conventions, and your environment. They sit under a hard 2,200-character budget and get loaded into every request, so the agent always knows you before it reasons about anything else. The budget is the design: when the files hit 80% full, a cleanup pass prunes, merges, and shortens, so every entry has to earn its characters. Standing facts cost nothing to retrieve — no search, no scoring — which is what makes them "standing."

### Mid-term — distilled facts

Between the profile and the full archive sits mem0: about 75,000 single, self-contained facts boiled down from your sessions. A nightly run turns recent conversations into these bite-size memories — one recent pass pulled out 50 facts across 7 topics. The facts are stored as "vectors" — lists of numbers that capture meaning — in a vector database (Qdrant), so they're found by sense, not just by keyword. Every agent shares this one mid-term memory of you, through the same tool-call interface (MCP).

### Long-term — the digital-twins' knowledge

Everything else lives in the final layer: a library of ~6 million stored memories (in Qdrant) plus a Neo4j graph that maps 17.9k source items and how they connect. This is where the compounding value generated. Eleven sources feed it — sessions, notes, your files, email, GitHub, photos, video — through an orchestrator that chops each into pieces of ~500 tokens (the small units AI models read), with a little overlap so context isn't lost, turns them into vectors on your own CPU, and saves them without duplicates. Peak load: ~13k memories a day. A "flush" step also pushes the distilled mem0 facts into the library — 32k of the 6 million came from there. Getting at all of it is one search away: your sessions first, then the full library.

The [how I built the digital twin that scales](https://terrygzhou.github.io/2026-08-21/digital-twin-that-scales.html) post covers the four-phase journey that produced it.

The design rule: **each layer is read its own way.** Short-term is loaded in automatically. Standing facts are free — already in the prompt. Mid-term is one tool call. Deep history is a ranked search across 6 million memories, with the graph adding connections. No layer does another's job.

### Restrictive and permissive constraints

Memory rules come in two flavors, and the stack uses both on purpose.

- **Restrictive** — rules baked into fixed templates (JSON/YAML files). The template *is* the rule: it lists the required fields, the allowed options, the sections that must be filled. EyWALink's enterprise architecture products are the classic example — handoff templates and scoring rubrics shape every artifact an agent produces, so engagement memory comes back structured the same way every time. You get exact, consistent results with no drift; the cost is flexibility.
- **Permissive** — rules held as convention, not template. Markdown files under a character budget, bite-size facts in mem0, pieces in the library. The rule is a guideline — standing facts must earn their characters, no layer does another's job — and judgment operates inside it. Nuance survives; the cost is that nothing enforces consistency.

The rule of thumb: permissive for personal memory, where judgment is the point; restrictive for product artifacts, where consistency is the point.


---
## On the watchlist

- **Handling time.** A benchmark called LongMemEval shows simple memory designs fail questions like "what did I say last month?"; adding time-aware indexing recovered 7–11% of those answers. The library has timestamps but no time-aware index yet.
- **How much to compress.** Boiling conversations down to facts helps the agent reason across sessions but loses detail. The stack keeps both raw pieces and facts, but the right balance is untested. A scoring harness with known-good questions is the next deliverable.
- **A bigger embedding model.** Upgrading to bge-m3 would improve search across languages — the library's weakest spot — but means re-processing all 6 million memories. The decision waits for the scoring harness to justify it.
- **When the graph helps.** When does using the Neo4j connections beat plain search, and by how much? That question gets its own post.
- **Sharing across customers.** Keeping one customer's memory separate from another's is a product requirement the personal stack never faced.

---

## Why the private memory matters

When an agent's memory lives in a vendor's cloud, its understanding of you is somebody else's asset. Every part of this stack — the profile files, mem0, Qdrant, Neo4j, the local embedding model — is open source and runs on one machine. Your data stays yours; your memory costs scale with compute, not tokens. That's the bet behind EyWALink's Self-Improving Ontology: compounding knowledge as a private, self-hosted asset, not a subscription.

---

## What the research predicted

I didn't invent this layering — the research backs it.

- [MemGPT](https://arxiv.org/abs/2310.08560) framed agent memory as computer memory management: the context window is fast but small RAM, external storage is slow but large disk, and the agent pages between them. That's exactly the layering above — and the reason "just widen the context window" was never the answer.
- [Generative Agents](https://arxiv.org/abs/2304.03442) scored retrieval on relevance, recency, and importance, then ran reflection to consolidate observations into higher-level memories. My nightly auto-capture is that reflection loop — running on a local model instead of a cloud API.
- [LongMemEval](https://arxiv.org/abs/2410.10813) measured a 30% accuracy drop for commercial assistants and long-context models on sustained-interaction memory. Its finding that compressing history into single facts helps reasoning across sessions while losing single-session detail is the case for keeping both: raw pieces in the library, distilled facts in mem0.
- [Mem0](https://arxiv.org/abs/2504.19413) reports a 26% improvement over OpenAI's memory on automated scoring by another AI, with a graph-memory variant on top. The mid-term layer here is that architecture, self-hosted.
- [HippoRAG](https://arxiv.org/abs/2405.14831) and [A-MEM](https://arxiv.org/abs/2502.12110) point the same direction: memory as a linked network — inspired by how the brain indexes memories and by note systems that link ideas — not a pile of embeddings. The Neo4j layer, 17.9k source items with entities and relations, is where that idea lands.

---

## References

- [MemGPT: Towards LLMs as Operating Systems](https://arxiv.org/abs/2310.08560) — backs the layered stack design.
- [Generative Agents: Interactive Simulacra of Human Behavior](https://arxiv.org/abs/2304.03442) — backs the nightly reflection/distillation loop.
- [LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory](https://arxiv.org/abs/2410.10813) — backs dual granularity and the temporal-reasoning watchlist item.
- [Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory](https://arxiv.org/abs/2504.19413) — backs the self-hosted mid-term layer.
- [HippoRAG: Neurobiologically Inspired Long-Term Memory for Large Language Models](https://arxiv.org/abs/2405.14831) and [A-MEM: Agentic Memory for LLM Agents](https://arxiv.org/abs/2502.12110) — back the graph-association direction.
