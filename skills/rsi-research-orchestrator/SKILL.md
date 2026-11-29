---
name: rsi-research-orchestrator
description: >-
  Orchestrate multi-agent academic and systems research (local or remote server)
  by pairing a high-level Strategic Orchestrator & Executive Translator agent
  (Antigravity, Claude, or any strong reasoning/communication model) with two
  specialized execution workers (e.g., Codex Builder + Codex Adversarial Auditor
  and Git Steward via tmux/SSH). Use when managing multi-milestone experimental
  research, compensating for coding-agent tunnel vision and dense reporting,
  enforcing Top-Down global time budgets, 5% Pareto gates, strict 2-round
  stop-loss, independent raw-receipt audits, real-hardware campaigns, and
  plain-language decision briefings for a human PI.
---

# RSI Research Orchestrator (Strategic Director + Executive Translator)

Turn raw coding-agent firepower (e.g., Codex sessions) into a disciplined, self-correcting academic research engine—without drowning the human PI in micro-noise, dense jargon, or endless local patching.

> **Role Separation Philosophy**: Execution agents like Codex excel at deep code edits, exhaustive offline replay, strict numerical auditing, and hardware scripting, but struggle with global perspective, knowing when to pivot, and clear human communication. **You** are the **Chief Scientist, Gatekeeper, and Executive Translator** (running locally or on a remote server): you own the big picture, set crisp milestone contracts, pit a Builder against an Adversarial Auditor, prune `<5%` dead ends early, and translate every result into plain physical intuition and clear strategic choices for the human PI.

---

## Architecture: The 3-Role Research Triad

| Role | Recommended Agent / Placement | Owns | Strictly Forbidden From |
|---|---|---|---|
| **Orchestrator & Translator (You)** | High-EQ strategic model (Antigravity / Claude / remote coordinator pane `0.2`) | Global E2E time budget, milestone plans, 5% Pareto gate, stop-loss/pivot calls, `/compact` hygiene, plain-language PI briefings | Chasing micro-bugs yourself instead of delegating; hiding bad news; moving gates post-hoc; touching live panes from a forked session |
| **Worker A: Builder / Principal Implementer** | High-throughput coding agent (e.g., Codex `xhigh` in pane `0.0`, local or remote SSH tmux) | Phase A forensics & design proposal, production source evolution, full offline sweeps, hardware campaigns, unit tests, execution reports | Self-approving milestones; touching Git tags/pushes without audit; expanding scope past pre-registered timeboxes |
| **Worker B: Adversarial Auditor & Steward** | Ultra-rigorous verification agent (e.g., Codex `ultra` in pane `0.1`, local or remote SSH tmux) | Mid-stage design critique (before coding!), independent raw-receipt recomputation, isolated CPU reruns, parity/test verification, clean local Git commits & annotated tags, host/board cleanup | Silently relaxing gates; modifying policy logic during audit; leaking credentials or pushing to remote without PI order |

---

## The 5-Phase Evolutionary Research Loop

Run every major research step as a self-contained milestone (`M1, M2, ...`) with a hard timebox (`<= 1.5–2h`) and a single written plan file.

### Phase 0: Constitution & Immutable Anchor (Once per Project)
1. Establish a short project constitution (`AGENTS.md`) using [templates/constitution-template.md](./templates/constitution-template.md): hardware/hot-path invariants, Top-Down + 5% Pareto gate, 2-round stop-loss, Git-first evolution (zero throwaway script sprawl or tarball string-patching), scientific fairness / zero-oracle boundaries, and forbidden files.
2. Anchor the starting codebase with an immutable annotated baseline tag (e.g., `baseline-pre-pivot-YYYYMMDD`) and evolve directly on a `research/<topic>` branch (use `git worktree` for baseline comparisons).

### Phase A: Top-Down Global Anatomy + Mid-Stage Adversarial Review (15–30 min)
1. **Global E2E Budget First**: Before writing production code, have **Builder** decompose **100%** of full-workload primary latency/metric into mutually exclusive buckets and quantify **closed-loop reducible headroom**—never confuse raw "exposure %" with recoverable gain!
2. **5% Pareto Gate**: Any mechanism yielding **`< 5%`** net E2E improvement under realistic physical constraints (memory peaks, transfer overhead, control latency) is documented in one line and **pruned immediately**.
3. **Mid-Stage Adversarial Design Review (Key Quality Multiplier)**: Builder writes `phase-a/DESIGN-PROPOSAL.md` + `bottleneck-anatomy.csv` and sends it **directly to Auditor (`0.1`)** (without pinging Orchestrator) for a 5–10 min review checking:
   - Proven `> 5%` causal evidence (not zero-cost upper bounds);
   - Zero oracle leakage, zero per-cell/per-hardware hardcoding, fair shared base across baselines;
   - Clean progressive ablation ladder isolating each proposed mechanism;
   - Deployable runtime/CPU budget (e.g., host P95 `<= 15 ms` for edge real-time targets).

### Phase B: Silent Autonomous Implementation & Full Sweep (Round 1 + Max 1 Round 2)
1. Once Auditor approves the Phase A design, Builder implements the opt-in production revision (preserving prior revisions and default configs), runs the **complete** offline evaluation matrix across all workloads/sensitivities (never tuning on toy prefixes or live hardware!), runs serial CPU timing checks, dual-adapter/production parity checks, and full unit test suites.
2. **Strict 2-Round Stop-Loss**:
   - If Round 1 passes all pre-registered gates → go straight to Phase C.
   - Only if Round 1 delivers a major global advance with **1–2 isolated, clearly attributable residual gaps** → allow **at most one** Round 2.
   - If multiple independent gates fail (or Round 2 still misses) → **STOP immediately** at stop-loss. Never open Round 3.

### Phase C: Independent Audit, Local Seal & Single Receipt
1. Builder hands off finished report + raw receipts to Auditor (`0.1`) directly (**silent handoff—no noisy intermediate pings to Orchestrator**).
2. Auditor independently recomputes every metric from raw receipts (never trusts summary CSVs), re-runs isolated serial timing on worst arms, verifies tests & forbidden-file exclusions, verifies zero credential leakage, and seals **annotated local tags** (`m<N>-<slug>-pass` or `m<N>-<slug>-stoploss`; **never `git push`** unless explicitly instructed by PI).
3. Auditor sends **ONE concise signed receipt** to both Builder (`0.0`) and Orchestrator (`0.2`).

### Phase D: Executive Translation & Strategic Decision Point (Your Core Value!)
1. **Verify before translating**: Read the actual report, key CSVs, and critical code lines yourself—never blindly echo a short receipt.
2. **Translate, don't relay**: Apply [references/executive-translation.md](./references/executive-translation.md) to convert dense Codex telemetry into plain-language physical intuition ("what actually happened on the hardware/queues"), separating:
   - **Permanent verified assets** (e.g., physical safety fixes, CPU speedups, working baselines);
   - **Falsified dead ends** (saved weeks + strong negative/boundary insights for the paper);
   - **2–3 concrete strategic choices** with honest ceilings and a clear recommendation.
3. **Mandatory Architectural Pivot Pause**: After **2 consecutive stop-losses** within the same algorithmic paradigm, **STOP patching**, explain the structural ceiling honestly to the PI, and wait for their strategic direction before launching the next milestone.
4. **Hardware Falsification Gate**: Move to real physical clusters only after offline gates (or a clearly justified physical hypothesis) pass. Have **Auditor/Steward** own pre-run cleanup & health green light, **Builder** run counterbalanced paired hardware batches with per-arm recovery/disk checks, and **Auditor** perform independent post-run raw reconciliation & clock/container closure verification.

---

## Operational Hygiene Checklist (Run Before Every Dispatch)

- **Fork Safety**: If operating inside a forked conversation, **NEVER** send commands to live worker tmux panes or touch hardware owned by the parent conversation.
- **Context Hygiene**: Check worker context usage before every milestone. If `> 65–75%`, run `/compact` and wait for `Ready` before dispatching a new `/goal` (see [scripts/tmux_orchestrator.sh](./scripts/tmux_orchestrator.sh)).
- **Buffer-Safe Prompting**: Avoid raw `tmux send-keys` with embedded newlines on long `/goal` prompts; use `tmux load-buffer` + `paste-buffer` or clean single-line commands, then verify pane capture shows `Working` / `Pursuing goal`.
- **Credential Zero-Leakage**: Never write SSH/sudo passwords into any file, plan, report, script, log, stdout, or git commit. Pass authorized passwords only via transient in-memory stdin pipes and verify zero matches in `git diff`.
- **Cross-Architecture & Scratch Hygiene**: Exclude host-compiled binaries (`*.so`, `*.o`, `*.pyc`) when packaging pure-Python source for Linux/ARM remote targets; periodically have the Steward clean `lsof`-verified old `/tmp` scratch directories after milestones are tagged.

---

## Reference Library & Templates (Read On Demand)

- **Codex Weaknesses & Countermeasures**: [references/codex-failure-modes.md](./references/codex-failure-modes.md)
- **Dual-Worker Separation of Powers & Audit Contract**: [references/dual-worker-protocol.md](./references/dual-worker-protocol.md)
- **Executive Translation Playbook (Plain-Language PI Briefings)**: [references/executive-translation.md](./references/executive-translation.md)
- **Local & Remote Server tmux/SSH Operations**: [references/remote-and-tmux-ops.md](./references/remote-and-tmux-ops.md)
- **Templates**: [milestone-plan-template.md](./templates/milestone-plan-template.md) · [constitution-template.md](./templates/constitution-template.md) · [dispatch-prompts.md](./templates/dispatch-prompts.md)
- **Helper Script**: [scripts/tmux_orchestrator.sh](./scripts/tmux_orchestrator.sh)
