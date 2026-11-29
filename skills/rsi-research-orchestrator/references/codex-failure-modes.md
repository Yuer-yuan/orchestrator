# Observed Codex Weaknesses & Battle-Tested Countermeasures

These failure modes were distilled from a 10-milestone distributed ML-systems campaign (offline simulation + real 4×Jetson hardware). Every countermeasure below was verified in practice.

---

## 1. Tunnel Vision & Local-Minimum Fixation ("死脑筋")

**Symptom**: Left to iterate autonomously, Codex happily increments layer/version numbers (`L21 → L22 → L23`), adds increasingly intricate simulator detail, or chases 0.5% micro-anomalies without stepping back to ask whether the underlying paradigm has hit a ceiling.
- *Real example*: Making a discrete-event calendar *more* detailed across two milestones (`stage_clock` + 3-point minimax) actually made the fixed baseline 4–9% *slower* and exploded decision CPU from `4 ms` to `118 ms` while flipping 9–11/16 workloads across horizons.

**Countermeasures**:
1. **Top-Down E2E Budget First**: Require a 100%-closed end-to-end breakdown before investing >15 min in any mechanism.
2. **5% Pareto Gate**: Any phenomenon contributing `< 5%` of total E2E latency gets 1 note line and is skipped.
3. **Mandatory Architectural Pivot Pause**: After **2 consecutive stop-losses** inside the same algorithmic paradigm, forbid another incremental patch. Force a zoom-out audit and present architectural alternatives to the human PI.

---

## 2. Cryptic, Hyper-Compressed, Defensive Reporting ("表达费解")

**Symptom**: Codex writes ultra-dense technical receipts packed with shorthand (`H64`, `RID·s`, `1888/1888`, `85+4/318/64`, `0.9447/0.9152`, `3/8 dual wins`) and defensive caveats. Even when it achieves a genuine breakthrough, a human PI cannot tell *what physically happened* or *what decision to make next*.

**Countermeasures**:
1. **Never forward raw Codex output directly to the PI** as your final answer.
2. Always run it through the **Executive Translation Layer** ([executive-translation.md](./executive-translation.md)): explain the physical cause on actual machines/queues in plain language, highlight only decision-relevant tables, and frame explicit options.

---

## 3. Confusing "Wait Exposure" with "Recoverable Net Gain"

**Symptom**: Codex measures that requests spend `27.8%` of E2E waiting behind locked live KV (or `17.5%` waiting on finite leases, or `10.6%` blocked by non-resident KV reservations) and treats that exposure as an expected speedup.
- *Real example*: Once real 8 GiB peak memory limits and calibrated 1 GbE network transfer costs (`63–97 MB/s` + `0.38 s` control/retire) were applied to `39,625` migration candidates, the `27.8%` live-KV "opportunity" collapsed to **`0.604%` net E2E** (and `0.00%` on the supposed worst hotspot because 100% failed post-migration weight funding!).

**Countermeasures**:
1. **Mandate Calibrated Net-Opportunity / Closed-Loop Causal Probes in Phase A**: Before implementing any complex mechanism, test a cheap closed-loop counterfactual or physically constrained net-benefit calculation.
2. **Kill illusions before coding**: A 20-minute calibrated falsification saves weeks of wasted system engineering *and* yields a strong quantitative negative result for the paper.

---

## 4. Soft-Denominator Drift vs. Over-Rigid Stoploss Blindness

**Symptom (Builder side)**: When evolving a shared base alongside a new policy, the Builder may accidentally regress `Static++` by +5–10%—making the new policy look artificially good relative to the weakened same-version baseline.

**Symptom (Auditor side)**: Conversely, an ultra-strict Auditor faithfully enforces pre-registered aspirational thresholds and tags a genuinely major breakthrough (`−20%` vs baseline, `4.5 ms` CPU, `−34%` on the target failure case) as `stoploss` because one secondary gate missed by `0.0014` (`0.9014` vs `0.90`).

**Countermeasures**:
1. **Multi-Denominator Accounting**: Always evaluate against *both* the same-version baseline **and** the immutable archived baseline tag (plus the previous best policy).
2. **Keep Auditor Strict, Let Orchestrator Interpret Strategically**: Never pressure the Auditor to relax pre-registered gates post-hoc (their rigidity is your integrity shield!). Instead, as Orchestrator, read the full gate table, explain transparently to the PI *why* the Auditor tagged `stoploss`, and distinguish "missed aspirational offline bar by 0.1%" from "fundamental mechanism failure."

---

## 5. Premature Complexity & Zero-Value Add-Ons

**Symptom**: Builders often bundle 2–3 clever mechanisms together ("main rule + extra support points + fallback heuristic"). Without single-step ablation, a zero-gain or harmful add-on piggybacks on the main rule.
- *Real example*: A clean 1-rule persistent-session PP-width cap delivered 100% of a `−5.4%` E2E win, while a bundled "extra narrow support point" add-on gave `0.000` gain at `H=64` and actively hurt `H=128` by `+438 RID·s`.

**Countermeasures**:
1. **Mid-Stage Adversarial Review**: Have Worker B prune speculative add-ons *before* Phase B starts.
2. **Mandatory Single-Step Ablation Ladder**: Every mechanism gets its own named arm in the evaluation matrix; anything failing to show clean incremental gain gets dropped before hardware validation.

---

## 6. Context Saturation & Silent Degradation (`> 75%` Window)

**Symptom**: After 1–2 long milestones, a Codex worker at 75–85% context starts forgetting earlier constraints, repeating checks, or drifting from the plan.

**Countermeasures**:
1. **Check pane context % before every dispatch**.
2. **Proactive `/compact` at Milestone Boundaries**: Persist reports/state to disk first, run `/compact` (via `scripts/tmux_orchestrator.sh`), and confirm `Ready` at `< 20%` context before launching the next `/goal`.

---

## 7. Noisy Chatter & Orchestrator Context Burn

**Symptom**: If workers report progress after every sub-step, the Orchestrator burns context/quota just acknowledging intermediate pings.

**Countermeasures**:
1. **Silent Worker-to-Worker Loop**: Builder (`0.0`) ↔ Auditor (`0.1`) handle Phase A review, Phase B handoff, and up to 1 audit return-fix directly between themselves.
2. **Single Final Receipt**: Explicitly instruct both workers *"Do not ping Orchestrator (`0.2`) during intermediate steps; only Auditor sends ONE final signed receipt after local sealing (or on a hard safety block)."*

---

## 8. Unintended Side Effects in Shared Infrastructure

**Symptom**:
- Leaving tens of gigabytes of raw JSON replay scratch in `/tmp` (`40+ GiB`);
- Packaging host macOS `.so` binaries into Linux/ARM remote deployment tarballs;
- Touching active hardware/tmux panes from a forked session;
- Accidentally echoing or committing credentials during remote maintenance.

**Countermeasures**:
1. Assign **Infrastructure & Cleanup Stewardship** exclusively to Worker B (checked with `lsof`, never touching running services/weights/swap/active mounts).
2. Always filter host build artifacts (`*.so`, `*.o`, `*.pyc`) when bundling cross-platform source tarballs.
3. Enforce **Zero Credentials on Disk** (in-memory stdin pipes only; audit `git diff` before sealing).
4. Enforce **Fork Isolation**: forked conversations must never interact with live worker panes owned by the parent conversation.
