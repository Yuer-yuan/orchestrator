# Ready-to-Use Dispatch Prompt Templates

Use [../scripts/tmux_orchestrator.sh](../scripts/tmux_orchestrator.sh) to deliver these prompts atomically via tmux buffers (works locally and over SSH!).

---

## 1. Worker B (`pane 0.1` — Auditor & Steward) Standby + Mid-Stage Review Brief

```text
[from orchestrator] Starting Milestone <N> (<short title>, <=<1.5 or 2>h, <offline-only / board campaign>, NO git push, DO NOT touch <forbidden files>).
First read `<path/to/MILESTONE-N-PLAN.md>` to review the full gates, fairness contract, and ablation ladder.
<OPTIONAL: First execute Step 0 safe cleanup of sealed /tmp scratch dirs after verifying zero open handles with lsof; strictly avoid daemon/system/active files and log freed GiB.>
Then stand by for two duties:
1) Mid-stage adversarial design review: when Worker A (`<pane 0.0>`) delivers Phase A `bottleneck-anatomy.csv` and `DESIGN-PROPOSAL.md`, review within 5–10 min for: (a) >5% closed-loop Pareto evidence, (b) zero oracle / zero per-cell or per-hardware hardcoding, (c) clean ablation ladder, and (d) deployable CPU/memory budget. Reply directly to `<pane 0.0>` (do not ping `<pane 0.2>`).
2) Final independent audit & local dual-repo seal: recompute all metrics directly from raw receipts, run isolated serial timing checks on worst arms, verify parity & full test suites, verify zero credential leakage, commit cleanly, and apply annotated local tag `m<N>-<slug>-pass` (or `m<N>-<slug>-stoploss`). Send ONE concise final signed receipt to both `<pane 0.0>` and `<pane 0.2>`.
```

---

## 2. Worker A (`pane 0.0` — Builder) Bounded `/goal` Dispatch

```text
/goal Strictly execute `<path/to/MILESTONE-N-PLAN.md>` for Milestone <N> (<short title>, <=<1.5 or 2>h hard timebox including both reviews & audit, strict 2-round stop-loss, <offline-only / board campaign>, NO git push, DO NOT touch <forbidden files>). Starting anchor: `<prior-tag>`.
Workflow:
1) Phase A (<=20–30 min): Produce 100%-closed E2E bottleneck anatomy (`phase-a/bottleneck-anatomy.csv`) and closed-loop causal checks (>5% Pareto gate); submit `phase-a/DESIGN-PROPOSAL.md` directly to Worker B (`<pane 0.1>`) for adversarial design review (do not ping `<pane 0.2>`).
2) Phase B: After Worker B approves, implement opt-in `--v<K> --production` cleanly in real source (preserving prior modes, default configs, and physical safety fences), run the complete evaluation matrix + ablations + serial CPU timing checks + dual-adapter parity + full test suites. Allow at most 1 conditional Round 2 ONLY if R1 shows clear global progress with 1–2 isolated residual gaps; NEVER start Round 3.
3) Write `<AUTONOMOUS-LOG-MN.md>` and `<MILESTONE-N-REPORT.md>` and hand off directly to Worker B (`<pane 0.1>`) for independent audit and local tag seal (do not ping `<pane 0.2>`).
Target state: Worker B independently verifies and seals `m<N>-<slug>-pass` or `m<N>-<slug>-stoploss`.
```

---

## 3. Hardware Campaign Stage-0 Cleanup Dispatch (Worker B — Zero Credentials on Disk)

```text
[from orchestrator] Starting Hardware Milestone <N> Stage 0 (pre-run cluster cleanup & health gate).
Read `<path/to/BOARD-PLAN.md>`. The human PI authorized temporary board maintenance access (STRICT RULE: NEVER write any password/credential into any file, script, log, report, git commit, or stdout; pass only via transient in-memory stdin pipe to `sudo -S`).
1) Read-only inspect disk, containers, swap, clocks, and unreferenced old `/tmp/<prefix>*` directories across all nodes (`lsof` verified, non-mountpoint, never touching weights, swap, active services, or SSH/proxy relays).
2) Clean verified stale temp directories & exited run containers so every node has `>= <threshold> GiB` free, `idle=true`, conflicting services stopped, and swap healthy.
3) Save credential-free `cleanup-receipt.json`, then immediately notify Worker A (`<pane 0.0>`) that the cluster is cleared for Stage 1 (do not ping `<pane 0.2>`). Stand by for Stage 2 post-run raw reconciliation and local tag seal.
```
