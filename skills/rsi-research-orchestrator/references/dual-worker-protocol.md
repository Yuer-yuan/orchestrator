# Dual-Worker Separation of Powers & Audit Protocol

This protocol splits execution and verification across two independent worker sessions (e.g., `pane 0.0` Builder and `pane 0.1` Adversarial Auditor/Steward) coordinated by a strategic Orchestrator (`pane 0.2`).

---

## 1. Role Contracts

### Worker A — Builder / Principal Implementer (`pane 0.0`)
- **Profile**: Fast, high-capacity coding/reasoning model (e.g., Codex `xhigh`), runs bounded `/goal` milestones (`<= 1.5–2h`).
- **Responsibilities**:
  1. Execute Phase A forensics & closed-loop causal interventions;
  2. Author `phase-a/DESIGN-PROPOSAL.md` + `bottleneck-anatomy.csv` and submit to Worker B;
  3. Implement approved changes directly in production source under an opt-in revision flag (preserving prior revisions and default baselines);
  4. Run full offline matrices, serial CPU checks, dual-adapter parity checks, unit/regression tests, or paired hardware runs;
  5. Deliver final report + execution log + reproducible summary scripts to Worker B (**does not self-tag or self-seal**).

### Worker B — Adversarial Reviewer, Independent Auditor & Steward (`pane 0.1`)
- **Profile**: Maximum-rigor verification model (e.g., Codex `ultra`), runs short targeted reviews & audits (no unbounded `/goal`).
- **Responsibilities**:
  1. **Mid-Stage Adversarial Design Review (5–10 min)**: Gate Phase A → Phase B before code is written;
  2. **End-of-Milestone Independent Audit**: Recompute all tables directly from raw receipts, run isolated serial timing reruns on worst arms, verify fairness/zero-oracle/no-hardcoding contract, verify tests & forbidden-file exclusions;
  3. **Exclusive Git Steward**: Commit reviewed changes cleanly in both code & evidence repos and create annotated local tags (`m<N>-<slug>-pass` or `m<N>-<slug>-stoploss`); **never `git push`** without explicit PI instruction;
  4. **Exclusive Cleanup & Safety Steward**: Own local `/tmp` scratch cleanup (`lsof`-verified) and pre-run remote board/server disk cleanup & health sign-off before handing boards to Worker A.

---

## 2. Mid-Stage Adversarial Design Review (Phase A → Phase B Gate)

Before Worker A writes production code for Phase B, Worker B evaluates `phase-a/DESIGN-PROPOSAL.md` against **4 mandatory checks**:

1. **5% Pareto Evidence**: Does every proposed mechanism target a *closed-loop verified* `> 5%` net E2E bottleneck (not merely raw wait exposure)? Prune speculative add-ons immediately.
2. **Scientific Fairness & Zero Oracle**: Are all compared methods on the exact same shared base? Zero peeking at future EOS / request lengths / stopping budgets? Zero per-workload, per-model, or per-hardware name hardcoding? Physical safety fences untouched?
3. **Clean Ablation Ladder**: Can every claimed gain be attributed to one exact mechanism via a named ablation arm?
4. **Deployment Readiness**: Does the design stay within real-time CPU/memory limits on the target hardware (no hot-path probes, hashes, or extra polling)?

Worker B replies directly to Worker A with `APPROVED`, `CONDITIONALLY APPROVED (drop X / tighten Y)`, or `REJECTED (re-audit Z)`. Maximum **1** fast revision loop.

---

## 3. Strict 2-Round Stop-Loss Rules

- **Round 1**: Implement the Phase-A-approved design, freeze it before running the full matrix (no tuning mid-run!).
- **When Round 2 Is Permitted**: ONLY when Round 1 achieves a clear global improvement AND passes core safety/speed checks, leaving **1–2 isolated, clearly diagnosable residual gaps**.
- **When to Stop Immediately After Round 1**: If multiple independent gates fail (e.g., baseline regression + tail blowup + CPU overrun + cross-sensitivity flips), stop at R1 stop-loss. Do not burn budget on a speculative R2.
- **Hard Cap**: **NEVER start Round 3.** After 2 rounds—or after 2 consecutive stop-loss milestones in the same paradigm—seal the evidence honestly and escalate to the Orchestrator & human PI for an architectural pivot.

---

## 4. End-of-Milestone Independent Audit Checklist

Worker B verifies **all 7 items** before committing and tagging:

1. **Raw-Receipt Recomputation**: Recompute primary metrics, multi-denominator ratios, P95 tails, and ablations directly from raw per-request JSON/CSV receipts (never copy Builder's summary numbers blindly).
2. **Complete Accounting**: Zero missing/dropped failed arms; never substitute a 7-cell average for an 8-cell average when 1 arm failed—mark failed cells explicitly as undefined/failed and preserve the raw failure receipt.
3. **Isolated Timing Qualification**: Independently re-run the slowest decision-latency arm serially (multiple samples) to verify host CPU jitter and confirm bit-exact request equivalence.
4. **Code & Contract Diff Inspection**: Inspect `git diff` for hidden special-casing, oracle leakage, hot-path probes, weakened worker fences, or touched forbidden files.
5. **Test & Parity Suite**: Independently run unit tests, physical contract tests, and dual-adapter / production-checkout parity tests.
6. **Zero Credential Leakage**: Scan staged diff & reports to ensure zero passwords, tokens, or private keys appear anywhere.
7. **Clean Dual-Repo Local Seal**: Commit cleanly, apply annotated local tags (`git tag -a m<N>-<slug>-<pass|stoploss> -m ...`), leave pre-existing untouched submodules/dirty baselines intact, **do not `git push`**, and send **ONE** concise receipt to `0.0` and `0.2`.

At most **1** audit return-fix round is allowed (for verifier/script/edge-case bugs, never silent policy retuning).

---

## 5. Real-Hardware Paired Campaign Protocol

When advancing from offline pass to a real physical cluster (GPU nodes / edge boards):

1. **Stage 0 (Steward `0.1` Exclusive)**: Clean unreferenced `/tmp` / exited containers, verify disk headroom (`>= threshold`), clocks/power mode, swap, stopped conflicting services (`gdm`, `ollama`, etc.), and active proxies/relays. Write `cleanup-receipt.json` (zero credentials) and explicitly signal Builder (`0.0`) GREEN.
2. **Stage 1 (Builder `0.0` Exclusive)**:
   - Prepare & dry-run deployment packages on host *before* touching hardware (verify architecture compatibility, exclude host `*.so`).
   - Group runs by hardware preset/clock mode to minimize state transitions; counterbalance arm ordering across workloads to cancel thermal/cache drift.
   - After **every single arm**: verify qualification status, full request completion count, clean worker exit receipts, container removal, and remaining disk headroom.
   - At campaign end: restore default clocks/power state, verify 0 running containers, save `clocks-after.json`, `container-closure.json`, and `health-after.json`, and hand off to Steward (`0.1`).
3. **Stage 2 (Steward `0.1` Exclusive)**: Independently reconcile raw hardware receipts, recompute all paired tables & board decision-CPU latencies, verify zero credential leakage, seal `m<N>-board-<slug>-verified` locally (keep raw huge `.json.gz` off git), and send final receipt to `0.0` and `0.2`.
