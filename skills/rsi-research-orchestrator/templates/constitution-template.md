# Project Research & Engineering Constitution (`AGENTS.md` Template)

> Copy this template into a project root as `AGENTS.md` and customize the bracketed project details. Every agent (Orchestrator, Builder, Auditor) must obey it without exception.

## 1. Hardware, Storage & Hot-Path Invariants
- Keep large weights, datasets, and raw traces on `<remote-storage / NVMe path>`; never bloat the laptop workspace or Git repo with raw binaries.
- Preserve required cluster daemons/network relays (`SSH`, `HTTP proxy`, `swap`) and keep conflicting services stopped; maintain at least **`>= <30 GiB>`** free disk on every compute node before and after runs.
- **Hot-path iron law**: Never add synchronous probes, verification forwards, payload hashes, or extra polling loops to the serving hot path; keep all physical memory, in-flight reader, completion, and lifecycle fences intact.

## 2. Top-Down Methodology & 5% Pareto Gate (Anti-Fragmentation)
- **Global budget first**: Before investing `> 15 minutes` in any optimization or debugging rabbit hole, calculate its exact share (`%`) of **full-workload end-to-end latency/cost**.
- **`< 5%` Pareto pruning**: Secondary artifacts contributing `< 5%` of total E2E (micro-bubbles, single-step numerical drift, zero-cost theoretical opportunities that collapse below 5% once real overhead is priced) receive one line of notes and are **skipped**—never spawn a new experiment layer or hardware run for them.
- **Three-stage velocity loop**: **Calibrated offline full-trace replay (seconds per full workload) → Targeted real-hardware falsification of decisive boundaries → Frozen paired hardware runs**. Never use physical hardware as an inner heuristic tuning loop.

## 3. Stop-Loss, Pivot & Context Hygiene (Anti-"Tunnel Vision")
- **Two-round stop-loss**: If **2 consecutive** local patches fail to advance the full-workload primary metric (or flip direction from the same starting point), **STOP immediately**, zoom back out to the global time budget, and present architectural options to the human PI. Never escape high-level redesign by incrementing throwaway layer numbers (`L22/L23`).
- **Hard timeboxes**: Every autonomous `/goal` must have a **hard timebox (`<= 2h`) + single deliverable + explicit stop condition**.
- **Context hygiene**: At milestone boundaries or whenever a worker exceeds **75%** context window, persist conclusions/state to disk and run `/compact` before continuing.

## 4. Git-First Clean Engineering
- Anchor the immutable starting baseline with an annotated git tag (`baseline-pre-pivot-<YYYYMMDD>`) and evolve code directly on a `research/<topic>` branch.
- **Zero script sprawl**: Never copy-paste numbered throwaway copies into `docs/` or patch historical tarballs via string `.replace()`. Use `git worktree add` when comparing against archived baselines.
- **Seal every milestone locally**: Every independently audited milestone produces clean, reproducible local git commits + annotated tags (`m<N>-<slug>-pass` / `stoploss`) summarizing verification and metrics.
- **Safety boundaries**: Never run `git push`, never rewrite tagged history, never write credentials to disk, and strictly honor project forbidden-file exclusions (`<list forbidden test/data files here>`).

## 5. Scientific Fairness & Attribution Contract
- All compared baselines (`Static++`, `Simple`, ablations, `Full`) must share the exact same fast execution path, physical safety fences, calibrated profile, and public information boundary.
- **Zero oracle leakage**: Never peek at individual future EOS/output lengths, stopping budgets, future arrivals, or infer secret lengths from private capacity grants; never hardcode per-workload, per-model, or per-hardware rules.
- Always compare against **both** same-version baselines **and** immutable archived baselines so shared-base regressions cannot disguise themselves as wins.

## 6. Agent Collaboration Boundaries
- Enforce separation of powers: **Orchestrator/Translator** sets direction, plans milestones, translates results for the human PI, and makes pivot calls; **Builder** implements and runs sweeps; **Adversarial Auditor/Steward** reviews designs pre-implementation, independently recomputes raw receipts, enforces pre-registered gates, and owns local Git commits/tags and disk cleanup.
- Keep worker-to-worker coordination silent; only final audited receipts (or hard safety blocks) interrupt the Orchestrator.
