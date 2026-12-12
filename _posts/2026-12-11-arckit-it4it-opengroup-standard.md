---
layout: post
title: "Agentic EA - IT4IT Overlay: Product-Based Technology Simplification and AI Transformation"
date: 2026-12-11
description: "Many large corps are doing technology simplification and AI transformation at once. IT4IT v3.1 says: stop reshaping projects, reorganise the operating model around products. ArcKit's arckit-it4it overlay makes that target state executable — six governed commands, one build recipe, deterministic evidence checks."
summary: What IT4IT actually does for a tech simplification and AI transformation, with a worked example of rationalising a large application estate while running an AI transformation; how product-based investment differs from traditional business-driven transformation, where the ROI comes from, and how the overlay slots into the EyWALink/ArcKit product stack.
tags:
  - enterprise-architecture
  - IT4IT
  - arckit
  - opengroup-s261
  - ai-agents
  - digital-transformation
permalink: /2026-12-11/arckit-it4it-opengroup-standard
---

> **TL;DR**: Large enterprises are running technology simplification and AI transformation at the same time, and both fail the same way: they treat IT as projects to reshape instead of a business to reorganise. IT4IT v3.1 (Open Group) offers a different operating model: manage IT as product-based investment, where every application resolves to a Digital Product with an owner, a funding line, and a benefit trace. Below: the vocabulary shift from tool to product, a worked example rationalising a large application estate while running an AI transformation, where the ROI comes from, and how it compares to traditional transformation.

---

## The scenario every large enterprise is in right now

Technology simplification and AI transformation are running at the same time, usually as projects.

- **Simplification** gets run as an app inventory, a rationalisation matrix, and a retirement programme. The numbers look good for a quarter, then shadow apps regrow, because nothing changed how IT decides what to build or fund next.
- **AI transformation** gets run as pilots. Lots of pilots, few products in production at scale, because there is no operating model for how an AI capability gets funded, delivered, published, and operated.

Both fail the same way: they treat IT as a set of projects to reshape instead of a business to reorganise. The programme ends, the benefits report gets written, and the organisation goes back to funding and running IT exactly the way it did before.

This is the dominant failure pattern in the research, not an edge case. IBM's [2025 CEO Study](https://newsroom.ibm.com/2025-05-06-ibm-study-ceos-double-down-on-ai-while-navigating-enterprise-hurdles) — 2,000 CEOs across 33 countries, run with Oxford Economics — found only 25% of AI initiatives delivered the expected ROI and only 16% scaled enterprise-wide, while half of the CEOs surveyed said the pace of investment had left them with disconnected, piecemeal technology. McKinsey's [State of AI survey](https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai) shows the same plateau from the other side: 8 in 10 respondents report AI has improved their individual productivity, yet the share of organisations attributing EBIT impact to AI has sat flat at 37% for a year, with AI "high performers" stuck at about 6%.

## What IT4IT gives you that changes this

The Open Group published [IT4IT v3.1](https://publications.opengroup.org/standards/it4it/s261) on 12 October 2026 (snapshot, S261, 289 pages). It is the vendor-neutral reference architecture for one blunt idea: **manage the business of IT as product-based investment, not as projects.** Three constructs do the heavy lifting:

1. **Digital Product is the anchor.** A bundle of Systems, Service Offerings, and Contracts that deliver value to a consumer. Every application, every AI capability, every vendor service maps to one Digital Product, and every other data object (Policy, Requirement, Release, Incident, Change) relates back to it.
2. **Seven value streams run the lifecycle**: Evaluate → Explore → Integrate → Deploy → Publish → Consume → Operate. Not project phases: a permanent operating model, with named stakeholders and triggers per stream.
3. **Portfolio Backlog Items, not projects, are the unit of funding.** That is a direct challenge to traditional PMO structures, and the reason simplification decisions survive the programme that made them.

For **technology simplification**, the scenarios are built into the standard: Evaluate carries "Rationalize the Product Portfolio"; Explore carries "Optimize a Digital Product" and "Retire Digital Product". Rationalisation stops being a one-off clean-up exercise and becomes a governed stream decision — Policy → Strategic Theme → Strategic Objective → Portfolio Backlog Item → Resource Plan, every link traceable.

For **AI transformation**, the same model applies: an AI capability is funded as a Portfolio Backlog Item against a strategic objective, delivered through Integrate/Deploy, published as a Service Offering, consumed under a Digital Product Contract, and operated with service levels. Every AI investment enters the same lifecycle any other product does; there is no separate pilot track.

The value in one line: **one common language** across EA, PMO, product, and ITSM, and a target architecture you can measure against instead of a 289-page PDF you interpret.

---

## Tool, asset, product — which one gets the decision?

A tools review trips over the same vocabulary problem every time. **Tool**, **asset**, **product** are not synonyms, and treating them as such is how rationalisation reviews stall.

![IT4IT concept map: business demand on top (line of business, business capability, consumer), the Digital Product supply hub in the middle (product, product owner, service offering, contract), governance below it (portfolio, policy, strategic objective, PBI) and the application estate at the bottom (tool, asset), with value streams as the operating model underneath. Blue elements are business and governance, green are product and supply.](/assets/2026-12-11-arckit-it4it-concept-map/it4it-concept-map.svg)

*Map source: [`it4it-concept-map.puml`](/assets/2026-12-11-arckit-it4it-concept-map/it4it-concept-map.puml), rendered with PlantUML.*

A **Digital Product** is the IT4IT view: a bundle of Systems, Service Offerings, and Contracts that together deliver value to a consumer. It is the only one of the three with an owner, a funding line, and a benefit trace, because it is defined by the value it delivers, not by the artefact it ships. One Digital Product can bundle several systems; a tool is usually the deployed form of a system, not the thing being managed.

So the review question changes shape. "Should we keep tool X?" has no owner and no answer. "Which Digital Product does tool X serve, and is that product still delivering value?" has both, and it is the question IT4IT is built to answer.

Nobody owns a tool. Procurement renews the licence, security accepts the risk, the business consumes the output, but no job description says "own whether the need this tool serves is still being met." So "Should we keep tool X?" gets asked at every budget cycle and answered politically, then the same tool reappears in a shadow budget the next year. The question has no owner because a tool is not the managed unit, and no answer because the value is not inside the tool. It is in the consumer need the tool serves, and that need moves.

The reframed question has both. The owner is explicit: a Digital Product owner is accountable for the value delivered to a consumer, and every application in the estate resolves to exactly one product. The answer has a path: the standard names the decisions (Evaluate's "Rationalize the Product Portfolio", Explore's "Optimize" and "Retire" scenarios) and the objects to run them through: Policy → Strategic Objective → Portfolio Backlog Item, each carrying its evidence. "Keep tool X" stops being an opinion in a meeting and becomes a funded portfolio decision.

**A concrete case: Playwright.** Playwright is a tool: an open-source UI automation library that gets installed, whose version gets upgraded, and which sits in a register as a dependency. Ask "Should we keep Playwright?" and you are arguing about a library. No value is attached to it, no one owns the decision, and the answer is effectively "sure, it is free and it works". The question is unanswerable because Playwright delivers nothing to anyone; it is a component.

Now look at what Playwright is actually used for. A **QA Automation Digital Product** exists around it: the consumer is the QA team, the Systems include the test runners, the report dashboard and the CI integration, the Service Offering is "green regression before release", and the Contracts cover the browser-grid licences it bundles. Playwright is one System inside that product, sitting alongside the test-data service and the reporting layer.

That reframing changes every decision downstream. Playwright fails on a browser subset and you do not ask "replace Playwright?" — you ask "does the QA Automation product still deliver green regression before release, and how?" The product might switch engines, add a second engine for a subset, or keep both for a quarter. Each choice is a funded Portfolio Backlog Item against the product's benefit trace, owned by the product owner. And when the product itself stops delivering value, say AI-assisted testing makes the standing suite redundant, the decision is "retire the QA Automation product", a standard Explore decision with its own resource plan, not a quiet abandonment of a tool nobody renewed.

**When several products share one tool.** This is the case every real simplification review meets, and IT4IT forces an explicit answer instead of a political one. In the standard's data model a System is part of exactly one Digital Product, so a tool shared by three products cannot simply belong to all of them. You choose one of two patterns: the tool becomes a Digital Product in its own right, a platform product with its own owner funded like anything else, publishing a Service Offering that the three consumer products order and subscribe to; or the tool stays in the product that owns it, and the others become consumers of its offering through Contracts. Either way, shared usage stops being an invisible dependency in a spreadsheet and becomes an explicit, contract-backed relationship with named consumers.

That is where the decision machinery kicks in. When a review wants to retire or change the shared tool, the dependency graph says exactly which products consume that offering before anyone proposes a decision. Arbitration happens at portfolio level: the Digital Product Portfolio Manager, the role accountable for funding, prioritisation and alignment across the portfolio, runs Evaluate's "Rationalize the Product Portfolio" scenario, and because a Portfolio Backlog Item relates to many Digital Products (n:m), one funded initiative can cover migrating every affected product at once. Execution rides standard scenarios: Explore's Optimize or Retire per product, Publish's "Terminate a Service Offering" for the catalog side, Consume's "Order an Instance Termination" for each consumer. No product owner gets to veto the simplification, and no product gets retired without its consumers named.

The register counts assets; the review decides products. The next section runs that question against a live estate.

---

## A worked example: a tools review that survives its own programme

Take a live engagement: a large corporate with hundreds of applications registered and anchored on SAP, Salesforce and Adobe, plus many custom-built applications with AI spread across several major providers. The mandate is the one from the opening scenario: review the tools, simplify the estate, land the AI transformation. Here is how IT4IT runs it, stream by stream.

**Evaluate: rationalise before you inventory.** The traditional start is an application inventory and a keep/retire matrix. IT4IT starts from the other end: every tool in the register resolves to a Digital Product, and the review question becomes "which products compete for the same consumer need?" In this estate the overlaps surface fast: several integration platforms doing similar jobs, boundaries nobody can define cleanly. Each overlap becomes a portfolio decision in the Evaluate stream, with named owners: Gather Influencers → Identify Gaps → Propose Investments → Define Backlog Mandates → Ensure Governance. The register (LeanIX, with named principal architects and a quarterly refresh) is the raw material; Evaluate is the decision layer on top of it.

**Strategy to Portfolio: fund the decisions, not the programme.** This is the move that makes simplification stick. The review's outputs become funded Portfolio Backlog Items — "consolidate the integration platforms", "retire tool X into product Y", "stand up AI capability Z" — sitting in one backlog, prioritised against measurable strategic objectives. The AI transformation and the tools review stop competing for separate budgets and governance capacity. In the live artefact the chain runs Policy → Strategic Theme → Strategic Objective → PBI: three architecture policies, three themes, five objectives, five funded PBIs. "Retire the duplicate" becomes a funding decision with an owner and a date, not a line in a consultant's deck.

**Explore: optimise the survivors, retire deliberately.** Every product that stays gets an Optimize decision; every product that goes gets a Retire decision with its own resource plan. The stages are explicit: Prioritise Backlog Items → Define Digital Product Architecture → Refine Product Backlog → Finalise Roadmap & Resource Plan. Because retirement is a stream output, it re-runs every portfolio cycle. That is the difference between a retirement programme that ends and a portfolio that stays clean.

**Publish and Consume: retire offerings through governed steps.** Terminated offerings exit the service catalogue through Terminate a Service Offering and Order an Instance Termination, so consumers lose a tool with a migration path, not overnight.

**Operate & Assure: measure what the simplification actually bought.** Run costs, incidents and service levels attach to products. The benefit case stops being an estimate written at programme start; it becomes product-level data you compare quarter over quarter. In the live artefact, benefit verification is a funded PBI in its own right: quarterly dividend and gain-share tracking, so someone owns proving the ROI rather than assuming it.

What ArcKit produces for this is not a deck. One governed build (`/arckit:build 001 --recipe it4it-full`) generates the principles register and Value Network with stream triggers and stakeholders, the Strategy-to-Portfolio chain, the design space, the fulfilment model and the operating model — six targets, each schema-validated and evidence-checked before review. Per-stream deep dives (`ITVS`) are multi-instance artefacts run on demand, one per value stream, alongside the build. Weeks of consultant work becomes an auditable build.

Under the traditional model, simplification and AI transformation are separate initiatives fighting for the same money and the same architects. Under IT4IT they share one operating model: simplification frees budget and governance capacity through funded retirement decisions, and AI capabilities enter through the same funded backlog as any Digital Product, with lifecycle, service levels, owner and benefit trace. The first pays for the second, and neither dies when its programme closes.

---

## IT4IT vs traditional business-driven transformation

| Dimension | Traditional transformation | IT4IT-based approach |
|---|---|---|
| Unit of investment | Project, with a business case per project | Portfolio Backlog Item against a Digital Product |
| Architecture | Phase deliverable, filed away after sign-off | Reference architecture — the target state you measure against |
| Lifecycle | Project phases; ownership ends at closure | Seven value streams; permanent product ownership |
| Benefits | Reported once, post-programme | Traced per product: objective → PBI → release → service level |
| Simplification | One-off rationalisation programme | Governed Evaluate/Explore scenarios; retirement is a stream decision |
| AI capability | Pilot, then repeat or shelve | Funded, delivered, published, operated like any other product |
| Governance | Phase gates that close | Continuous: principles gate every artefact, evidence checks every build |

The honest difference: traditional transformation changes the organisation's **projects**. An IT4IT-based transformation changes the organisation's **operating model**. The first ends; the second compounds.

Deloitte's product operating model framework puts it bluntly: "Projects end; products evolve" — and it warns that "product models themselves don't create value: the system that funds, governs and accelerates them does." That funding-and-governance gap is exactly what IT4IT's PBI model closes, and The Open Group positions IT4IT 3 for practitioners "migrating from a project-based IT investment model to one based on a full-lifecycle management view of a Digital Product or service portfolio." The shift is no longer theoretical either: Deloitte's Tech Trends 2026 reports 57% of organisations are already moving from project to product models.

The survey research backs the operating-model claim. McKinsey's 2026 State of AI edition finds the AI high performers (the ~6% attributing 5%+ of EBIT to AI) are distinguished less by tools than by how they work: they "fundamentally redesign workflows that are enabled by AI rather than insert AI into existing ones," and back deployments with leadership commitment and operational rigour. That is an operating-model description, not a procurement one, and an operating model is exactly what IT4IT codifies. McKinsey's own closing line agrees: the organisations that translate productivity gains into lasting enterprise-level financial performance are those that "transform their businesses, not just adopt AI tools."

---

## Where the ROI comes from

Three layers, in the order you feel them:

**1. Engagement economics.** A target-state IT operating model used to mean Big-4 months of work and a deck. With ArcKit, the full chain (Value Network, Strategy-to-Portfolio, Develop & Test, Consume & Fulfil, Operate & Assure) runs as one governed build (`/arckit:build 001 --recipe it4it-full`), in hours not months, and every artefact is client-owned markdown. Same posture as the rest of EyWALink: weeks to production vs months of engagement.

**2. Traceable benefits on the client side.** The Strategy-to-Portfolio artefact from a live engagement carries 3 policies, 3 strategic themes, 5 measurable objectives traced to the benefit case, and 5 funded Portfolio Backlog Items. When a simplification decision or an AI investment is challenged a year later, the traceability chain answers it. That is ROI you can audit, not ROI you estimate.

**3. Compounding, and less rework.** Templates, schemas, and validation logic improve with every engagement. The overlay ships JSON schemas plus `validate-architecture.py`, and MCP evidence tools (`it4it_check_value_stream`, `it4it_check_component_trace`) that deterministically check artefact traceability before a human reads a line. Rework is where transformation budgets quietly die. These checks are the cheapest place to stop it.

---

## How this fits EyWALink's strategy

EyWALink's vision is enterprise AI that organisations own, control, and trust, built on open-source infrastructure with zero vendor lock-in. The four strategic pillars map to IT4IT almost one-to-one:

| EyWALink pillar | What IT4IT adds |
|---|---|
| 1. AI Strategy & Architecture | The target-state reference for "architecture mapped to AI capabilities" — an industry standard your agents execute, not a framework you reinterpret per client |
| 2. AI Safety & Privacy | Product-based funding plus governed streams means every AI investment decision leaves an audit trail: policy → PBI → product → contract |
| 3. Rapid AI-Led Development | Integrate/Deploy value streams give the delivery factory a standard target architecture to build toward |
| 4. AI Observability & Operations | Operate & Assure is exactly the AgentOps deliverable set: service levels, incident/problem management, monitoring, runbooks |

The opportunity this opens is an offering, not a document: **AI transformation with an operating model, not just pilots.** Clients get a product-based investment model that survives the transformation programme, executed by agents under governance they can audit. EyWALink's growth plan calls for reference architectures per vertical; IT4IT gives them a standard spine, so each starts from the Open Group's model instead of a blank page.

And because IT4IT is vendor-neutral by design and the overlay is open source, the governance itself is forkable and auditable. The client owns the ontology, the templates, and the evidence chain. That extends the zero-lock-in promise from infrastructure into the operating model.

---

## Working alongside the rest of the ArcKit stack

`arckit-it4it` does not replace the existing overlays; it is the target-state layer that ties them together:

| EyWALink product (ArcKit overlay) | IT4IT counterpart |
|---|---|
| Business Idea Maker (`arckit-togaf-adm`) | Evaluate + Explore streams; Strategy-to-Portfolio (`ITSF`) |
| Solution Designer | Product Design, Build Package — the Requirement-to-Deploy design space (`ITDT`) |
| Agile Delivery Factory (loop-factory) | Integrate + Deploy: pipelines, build packages, release composition |
| AgentOps (observability + agentic ops) | Operate & Assure (`ITOA`): service levels, incident/problem, monitoring, runbooks |
| Self-Improving Ontology (knowledge hub) | Knowledge Items and learnings feeding every value stream |
| Control Plane (governance) | The governance spine: PRIN principles gate, MCP evidence checks, audit trail |

One repo, one project, three standards: TOGAF ADM sets the enterprise baseline, O-AA is the method for evolving architecture at product velocity, IT4IT defines what "done" looks like for the IT product lifecycle.

Already running on live engagements. Project 001 ran the full receipt (`ARC-001-PRIN`, `ARC-001-ITVN`, `ARC-001-ITSF`, `ARC-001-ITDT`, `ARC-001-ITCF`, `ARC-001-ITOA`), sitting in the same project as the TOGAF suite (capability model, gap analysis, transition plan). Project 002 ran the core set plus an IT4IT-aligned Business Capability Model. Every artefact carries its build provenance, and the evidence checks pass before review.

---

## Quick Start

```bash
# Claude Code
/plugin marketplace add terrygzhou/arc-kit
claude plugin install arckit arckit-it4it
claude plugin enable arckit-it4it   # community plugins install disabled by default

# Run the full lifecycle for a project
/arckit:build 001 --recipe it4it-full
```

Or any AI assistant with an OpenAI-compatible endpoint:

```bash
pip install git+https://github.com/terrygzhou/arc-kit.git
arckit build 001 --recipe it4it-full \
  --model=your-model --base-url=http://localhost:8080/v1
```

One caveat worth stating plainly: **IT4IT v3.1 is a snapshot, not an approved standard.** ArcKit artefacts reference it; they do not claim conformance. When the standard is approved, the overlay updates; the governance does not change.

---

## Conclusion

Enterprise architecture tooling is dominated by proprietary suites and consulting decks: the operating model lives in the vendor's tool and the consultant's slide. An open-source executable overlay changes the economics — the standard is public, the implementation is forkable, and the validation is deterministic.

If you are running a technology simplification or an AI transformation and you want the operating model to outlive the programme, IT4IT v3.1 is the Open Group's reference for where you are heading. ArcKit makes the journey executable: governed commands and validated artefacts, with evidence you can audit. Star the repo ([arc-kit](https://github.com/terrygzhou/arc-kit)) or open an issue with your use case, and tell me where the overlay should go next.

---

## Research & standards references

1. The Open Group, *IT4IT™ Standard, Version 3.1 (Snapshot)*, S261, 289 pp, 12 Oct 2026 (valid through 31 Mar 2027) — [standard page](https://publications.opengroup.org/standards/it4it/s261). Snapshot status: reference, not an approved standard.
2. IBM Institute for Business Value & Oxford Economics, *CEO Study 2025* — 2,000 CEOs, 33 countries, 24 industries, Feb–Apr 2025 — [study summary](https://newsroom.ibm.com/2025-05-06-ibm-study-ceos-double-down-on-ai-while-navigating-enterprise-hurdles). Source of the 25% expected-ROI / 16% scaled / 50% disconnected-technology findings.
3. McKinsey & Company (QuantumBlack), *The State of AI: Global Survey 2026* — [survey](https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai). Source of the EBIT-impact plateau and AI high-performer findings.
4. M. E. Porter, *Competitive Advantage: Creating and Sustaining Superior Performance*, Free Press, 1985 — the Value Chain lineage that IT4IT's Value Network extends.
5. The Open Group, *ArchiMate® Specification 3.2*, C226, Oct 2022 — the normative modelling language for the IT4IT metamodel.
6. Tarun Sharma & Max Linkoff, *From project to product: The next frontier of value creation*, Deloitte Insights, 2026 — [article](https://www.deloitte.com/us/en/services/consulting/articles/product-operating-model-framework.html). Source of the "projects end; products evolve" and funding/governance findings.
7. Deloitte Insights, *The great rebuild: How AI is re-architecting the tech organization*, Tech Trends 2026, 9 Dec 2025 — [report](https://www.deloitte.com/us/en/insights/topics/technology-management/tech-trends/2026/ai-future-it-function.html). Source of the 57% project-to-product shift finding.
8. The Open Group, *IT4IT 3 Foundation Certification datasheet* — [PDF](https://www.opengroup.org/sites/default/files/images/Accreditation/IT4IT-3-Foundation-Certification-datasheet.pdf). Source of the project-based → product-based investment positioning.