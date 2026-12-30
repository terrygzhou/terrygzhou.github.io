---
layout: post
title: "Year in Review 2026: From Cloud Subscriptions to a Local AI and an Agent Lab That Builds Itself"
date: 2026-12-31
tags:
  - year-in-review
  - AI-agents
  - local-AI
  - EyWALink
  - open-source
  - enterprise-architecture
  - inference
  - digital-twins
description: "2026 was the year AI agents changed how work gets done. I moved from expensive cloud subscriptions to a cheaper local lab, set up a non-profit open lab where graduates work alongside AI agents, and delivered 30+ projects for five clients — while applying the same approach to Australia Post's AI transformation."
summary: "A year-end look back: what changed from March 2026, what I learned trying to make AI faster, cheaper and more reliable on one computer, and what EyWALink actually delivered."
permalink: /2026-12-31/year-in-review-2026-ai-agents-local-lab-eywalink
---

> **TL;DR**: In 2026, AI agents stopped being a demo and started doing real work. I swapped expensive cloud subscriptions for a local lab I could run cheaply, set up EyWALink as a non-profit open lab, delivered 30+ projects for five clients, and published around 30 posts. The lesson that kept coming back: intelligence is a system, not just a model. And the open-source community kept raising what was possible.

---

## 1. March 2026: the world changed

No single model launch explains it. New AI models started improving quickly, one after another, and the OpenClaw buzz pushed agents into everyday use — agents that can use tools, ask other agents for help, remember what they learned, and finish multi-step tasks without someone checking on them every minute.

My writing followed the same shift. In June I wrote about the "impossible triangle" for large language models — speed, cost and intelligence seemed to trade off against each other. Later posts covered agent workflows, managing teams of agents, watching how agents performed, and, in September, moving from one agent to a whole company of agents. The big question changed from "Which model is the smartest?" to "What kind of system makes agents reliable, affordable and easy to manage?"

Everything below sits inside that question.

## 2. The local lab: from subscriptions to ownership

I started the year paying for expensive AI cloud subscriptions. I ended it with a local lab — AI running on my own computer. The point was simple: costs I could predict, and control I actually had.

I tested several ways of running AI locally on the same hardware, using the same jobs, so I could compare them fairly:

- **Ollama** and **MLX** — easy ways to get started.
- **llama.cpp** — a reliable, portable baseline.
- **vLLM** and **SGLang** — more powerful systems for running AI at scale.
- **Basalt** — built for newer Nvidia Blackwell hardware, and the one I kept coming back to.

The models moved just as fast. I went from Qwen 3.5 to Qwen 3.6, then Qwen 3.8 (27B) and a lighter Qwen 35B-A3B model in the 4.0 series. Later I switched to Muse Glimmer 1.5, reached through Inkling 2 mini. Each step got better on speed, handling many tasks at once, and intelligence — all three at the same time. That still surprises me.

The way I organised the work changed in parallel. First I had my own LangGraph workflows for specific tasks. They worked, but every new job needed its own workflow. So I moved Mission Control to Paperclip with OPC — one shared system for general-purpose workflows, instead of a separate setup for each use case. Now I am heading toward Multica, where people and agents work directly together, keeping each other's goals in mind. In short: scripts for specific tasks, then a general platform, then collaboration as the way work gets done.

One honest caveat: "cheap" means cheap compared with subscription bills at the volume agents use now. It is not free. Power, a good graphics card, and my own time maintaining things are real costs. What I bought was ownership: no meter running every time an agent worked overnight, no lock-in when the next model arrived, and a system that keeps improving — one that grows with you and learns your work and your business.

## 3. EyWALink: a non-profit open lab, from first project to product

EyWALink started as a forward-deployed engineering practice — small teams sent into a client's real work, not just advising from the outside. It has grown into a non-profit open lab for AI innovation. The approach is deliberate: take a real client problem, build it with AI agents in the room, turn what works into a reusable product, and let graduates learn by doing. Interns work directly with AI agents, not just watching someone else use them.

Products that came out of that loop include the business idea maker, Loop Factory, digital-twins and Mission Control. None of it is slideware. Each product was tried on a live project and then reused on the next one.

This year, EyWALink delivered 30+ projects for five main clients: BYD-gloryEV, HappyGrandma, EmfineStudio, Keyva and JMC real estate — covering car dealerships, aged-care communities, jewellery sales, manufacturing and property management. Along the way I published white papers and case studies from those projects, including the failures, not just the polished vendor stories. The working records — ArcKit solution designs, deployment guides and case studies — are kept in the digital-twins knowledge base and my Obsidian vault.

## 4. Publishing: building a community, not just a blog

Around 30 posts went out on [terrygzhou.github.io](https://terrygzhou.github.io/), and I set up EyWALink on [LinkedIn](https://www.linkedin.com/company/eywalink). The aim was simple: publish what I actually ran, so the next person does not have to rediscover the same limit or the same agent failure mode.

The number of drafts is a fair measure of the work behind the published posts. My vault holds many more drafts on running AI software, agent experience, safety checks and enterprise architecture. Some will be published in 2027. Some will be replaced by better versions. That is a good outcome too.

## 5. My day job: a large corporate AI transformation

The same ideas fed back into my current role, leading architecture for Australia Post's AI transformation — technology strategy and enterprise architecture design. EyWALink products were tested and used there too, including the TOGAF-ADM, agentic-EA and IT4IT ArcKit plugins. That two-way loop matters. Client work tests the lab's ideas. The lab gives the day job a practical, hands-on view instead of a vendor's brochure.

## What I would tell myself in January

- Buy the graphics card early. The subscription bill is a slow tax that hides the real cost.
- Choose your system, not just your model. The software that runs the model changes faster than model reputations do.
- Agents only keep improving if memory, monitoring and review checks are boring, automatic and always on.
- Ship it, write it up, use it again. The second use of a product is where the real learning happens.

## Looking ahead

2027 is about depth over breadth. Fewer new tools, more hardening what already works in production. Fewer experiments, more graduates who can run an agent team without me. And turning the white papers into a body of work that other teams in Australia and Asia-Pacific can actually reuse.

Thanks to the open-source community for making a local lab a serious option. Thanks to the clients who let agents into real work. And thanks to the interns who asked questions I had stopped asking.
