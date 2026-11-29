# Milestone `<N>`: `<Short Goal Title>` (`<YYYY-MM-DD>`)

> **Objective**: `<1–2 sentences stating the concrete scientific/engineering hypothesis and exact target deliverable.>`
>
> **Starting Anchor**:
> - Code repo (`<branch>`): `<commit-sha>` (`tag: <prior-tag>`)
> - Evidence/root repo (`<branch>`): `<commit-sha>` (`tag: <prior-tag>`)
>
> **Hard Boundaries**:
> - Mode: `<Offline-only (DO NOT touch physical cluster) | Paired hardware campaign>`
> - Total Timebox: **`<= <1.5 or 2> hours`** (including Phase A adversarial review & final independent audit/seal)
> - Stop-Loss: Strict 2-round cap in Phase B (Round 1 + at most 1 conditional Round 2; **NEVER start Round 3**)
> - Git/Safety: **NO `git push`**, do not touch forbidden tests/submodules/archived baselines, zero credentials on disk, keep all physical safety fences intact, zero oracle/future leakage, zero per-workload or per-hardware hardcoding.

---

## 1. Phase A: Top-Down Global Anatomy + Adversarial Design Review (`<= 20–30 min`)

1. **Global Metric Breakdown**: Decompose **100%** of full-workload primary E2E metric into mutually exclusive buckets (`phase-a/bottleneck-anatomy.csv`).
2. **Causal Net-Opportunity Check (`> 5%` Pareto Gate)**: Run closed-loop counterfactual or physically constrained net-benefit checks (including real peak memory, transfer, and control costs—never confuse raw wait exposure with recoverable gain!). Prune anything `< 5%`.
3. **Mid-Stage Adversarial Design Review (`Worker A → Worker B`)**:
   - Worker A writes `phase-a/DESIGN-PROPOSAL.md` detailing: exact physical mechanism(s), fairness/zero-oracle proof, ablation ladder, and CPU/memory budget.
   - Worker B reviews within 5–10 min (max 1 fast revision round) and replies directly to Worker A (do not ping Orchestrator).

---

## 2. Phase B: Implementation, Progressive Ablation & Full Sweep (Round 1 + Max 1 Round 2)

1. **Production Evolution**: Implement approved design in real production source under an opt-in revision flag (`--v<K>`), preserving all prior modes and default baselines.
2. **Fair Comparison & Ablation Ladder** (all arms share identical fast path, physical fences, profile, and public inputs):
   - Arm 1: `<Strong Static / Reference Baseline>` (verify 100% match against prior signed controls)
   - Arm 2: `<Previous Best Dynamic Baseline>`
   - Arm 3: `<Single-Mechanism Ablation>` (if >1 mechanism proposed)
   - Arm 4: `<Full Proposed Method>`
3. **Full Matrix & Verification**:
   - Complete evaluation across all workloads × sensitivity dimensions (e.g., multiple horizons / read states / traffic regimes).
   - Isolated serial timing qualification for decision latency & total drain time.
   - Production-checkout vs. adapter bit-exact parity (`0.000 s` max diff) + full unit/regression/physical-contract test suites.
4. **Conditional Round 2 Trigger**:
   - Pass all gates in R1 → proceed straight to Phase C.
   - Clear global advance + only 1–2 isolated, clearly diagnosable residual gaps → allow 1 Round 2.
   - Multiple independent gate failures → stop at R1 stop-loss (no R2).

---

## 3. Pre-Registered Pass Gates (Unrounded; Never Relaxed Post-Hoc)

| Gate Dimension | Exact Pass Criterion |
|---|---|
| **1. Safety & Completeness** | `100%` arms drained cleanly, `0` physical capacity/OOM fence violations, worker fences unchanged. |
| **2. Real-Time Solver CPU** | Serial worst decision P95 `<= <10 or 15> ms` (isolated audit reruns `<= 18.5 ms`), full trace drain `< 10 s`. |
| **3. Primary Metric vs. Strong Baselines** | Geomean vs. Strong Static `<= <X>`; vs. Previous Dynamic `<= <Y>`; key target cells pass cleanly. |
| **4. Sensitivity / Robustness** | Zero losing sensitivity setting (e.g., all horizons `< 1.00`); strict sign flips `<= <K>` (separate ties cleanly into `wins/ties/losses`!). |
| **5. Tail Latency Guardrails** | P95 E2E / TTFT / TPOT `<= 1.10×` across key baselines (breaches `<= <M>` and zero `> 1.15×` blowups). |
| **6. Parity, Tests & Audit** | Dual-adapter bit-exact parity; all unit/native/physical tests green; independent raw-receipt recomputation by Worker B. |

---

## 4. Dual-Worker Collaboration & Silent Handoff

- **Worker A (`pane 0.0`)**: Runs `/goal`, logs progress to `AUTONOMOUS-LOG-M<N>.md`, writes final report `MILESTONE<N>-REPORT.md`, coordinates directly with Worker B for Phase A review & Phase C audit. **Do not ping Orchestrator (`0.2`) during intermediate steps.**
- **Worker B (`pane 0.1`)**: Performs mid-stage design critique → independent end-of-milestone raw-receipt recomputation, isolated serial CPU reruns, test verification, zero-credential check, clean dual-repo local commit + annotated tag **`m<N>-<slug>-pass`** (or **`m<N>-<slug>-stoploss`**), NO `git push`. Sends **ONE** final signed receipt to `0.0` and `0.2`.
