---
layout: post
title: Qwen4-35B-A3B on Basalt
date: 2026-12-10
tags:
  - local-llm
  - llm-runtime
  - SGLang
  - vLLM
  - basalt
  - litellm
  - moe
  - nvfp4
  - performance
  - technology-selection
description: "How one RTX 5090 went from a dense 27B at ~460 tok/s to a 35B MoE at ~1.1k tok/s with a 2.1M-token pool — and the habit that survives the churn: an open mind."
summary: "Three models in under a month on one 32 GB card: Qwen3.8-27B on SGLang, Inkling 2 Mini on Basalt, Qwen4-35B-A3B on Basalt. Twice, a better model lost to the serving stack — with decisions this cheap, the only safe habit is an open mind."
permalink: /2026-12-10/qwen4-35b-a3b-on-basalt
---

Behind that card: an RTX 5090-based AI server — 30~ projects, a fleet of agents, one LiteLLM AI gateway handing tokens to all of them, shared across 6 tenants in development before going live in cloud production. In under a month I replaced the model behind that card twice.

In June I wrote about the [Impossible Triangle](https://terrygzhou.github.io/2026-06-03/impossible-triangle-of-llms.html): context, speed, intelligence — pick two. The bias I had was: the RTX 5090's 1.8 TB/s should always run a dense model, for maximum intelligence at acceptable decode speed — MoE never made my shortlist. Then Inkling 2 Mini shipped, balanced between intelligence and speed, and the view collapsed overnight.

I changed the models not because the old model stopped working. Both times a better model shipped, and both times the bottleneck was the serving stack, not the model. The numbers below are the only part that survived my arguments with myself.

The journey: Qwen3.8-27B on SGLang for about four months → Inkling 2 Mini on Basalt for two weeks (smarter, but a lower context ceiling) → Qwen4-35B-A3B on Basalt, where everything finally fit.

## The constraint that shaped everything

One 32 GB card, an idle-power policy that keeps most of the day to one request at a time, a LiteLLM proxy in front, and agents that fan out without asking.

Every model decision here is a VRAM budget decision: weights, KV cache, and activations compete for the same 32 GB — a higher-scoring model that does not fit is worse than a lower-scoring one that does. That trade is what I ran twice.

The triangle's corners map onto a serving box as three measurable numbers — context length, concurrency, tokens per second: optimize two and the third suffers. Every migration below tries to hold more than two. The twist I did not expect: a more advanced LLM promotes the triangle to the next level.

## What Basalt is

Two of the three engines in this post are familiar. The third, the one in the title, is not. Basalt (jesdga95/basalt, MIT, a fork of Strata) is a local inference engine for a single GPU family: NVIDIA Blackwell, the 5090's architecture. SGLang and vLLM are the general-purpose serving stack — broad GPU and model support, and a datacenter instinct that says when a model does not fit one card, shard it across many. Basalt makes the opposite bet for single-card boxes: assume one card, and treat system RAM as a first-class tier. MoE experts that do not fit in VRAM stay in RAM and get read on demand, instead of forcing a second GPU.

Each model ships as one self-contained `.basalt` file — weights, tokenizer, drafters, vision projector — with the packs on Hugging Face at https://huggingface.co/jesdga. The server speaks OpenAI- and Anthropic-compatible APIs, so it drops into a LiteLLM stack like any other endpoint. The focus costs generality: Blackwell only, and software young enough to refuse a pack outright — Phase 2 shows that one.

## Phase 1: the dense workhorse

Qwen3.8-27B is a dense 27.78B model with hybrid attention: three linear Gated-DeltaNet layers per attention layer, keeping a fixed-size recurrent state instead of a growing cache — which is how it supports a native 262k context on a consumer card. I served it as NVFP4 with an FP8 KV cache; SGLang ran RadixAttention prefix caching and the built-in MTP head did speculative decoding.

Measured: a ~250k-token KV pool across 4-6 concurrent requests, ~70 tok/s per stream, ~460 tok/s aggregated.

Why I outgrew it: it is dense — every token touches every parameter, so decode is bound by memory bandwidth and the KV pool eats the VRAM headroom. Past 4-6 concurrent requests, speed falls apart, and newer models pulled ahead on agentic work.

## Phase 2: smarter, but the ceiling went down

Thinking Machines Lab released Inkling 2 Mini in late November: a looped transformer MoE — 26.4B total, 3.4B active per token, but ~5.4B effective weight activations because the middle layers run three times per token. Weights ship natively in NVFP4 + MXFP8 (no post-hoc loss) and land at ~19-20 GB.

The launch table beat Qwen3.8-27B on exactly the work I cared about: DeepSWE 48.2 vs 42.2, BrowseComp 79.0 vs 61.6, MCP Atlas 82.7 vs 77.3. It lost on Terminal-Bench 2.1 (71.6 vs 73.0) — I kept that receipt too. My call: swap it in for agentic, coding, and search work. It ran about two weeks.

Then the serving reality hit. On TML's day-0 Basalt image I dialed it to 64K per request across 4 sequences — half the per-request context of Qwen3.8's validated 128K on the same card. The native 1M context is not servable on one 32 GB card, full stop: repeated reads through the same weights make decode bandwidth-hungry.

I also tried staging it on Basalt, but 0.6.0 refused the pack outright (an experts_gate_up failure, issue #859), so the RAM-tiered variant stayed a draft.

Verdict: better at agentic work than Qwen3.8-27B, but a lower context ceiling and no batching headroom on one 32 GB card. The wall was not intelligence. It was memory bandwidth.

## Phase 3: the architecture that fit

Qwen4-35B-A3B shipped in the first days of December: a 35B mixture-of-experts with ~3B active per token — 256 routed experts (top-8 plus one shared), a ~20B-parameter n-gram embedding table (PLE). Native 1M context, Apache-2.0, and the embedding table can be read from disk instead of pinned in VRAM.

Three things decide whether it fits a 32 GB card:

- Sparse attention shrinks the per-token KV footprint, so long contexts stop being a cache problem.
- 3B active parameters keep decode cheap.
- The experts are the part that does not fit in VRAM — and that is exactly what the serving engine can tier into system RAM.

![Grafana dashboard: qwen4-35b-a3b inference engine on Basalt — ~1k tok/s generation throughput, 8 requests in flight, 33% slot occupancy, 60% draft accept rate, 95% GPU utilization](/assets/2026-12-10-Qwen4-35B-a3b-on-basalt/basalt-qwen4-35b-a3b.png)

That last point is the whole trick of Basalt: NVFP4 expert packs, tiered experts with per-card profiles, and since v0.7.0 a vLLM-lineage continuous-batching scheduler admitting up to 64 requests. Its speculative drafters produce bitwise-identical output to plain decoding.

My stack: a basalt-qwen4 container on port 8082 behind LiteLLM — int8 KV, 512k per-request cap, 24 slots, 8 GiB resident budget for RAM-tiered experts — on kaushikvira's NVFP4 pack (521 tok/s single-stream, re-benchmarked December 5).

After the December 6 cutover I measured: a 2.1M-token shared pool, up to 24 concurrent requests, ~1.1k tok/s aggregated at 8 concurrent. The December 10 upgrade to Basalt v0.7.2 cut over in ~75 seconds; single-stream decode now runs 360-550 tok/s. The GPU sits at ~30.5 of 32 GiB.

## Phase 4: the drafter model that soar

The draft model changed too. Basalt's default drafter is MTP; on December 16 I swapped it for dflash2, which the current converter packs as Q8_0 rather than the raw BF16 build, keeping the on-device drafter at ~358 MiB. Decode is where it paid: single-stream rose from 314-431 tok/s to 495-504 tok/s context-matched (+22-35%), and the best run I have logged on this card is 504.2 tok/s. Quality held flat — draft acceptance 64-67% and mean draft length 2.4-2.5, indistinguishable from the MTP era — and the RAM-tiered experts never moved. It was the cheapest lever in this post: one file swap, with a rollback in seconds.

![Grafana dashboard: qwen4-35b-a3b inference engine on Basalt after the dflash2 switch — 1.3k tok/s generation throughput, 542.4 tok/s peak decode, 76.6% draft accept rate, 37.5% slot occupancy, GPU at 100% and 503 W](/assets/2026-12-10-Qwen4-35B-a3b-on-basalt/basalt-qwen4-dflash2-grafana.png)

Intelligence, sourced. Artificial Analysis scores Qwen4-35B-A3B at 25 on their Intelligence Index — the top score among open-weights models under 150B — against 13 and 11 for AA's hosted Inkling endpoints. Index versions drift: TML's launch table put Inkling 2 Mini and Qwen3.8-27B both at 20.1 on v5.0. The cleanest progression is DeepSWE: 42.2 → 48.2 → 61.8 across the three models.



Honest caveats, because AA publishes them too. Qwen4 is "notably slow per task and very verbose." Experts-in-RAM decode is bandwidth-bound. Basalt is 0.x software with one maintainer writing most commits. And my idle-power policy blunts the batching gains — the 24 slots are headroom for fan-out, not daily load.

## What actually changed

|                            | Qwen3.8-27B / SGLang | Inkling 2 Mini / Basalt | Qwen4-35B-A3B / Basalt |
| -------------------------- | -------------------- | ----------------------- | ---------------------- |
| Native context             | 262k                 | 1M                      | 1M                     |
| Served context per request | 128k                 | 64k                     | 512k                   |
| KV pool                    | ~250k                | ~215k ceiling (FP8)     | 2.1M shared            |
| Concurrent requests        | 4                    | 4-6                     | 12                     |
| Aggregated throughput      | ~460 tok/s           | ~464 tok/s              | ~1.1k tok/s            |

The per-request context number is the one I did not expect: the smarter model gave me less context. The fix was not a smarter model. It was an architecture whose cache footprint and expert placement fit the card.

That is the triangle from my June post, promoted rather than solved: dense held two corners (128k, 4-6 concurrent, ~460 tok/s), the looped MoE held fewer (64k, 4), and Qwen4-35B-A3B promoted all three at once — 512k per request, 24 concurrent, ~1.1k tok/s. The constraint did not disappear; it moved up, and it will move up again with the next architecture, if the engine moves with it.

## Takeaways

1. The model is not the product; the serving stack is. Both times the bottleneck stayed memory bandwidth and the KV pool; the ceiling never moved until the architecture changed.

2. Architecture follows workload: dense → looped MoE → sparse-attention MoE. Each step bought context or concurrency, not raw speed. Buy for the cache, not the leaderboard.

3. Quantization is a format decision, not an afterthought: NVFP4 kept quality at 4-bit on Blackwell, and Inkling's native weights meant zero post-hoc loss. Check what a format costs in KV headroom before you commit.

4. Cite benchmark versions. The same model scores 20.1 on one index version and 13 on the next; vendor tables are self-reported. Measure on your own card.

5. Keep a fallback. A cloud model sits behind LiteLLM for a fallabck. Zero lock-in cuts both ways.

## Where this goes next

The obvious next experiment is the one my idle-power policy forbids: batch the box. Measure watts-per-token at 8 and 24 concurrent. If the numbers hold, one 5090 stops being "one GPU at a time" and starts being a small server.

Two migrations in under a month did more for my judgment than any benchmark table. Dense to MoE, legacy engines to edge-native ones — every assumption I carried in got rewritten by a number on my own card. Whatever I pick today will be stale within months. So: decide fast, re-measure faster. The habit that survives is an open mind — no bias toward the architecture, the engine, or last month's leaderboard.

## References

1. Qwen3.8-27B model card, Qwen team. https://huggingface.co/Qwen/Qwen3.8-27B
2. Qwen4-35B-A3B model card, Qwen team. https://huggingface.co/Qwen/Qwen4-35B-A3B
3. "Introducing Inkling 2 Mini", Thinking Machines Lab. https://thinkingmachines.ai/news/inkling-2-mini/
4. SGLang serving engine. https://github.com/sgl-project/sglang
5. vLLM serving engine. https://github.com/vllm-project/vllm
6. Basalt inference engine (MIT, Blackwell-only, fork of Strata); model packs on Hugging Face. https://github.com/jesdga95/basalt; https://huggingface.co/jesdga
7. Qwen4-35B-A3B NVFP4 pack for Basalt, kaushikvira. https://huggingface.co/kaushikvira/Qwen4-35B-A3B-nvfp4-basalt
8. "The Impossible Triangle: Speed, Memory and Intelligence", my June 2026 post. https://terrygzhou.github.io/2026-06-03/impossible-triangle-of-llms.html
9. "Qwen4 35B A3B vs Inkling: Release Comparison", Artificial Analysis. https://artificialanalysis.ai/models/comparisons/qwen4-35b-a3b-vs-inkling
10. "Introducing NVFP4", NVIDIA Technical Blog. https://developer.nvidia.com/blog/introducing-nvfp4-for-efficient-and-accurate-low-precision-inference/
