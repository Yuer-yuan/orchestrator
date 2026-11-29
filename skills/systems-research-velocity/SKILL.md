---
name: systems-research-velocity
description: Anti-fragmentation playbook for systems and ML-systems research. Use before starting an optimization loop, algorithm iteration, performance benchmark, or /goal milestone on real hardware clusters.
---

# Systems Research Velocity Playbook

Prevent bottom-up micro-experiment rabbit holes, throwaway script sprawl, and tunnel vision during systems research.

## Mandatory 5-Step Loop

1. **Global E2E Time Budget (Top-Down First)**
   - Before writing any optimization or launching hardware runs, decompose **100% of full-workload E2E latency** into major buckets (e.g., admission wait, weight load/eviction, prefill, decode, migration/sync).
   - Compute a clean **opportunity frontier** (what is physically possible under relaxed constraints).
   - **Pareto 5% Gate**: Any phenomenon contributing **<5%** of full E2E latency gets 1 sentence in notes and is skipped. Never spend >15 minutes or spawn a new experiment layer on it.

2. **Calibrated Offline Full-Trace Replay First**
   - Build or reuse a fast host-side discrete-event simulator (`<= 5s` per full workload) using real resource ledgers and measured profiles.
   - Pass **3 minimal gates** (bounded to ≤2 hours, no chasing millisecond noise):
     1. Physical/causal resource semantics match real receipts.
     2. Distinguishable baseline ranking & major time buckets match real runs within 10–15%.
     3. Fast enough to sweep full workloads in seconds.
   - Iterate objectives, ablations, and edge cases **entirely in simulation** before touching physical boards.

3. **Fair Shared-Base Ablations**
   - Put all shared wins (fast dispatch, anti-thrashing eviction/retention) into the static baseline (`Static++`).
   - Isolate each claimed mechanism cleanly: `Static++` vs `Simple Local` vs `Decoupled` vs `Joint Solver`.
   - Use one physical cost unit (e.g., request-seconds) across all levers; never mix dimensionless proxies with hard lexicographic hacks.

4. **Git-First Evolution (Zero `.tgz` Splices or `L1..L21` Script Sprawl)**
   - Anchor the baseline with an immutable git tag; develop directly in clean modules on a `research/<topic>` branch or `git worktree`.
   - Commit every passing milestone with test + metric summary.
   - Never copy-paste per-layer scripts into `docs/research/` or string-patch archived tarballs.

5. **Two-Round Stop-Loss & Context Hygiene**
   - If 2 consecutive local patches fail to improve the full-workload primary metric (or flip direction), **STOP immediately**. Re-audit the global time budget and propose an architectural pivot.
   - Scope every `/goal` run to **1 milestone, ≤2 hours, 1 concrete deliverable, explicit stop point**.
   - At milestone boundaries or >75% context usage, write state to disk and `/compact`.
