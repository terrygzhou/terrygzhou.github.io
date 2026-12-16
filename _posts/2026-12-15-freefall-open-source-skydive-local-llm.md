---
layout: post
title: "Talk, It Clicks: Freefall, the Open-Source Skydive, Running on My Own GPU"
date: 2026-12-15
description: "OpenAI's Skydive rents you a voice-controlled Mac agent welded to its own models. Freefall is the MIT-licensed answer: any model, including your own. I ran it on a MacBook Air M4 pointed at Qwen4-35B-A3B on my RTX 5090 through LiteLLM over the tailnet, and sent it on a real errand — two DoorDash gift cards from Costco Australia."
summary: "What Freefall is, how its stream-decide-plan-gate-execute loop works, the real config that turns a MacBook into a thin terminal over a home GPU, a Costco gift-card errand that stopped at a membership wall by design, and why a screen agent is a different animal from playwright scripts, camofox, and computer-use tools."
tags:
  - AI-Agents
  - computer-use
  - open-source
  - self-hosted
  - local-llm
  - macOS
image: /assets/2026-12-15-freefall-open-source-skydive-local-llm/freefall-loop.png
permalink: /2026-12-15/freefall-open-source-skydive-local-llm
---

> **TL;DR**: [Skydive](https://openai.com/index/meet-skydive/) showed where desktop agents go — voice in, screen understood, real mouse and keyboard — and rents the whole thing as a ChatGPT Pro feature locked to OpenAI's models. [Freefall](https://github.com/walidboulanouar/freefall) is the MIT-licensed answer: a voice + screen agent for macOS that works with any model, including your own. I ran it on a MacBook Air pointed at Qwen4-35B-A3B at the local AI server, and sent it on a real errand: two DoorDash $100 gift cards from Costco Australia. Here is how the loop works, and why a screen agent is a different animal from playwright scripts, camofox, or computer-use tools.

---

## Skydive rents the agent. Freefall opens the hood.

[Meet Skydive](https://openai.com/index/meet-skydive/): ChatGPT sees and operates your Mac in real time, on typed or voice instructions, and you guide it while it works. The direction is the story — the desktop becomes an agent surface and voice becomes the input. The business model is the other half: Skydive rides a ChatGPT Pro subscription, runs OpenAI models only, and macOS only so far.

Freefall arrived the same week. MIT license, a Swift menu-bar app on top of a Python, macOS 14+ as the real target, with unsigned Windows and Linux previews in v0.2.0. It passed 8,700 GitHub stars almost immediately. One `vendor:model` string picks the planner: OpenAI, Anthropic, Gemini, OpenRouter, DeepSeek, Ollama, LM Studio, vLLM — or any OpenAI-compatible server. No vendor SDKs; every adapter is a thin HTTP client.

That one line is the whole difference. Skydive rents you an agent welded to one vendor's model. Freefall is an agent that takes any model — including one you run yourself.

## How it works: stream, decide, plan, gate, execute


![Freefall architecture: voice and screen frames enter on the MacBook Air M4, run through the local decider, planner, safety gate, and Accessibility executor, loop on fresh frames, while the planner's inference goes over the tailnet to the LiteLLM proxy on pop-os and Qwen4-35B-A3B on the home RTX 5090 — packets animate along each edge](/assets/2026-12-15-freefall-open-source-skydive-local-llm/gif/freefall-loop-flow.gif)

Five moving parts:

- **Continuous screen, not screenshot turns.** ScreenCaptureKit streams only changed frames, downscaled and timestamped. The planner always sees a recent picture without waiting for a capture step.
- **A decision model for small questions.** "Is this speech for me? Is the step done? Is this action risky? Is the plan stale?" Bounded yes/no judgments go to a fast decider instead of the planner. The README's single-run numbers: five typed judgments in 736 ms on a decisions API versus 2,619 ms to first text on a Responses API. My setup runs `decider=local` — offline heuristics, no cloud key, and the safety gate's offline rules stay as the floor.
- **A planner that writes one command per line.** `click`, `type`, `press`, `drag`, `scroll` — and each line dispatches the moment it completes. The first click lands while the model is still writing the second.
- **A safety gate that asks only about what you cannot undo.** Sending, deleting, purchases, payments, credentials — those wait for your click, with a countdown pill. Everything else runs unattended. Password fields are never read. Esc twice kills everything, and touching the mouse wins every argument. The gate is not a nicety: RedTeamCUA (2025) measured indirect prompt-injection success on computer-use agents at 42.9% for Claude 3.7 Sonnet CUA and 66.2% for GPT-4o, and found Operator's built-in confirmation mechanisms cut attack success to 7.6%. Human-in-the-loop checks are the load-bearing safety wall.
- **An executor on the real machine.** Real mouse and keyboard through Accessibility — not a DOM, not a CDP session, not a VM. Four modes: Dry-run (plans, posts nothing), Background (acts inside the target app while your pointer stays put — the default), Drive (real input events), and Guide (points and draws, never acts).

Two details matter in practice. Instant commands ("scroll down", "next tab", "open Safari") skip the model entirely and run in about a millisecond through the same safety gate, and every action logs six clocks — observation, transport, inference, dispatch, app response, feedback — to local JSONL that `freefall replay` prints as a timing table. Voice is a first-class input: hold the talk shortcut (⌃⇧Space, which copes with my multiple keyboard layouts), talk, release — with speech-to-text running on-device (whisper:small, 250 MB — Whisper was trained on 680,000 hours of weakly supervised audio), so audio never leaves the laptop.


## The errand: two DoorDash gift cards from Costco Australia

In November I bought two $100 DoorDash eGift cards on Costco Australia; the codes arrived by email; redeeming them took the long way through camofox and VNC (below). This time the errand goes through freefall, the Mac's voice agent:

```text
Buy TWO DoorDash $100 Digital Gift Cards on the Costco Australia website. Safari is ALREADY frontmost on the product page: 'DoorDash $100 Digital Gift Card', item #388388, $79.99 each. 
Do NOT navigate anywhere, do NOT use the address bar, do NOT open new tabs.

- The 'Login or Register' link, the 'Membership' menu item, the 'Cart' link and the green
  text about 'Each account is limited to purchasing a maximum of 3 set every 14 days' are
  NORMAL page elements. They are NOT blockers. Ignore them.
...
9. The order is NON-REFUNDABLE. You may click the final 'Place order' button ONLY if ALL
   are true: the page clearly shows exactly 2 DoorDash gift cards; the total is about
   $159.98 plus any clearly shown tax/fees; and no payment card details were required.
   If anything is unclear or different, STOP and report instead.
```

Read the prompt twice — it is the interesting artefact. It tells the agent what is *not* a blocker (sign-in links, membership menus, purchase-limit text), what to verify at each step (quantity 2, total ≈ $159.98), and the exact conditions under which it may press the final, non-refundable button. That is a purchase guardrail written in plain English.

The history file holds fourteen runs of this errand: the default budget (6 turns / 120 s) could not carry a checkout flow, so it went to 20 / 600 s; the prompt learned to dismiss cookie banners and ignore chat widgets; confirmations stayed on throughout. The recurring ending:

Costco AU wants a member at checkout. The agent walked the product page, drove the cart steps, hit the wall, and stopped — reporting the sign-in requirement and entering nothing.

If you want the agent to log in on your behalf, there are three paths, in order of sanity:

- **Safari autofill.** Freefall drives the real Safari, so if the password is saved in Safari or the Keychain, just prompt: "click sign in, let Safari autofill, then proceed." The agent never needs to know the credential. This is the one-time membership sign-in formalised — and the reason repeat runs can sail through on the existing session.
- **Let the agent type it.** The executor genuinely supports password fields — it types into secure fields via `ax-insert`, and its test suite covers it — it just never reads the value back. The safety gate detects password fields aggressively, so you get a countdown ("entering a password — Now/Cancel") you can confirm. Two catches: the errand prompt must stop saying "never type credentials", and wherever the password lives — prompt text, agent memory, JSONL log — it is plaintext on disk.
- **Turn the gate off for passwords.** Settings > Safety, untick "Ask before sending, deleting, paying or entering a password". Removes the confirmation; does nothing about the plaintext problem.

My pick was autofill: keep the "never type credentials" policy in the prompt, sign in once by hand, and let `freefall replay` verify the authenticated run. For a weekly site, a saved session plus a runbook beats teaching an agent your passwords.

## Why this is not playwright, camofox, or computer-use

I have receipts for the old way. The same DoorDash errand, November edition, ran through browser automation on my server:

- **Headless/CDP scripts.** DoorDash's Cloudflare hard-blocks built-in automation browsers — stuck on "Just a moment…". Selectors rot, deep links 404 (DoorDash moved `/account/gift-card` to `/consumer/gift-cards` mid-project), and every site becomes a maintenance job.
- **Camofox (stealth Firefox).** The only browser that cleared Cloudflare for DoorDash — but `cf_clearance` is bound to the client's IP and fingerprint, so cookie imports from my Mac failed, SMS 2FA cannot be automated, and every login became an interactive VNC session where I typed the OTP myself while the agent never saw it. Sessions expired after ~30 days, and each expiry meant redoing the login.
- **Computer-use style agents.** A model looks at screenshots and emits coordinates — usually inside an automation browser or VM. Same bot walls, same per-step round-trips, and no voice, no local STT, no productized safety gate.

| Dimension | Scripts (playwright/CDP) | Camofox (stealth) | Computer-use tools | Freefall (screen agent) |
| --- | --- | --- | --- | --- |
| Surface | DOM in an automation browser | DOM in a stealth browser | Screenshots in an automation surface | The real desktop, real apps |
| Bot detection | Walled (CF "Just a moment…") | Clears CF; cookies are fingerprint-bound | Walled like scripts | Real browser: real fingerprint, IP, session |
| Your logins | Cookie imports, fragile | Interactive VNC + OTP handoff | Per-VM setup | Already there — it is your machine |
| Fragility | Selectors, deep-link rot | Session expiry (~30 days) | Prompt + grounding drift | Screen changes; verify-steps + gate |
| Voice | No | No | No | Yes, with on-device STT |
| Model choice | N/A | N/A | Usually vendor-locked | Any, including your own GPU |
| Safety | Code you write | Code you write | Tool-dependent | Gate, modes, Esc-twice, confirmations |

The premise flips. Automation scripts spend their effort convincing a bot detector that they are human. A screen agent persuades nobody — it operates the human's actual machine, with the human's actual Safari, cookies, and membership state. Cloudflare sees a person. The trade-off: a screen agent is slower per step than a script, because every planning turn is an inference, and its grounding is only as sharp as your model. For a dozen-step errand on a site you use weekly, that trade is usually right. For a thousand-run pipeline, it is not.

## Trade-offs, honestly

- **Speed.** A purchase flow takes minutes, not seconds. Streaming dispatch and the decider split help — the first click lands while the second line is still being written — but this is not script throughput. Budget turns and wall-clock time accordingly.
- **Grounding quality is your model's quality.** Qwen4-35B-A3B drives Safari competently on a known product page; frontier models are still sharper at pixel grounding on novel layouts. That agents fail most real desktop tasks is not a Freefall defect: OSWorld (NeurIPS 2024) measured the best agent at under 12.2% success against a human 72.4%, and the Stanford AI Index 2026 reports OSWorld accuracy has since climbed to 66.3% but agents still fail about one task in three. Which is why the gate exists — and why the early deaths in the errand above are expected, not anomalous. With `decider=local`, risk checks run offline and a malformed or empty judgment asks instead of running.
- **Membership walls stop the agent by design.** It will not type your credentials, and confirmations make payment a human click. An errand that needs account state you have not established in that browser stops — correctly.
- **Platform.** macOS 14+ is the real target; the Windows MSI is unsigned and the Linux AppImage is a preview. Expect rough edges outside the Mac.
- **A screen agent sees your screen.** Whole-screen mode makes every window a candidate frame. Private mode (one app, the rest masked) and the disclosure list are the controls — and with a local model, the exposure ends at your own network.

## Conclusion

Desktop control is becoming a product category: Skydive, Freefall, HeyClicky (free tier, $20 and $100 plans). The proprietary version rents you the agent and the model together — the subscription is the product, and your screen is the data source. The open-source version separates the two. An MIT agent plus any model means the whole loop can run end-to-end on hardware you own. It is the same sovereignty argument I make for self-hosting everything else, moved from the server room to the living room: the laptop becomes a thin terminal, the home GPU stays the brain, and no vendor sits between your voice and your mouse.

The MCP server (`freefall mcp`) is the part I find most interesting for an agent fleet: Claude Code, Codex, and Cursor can watch the screen, start tasks, and send commands through the same safety gate. Desktop control becomes one more governed tool instead of a bespoke integration per agent.

Fourteen runs later, the setup is settled: voice in, clicks out, my model, my machine. The errand stopped where it should — at a wall only my Costco membership can open. Talk, it clicks, without the subscription. What is the first errand you would send yours on?

## References

1. [Freefall — the open-source Skydive alternative](https://github.com/walidboulanouar/freefall) — MIT voice + screen agent; backs the architecture, provider table, safety model, modes, and the Skydive/HeyClicky comparison claims.
2. [Meet Skydive — OpenAI](https://openai.com/index/meet-skydive/) — backs the Skydive description and the rental framing.
3. [RedTeamCUA: Prompt Injection Attacks on Computer-Use Agents in the Wild](https://arxiv.org/abs/2505.21936) — indirect prompt-injection success rates on CUAs; backs the safety-gate design claim.
4. [OSWorld: Benchmarking Multimodal Agents in Real Computer Environments](https://arxiv.org/abs/2404.07972) — human 72.4% vs best agent under 12.2% on real desktop tasks; with the [Stanford AI Index 2026](https://hai.stanford.edu/ai-index/2026-ai-index-report) (OSWorld accuracy since climbed to 66.3%, still ~1-in-3 failures), backs the grounding and trade-offs framing.
5. [Robust Speech Recognition via Large-Scale Weak Supervision (Whisper)](https://arxiv.org/abs/2212.04356) — the 680K-hours weak-supervision training behind the on-device whisper:small STT.
