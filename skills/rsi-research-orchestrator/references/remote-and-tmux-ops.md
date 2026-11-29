# Local & Remote Server Orchestration Operations (tmux + SSH + Safety)

This orchestration architecture is **location-agnostic**: the Orchestrator/Translator agent (Antigravity, Claude, or another coordinator) can run on a laptop, cloud workstation, or remote Linux server while driving Codex workers either in **local `tmux`** or on a **remote server over `ssh` + `tmux`**.

---

## 1. Topology Options

### Topology A — Single-Machine Multi-Pane `tmux`
```text
tmux session: <project>
├── pane 0.0  → Worker A: Codex Builder (xhigh)
├── pane 0.1  → Worker B: Codex Auditor & Steward (ultra)
└── pane 0.2  → Orchestrator & Translator (AGY / Claude / human terminal)
```
Best when code + offline simulator run locally (and optional hardware nodes are reachable over SSH from this host).

### Topology B — Remote Orchestrator ↔ Remote GPU/Build Server Workers
```text
Local / Cloud Orchestrator (Claude / AGY)
   │  SSH ControlMaster (persistent multiplexed socket)
   ▼
Remote Research Server (Linux GPU / Cluster Headnode)
   └── tmux session: <project>
       ├── pane 0.0  → Worker A: Codex Builder (xhigh)
       └── pane 0.1  → Worker B: Codex Auditor & Steward (ultra)
```
**Setup tips for Topology B**:
1. Enable SSH multiplexing in `~/.ssh/config` so every remote tmux call returns in `< 100 ms`:
   ```sshconfig
   Host research-box
     HostName <ip-or-dns>
     User <user>
     ControlMaster auto
     ControlPath ~/.ssh/cm-%r@%h:%p
     ControlPersist 30m
     ServerAliveInterval 30
   ```
2. Keep heavy artifacts (model weights, multi-GB raw JSON traces, Docker images) strictly on the remote server's HDD/NVMe. The Orchestrator only reads compact markdown reports and summary CSVs over SSH (`ssh research-box "cat /path/to/report.md"`).
3. Use [scripts/tmux_orchestrator.sh](../scripts/tmux_orchestrator.sh) with `TMUX_HOST="research-box"` so the exact same commands (`status`, `compact`, `send`) work identically locally and remotely.

---

## 2. Reliable `tmux` Dispatch & `/compact` Mechanics

### Avoiding Split Prompts on Long `/goal` Messages
Passing very long strings with special characters or newlines through raw `tmux send-keys -l` can occasionally split mid-sentence or leave text sitting unsubmitted in the input box.
- **Preferred method**: Load text into a named tmux buffer and paste it atomically (`scripts/tmux_orchestrator.sh send`), then press `Enter` (and for Codex `/goal` slash commands, wait `0.8–1.0 s` and press `Enter` once more to confirm if autocomplete pops up).
- **Mandatory post-send check**: Wait `2 s` and `tmux capture-pane -p -S -12` to confirm the worker switched from `Ready` to `Working` / `Pursuing goal`.

### Reliable `/compact` Sequence for Codex TUI
Whenever a worker's context exceeds **65–75%** (or between major milestones):
1. Ensure all reports/state are persisted to disk first.
2. Send: `Escape` → `sleep 0.3` → `-l "/compact"` → `sleep 0.3` → `Enter` → `sleep 0.5` → `Enter`.
3. Poll pane footer every `2 s` until `Ready` reappears with `< 20%` context used (typically 20–75 s). Only then dispatch the next milestone.

---

## 3. Forked-Session Isolation Rule (CRITICAL)

When the human PI **forks** an orchestrator conversation to do side work (e.g., drafting a paper section, creating skills, or exploring a side question):
- **NEVER** send keys to, compact, interrupt, or inspect/modify files actively being written by live worker panes owned by the parent conversation.
- **NEVER** touch physical testbed hardware currently locked by the parent conversation.
- If the forked conversation needs its own Codex helper, create a **brand-new, distinctly named tmux session** (e.g., `tmux new-session -d -s rsi-helper`) in an isolated directory or `git worktree`!

---

## 4. Credential, Packaging & Disk Safety

1. **Zero Credentials on Disk**:
   - If the PI authorizes a temporary password for remote hardware cleanup, pass it **strictly in-memory** (e.g., via stdin pipe to `sudo -S`), **never** write it to any plan markdown, script, log, report, command-history file, or git commit, and never echo it to stdout.
   - Before every commit, the Auditor verifies zero credential strings appear in `git diff`.
2. **Cross-Architecture Packaging Guard**:
   - When deploying pure-Python code from a macOS/x86 host to Linux/ARM edge boards or GPU nodes, explicitly exclude compiled host artifacts (`*.so`, `*.dylib`, `*.o`, `*.pyc`, `__pycache__`) from the source tarball while preserving intentional target-arch native binaries (e.g., `aarch64` `bridge.so`).
3. **Host `/tmp` & Remote Node Disk Hygiene**:
   - Large offline replay sweeps quickly accumulate 20–50 GiB of raw JSON logs in `/tmp` (or `/private/tmp` on macOS).
   - Once a milestone's summary CSVs, reports, and audit receipts are committed & tagged in Git, have the **Steward (`0.1`)** run `lsof` to confirm zero open handles, strictly skip active daemon/IDE/system paths (`codex-daemon-*`, `codex-browser-use`, `com.openai.*`, sockets, active run dirs), delete only verified sealed scratch directories, and log exact freed GiB.
   - On physical testbed nodes, maintain a hard free-disk safety floor (e.g., `>= 30.5 GiB` pre-launch, `>= 30 GiB` absolute minimum) checked automatically before and after every single arm.
4. **Git-First Hygiene**:
   - Anchor immutable baselines with annotated tags (`baseline-*`).
   - Evolve production code directly on `research/<topic>` branches; commit every audited milestone with a structured summary (`Verify:` + `Result:`).
   - Never run `git push`, rewrite tagged history, or touch forbidden test/submodule paths without explicit PI instruction.
