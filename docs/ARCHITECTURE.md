# Architecture notes

Condensed from the full project plan. This is the shared reference for both people —
see the original PDF for the complete version with tables and rationale.

## The four layers

| Layer | Role | Owner |
|---|---|---|
| Generative | Understands intent, drafts responses/plans (local LLM via Ollama) | Person A |
| Agentic | Breaks a goal into an ordered sequence of steps | Person A |
| cmd / dispatcher | Routes each planned step to the right functionality module | Person B |
| System layer | Executes the action on the OS / target app (COM -> UIA -> simulation) | Person B |

**On "kernel":** this does not mean literal OS kernel/driver access. It means controlling any
running application via user-space automation — Windows UI Automation (`pywinauto`), COM
automation where available (Office apps), and input simulation as a last-resort fallback.

## Functionality modules

- **Files & data** — read/write/move, with move-logging + undo (reuses the pattern from the
  File Organization System project)
- **Web** — browser connectivity, likely via Playwright/CDP
- **Intelligence** — suggestions (proactive), logical reasoning
- **Language & voice** — translations, voice (push-to-talk, added later)
- **Ecosystem** — app integrations, candidate: MCP-style pluggable connectors

## Key decisions

- Windows first, cross-platform evaluated later
- Native Windows Python required for Person B's side — WSL can't see the GUI session or the
  UI Automation tree
- No per-action permission prompts — the safety net is full action logging + reversible undo
  by default, plus a small denylist for genuinely irreversible actions
- Memory: Postgres + pgvector, resuming session state on restart; a knowledge graph is
  deferred unless relational + pgvector proves insufficient
- Voice: push-to-talk, not always-listening
- LLM: local-first — Qwen2.5-7B-Instruct (Q4_K_M) via Ollama, sized for a 6GB-VRAM GPU;
  a smaller model is the planned fallback for a future CPU-only tier
- Tool-call reliability: move toward grammar/schema-constrained decoding rather than trusting
  raw model JSON output

## Known challenges

- Agentic loop latency compounds once voice is layered on top
- Smaller local models are less reliable at structured tool calls than frontier API models
- UI Automation is flaky on some Electron apps / custom-rendered UI — the simulation fallback
  needs to be genuinely robust
- 6GB VRAM is tight once STT and any embedding model need to run alongside the LLM — likely
  needs model load/unload swapping
- No confirmation prompts raises the stakes on the logging/undo system being airtight before
  any destructive capability ships
