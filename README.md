# RSI — Research Systems Intelligence Skill Kit

A collection of skills for academic and systems research on local machines and remote servers. The core workflow pairs a strategic orchestrator with a builder and an independent auditor, using `tmux` and optional SSH for worker handoffs.

## Quick start

```bash
git clone https://github.com/Yuer-yuan/orchestrator.git
cd orchestrator
rsi_root="$(pwd -P)"
```

1. Add [`rsi-research-orchestrator`](skills/rsi-research-orchestrator/SKILL.md) to your agent's skill directory using one of the installation options below.
2. Set your project's rules with the [constitution template](skills/rsi-research-orchestrator/templates/constitution-template.md) and plan the first experiment with the [milestone template](skills/rsi-research-orchestrator/templates/milestone-plan-template.md).
3. Start the builder and auditor in separate `tmux` panes. Adapt the [dispatch prompts](skills/rsi-research-orchestrator/templates/dispatch-prompts.md) and use the [tmux and SSH guide](skills/rsi-research-orchestrator/references/remote-and-tmux-ops.md) for handoffs.

---

## 1. Core Orchestration Skill

### `skills/rsi-research-orchestrator/`
Distilled from a real 10-milestone distributed ML-systems campaign (offline simulation + real 4×Jetson hardware). Specifically engineered to compensate for coding agents' two biggest blind spots—**tunnel vision / micro-noise fixation** and **cryptic, hard-to-digest reporting**—while maximizing their deep coding and auditing superpowers:
- **3-Role Triad**: Orchestrator & Executive Translator (`0.2`) + Builder (`0.0`, `/goal`) + Adversarial Auditor & Git/Cleanup Steward (`0.1`).
- **Mid-Stage Adversarial Design Review**: Auditor reviews Builder's Phase A time budget and `DESIGN-PROPOSAL.md` *before* production coding begins.
- **Top-Down + 5% Pareto Gate**: Kill `<5%` illusions with calibrated closed-loop checks before building heavy infrastructure.
- **Strict 2-Round Stop-Loss & Pivot Pause**: Stop after 2 rounds (and zoom out after 2 consecutive stop-losses) instead of endlessly incrementing patch numbers.
- **Silent Handoff & Context Hygiene**: Proactive `/compact` between milestones + worker-to-worker handoff with ONE final audited receipt back to the Orchestrator.
- **Executive Translation Layer**: Turns dense telemetry into plain-language physical intuition, permanent-asset vs. falsified-dead-end accounting, and 2–3 crisp PI choices.
- **Local & Remote Server Ready**: Includes [`scripts/tmux_orchestrator.sh`](./skills/rsi-research-orchestrator/scripts/tmux_orchestrator.sh) supporting both local `tmux` and remote `TMUX_HOST="user@server"` SSH multiplexing.

---

## 2. Complete Curated Academic Research Companion Skills (`skills/`)

Covers the full **Idea → Literature → Experimentation → Figures → Paper → Rebuttal** lifecycle:

| Stage | Skill | What It Does |
|---|---|---|
| **Ideation & Critique** | `idea-evaluator` | 5-dimension evaluation (Higher / Faster / Stronger / Cheaper / Broader), novelty check, and fatal-flaws reviewer audit before committing to a paper scope. |
| **Stress-Testing** | `grilling` | Relentless interactive interrogation to expose weak assumptions, missing baselines, and hidden flaws in a research plan. |
| **Literature & Reading** | `academic-search` | Multi-database paper search (arXiv, Semantic Scholar, OpenAlex, Crossref, PubMed, IEEE/ACM), citation analysis, and BibTeX export. |
| **Literature & Reading** | `paper-ingest` | Converts paper PDFs / saved HTML into clean single-column Markdown, images, and structured tables for deep reading. |
| **Design & Planning** | `brainstorming` | Explores research/design intent and tradeoffs before writing code. |
| **Design & Planning** | `writing-plans` | Turns specs into crisp, verifiable multi-step engineering plans. |
| **Systems Execution** | `systems-research-velocity` | Anti-fragmentation playbook: 100%-closed E2E time budget, 5% Pareto gate, calibrated offline replay first, Git-first evolution, 2-round stop-loss. |
| **Multi-Agent Orchestration** | **`rsi-research-orchestrator`** | **End-to-end 3-role orchestration, Codex failure-mode countermeasures, adversarial review/audit, remote tmux ops, and plain-language PI translation.** |
| **Paper Figures** | `systems-paper-figurecraft` | Editable publication-grade vector architecture, scheduling, protocol, and mechanism diagrams for computer-systems papers. |
| **Scientific Diagrams** | `draw-science` + `research-draw` + `add-svg` | Publication-style scientific flowcharts, graphical abstracts, and custom SVG glyphs in editable `.drawio` / SVG / PDF format. |
| **Writing & Peer Review** | `academic-research-suite` | Full ARS research-to-paper suite: literature review, outline, abstract, drafting, citation/integrity check, simulated peer review, and rebuttal audit. |

### Optional upstream skills

The upstream skills below use Git submodules. From a Git clone, run this after cloning or pulling an update to make them available.

```bash
git submodule update --init --depth 1
```

| Skill entry | Submodule | Pinned upstream version |
|---|---|---|
| `grilling` | `.upstream/mattpocock-skills` | [Matt Pocock's skills `bbadaa6`](https://github.com/mattpocock/skills/tree/bbadaa631c37af594e5a05c9cefacd9956136b18/skills/productivity/grilling) |
| `academic-research-suite` | `.upstream/ars-codex` | [ARS-Codex `v3.24.5+codex.1`](https://github.com/Imbad0202/academic-research-skills-codex/releases/tag/v3.24.5%2Bcodex.1) |
| `academic-search` | `.upstream/academic-search` | [Academic Search `v1.4.0` (`b9b692e`)](https://github.com/ustc-ai4science/academic-search/commit/b9b692ed1334c858eb42d1f2710ccfcae1a43eb8) |
| `idea-evaluator` | `.upstream/supervisor-skills` | [Supervisor-Skills `364d962`](https://github.com/HKUSTDial/Supervisor-Skills/tree/364d96236dab51eacbeb45bcfb56ebd7e3938d5c/skills/idea-evaluator) |
| `brainstorming`, `writing-plans` | `.upstream/superpowers` | [Superpowers `v7.0.2`](https://github.com/obra/superpowers/releases/tag/v7.0.2) |
| `systems-paper-figurecraft` | `.upstream/systems-paper-figurecraft` | [Systems Paper Figurecraft `d4bd2f6`](https://github.com/Jinghao-coding/systems-paper-figurecraft/tree/d4bd2f66267eae95aba531be4da6d111c613e8a7) |
| `add-svg`, `draw-science`, `research-draw` | `.upstream/research-drawio-skill` | [Research Drawio `8619cb9`](https://github.com/QIANJINYDX/research-drawio-skill/tree/8619cb9bef57a940ca1d5c54210dee87dbe067a0) |

To initialize one dependency, append its submodule path to the command. Mount skills from their existing `skills/<name>` paths on macOS and Linux. Local entry points preserve the `grilling`, `brainstorming`, and `writing-plans` invocation names and link the Superpowers workflow to RSI's templates. A plain clone includes the core orchestrator, `systems-research-velocity`, and `paper-ingest`.

For authenticated Semantic Scholar requests with `academic-search`, read `SEMANTIC_SCHOLAR_API_KEY` from your local environment and pass it as the `x-api-key` request header.

---

## 3. How to Mount & Deploy (Local or Remote Server)

### Option A — Antigravity (AGY)
Point a project's `.agents/skills.json` (or global `~/.gemini/config/skills.json`) to the clone's `skills/` directory, or symlink the core skill into a project's `.agents/skills/` directory. Replace `/path/to/project` with your project's path.
```bash
mkdir -p /path/to/project/.agents/skills
ln -s "$rsi_root/skills/rsi-research-orchestrator" /path/to/project/.agents/skills/
```

### Option B — Claude Code (Local or Remote Server)
```bash
mkdir -p ~/.claude/skills
ln -s "$rsi_root/skills/rsi-research-orchestrator" ~/.claude/skills/
```

Symlink additional skill directories the same way as your project needs them.

### Option C — Sync to a Remote Research Server
Initialize any upstream skills you want to copy before running `rsync`.
If the server has an older RSI copy with bundled skill directories, sync to a fresh destination such as `~/rsi-upstream/`. This preserves the older files and lets the updated checkout use relative symlinks.

```bash
rsync -avz --exclude=.git "$rsi_root/" user@remote-server:~/rsi-upstream/
```
Then run the Orchestrator (Claude / Antigravity / remote coordinator) with `~/rsi-upstream/skills/` mounted, driving remote `tmux` worker sessions locally on the server—or drive them from your laptop via:
```bash
TMUX_HOST="user@remote-server" "$rsi_root/skills/rsi-research-orchestrator/scripts/tmux_orchestrator.sh" status proj:0.0
```

The `paper-ingest` skill's HTML conversion runs locally. PDF conversion requires a separate `docling-converter` helper and an SSH-accessible Docling environment. [Paper ingest dependencies](skills/paper-ingest/references/environment.md).

## Licenses

RSI uses the repository's [GPL-3.0 license](LICENSE). Third-party components retain their own terms.

- `academic-search`, `grilling`, and `systems-paper-figurecraft` use MIT. [Academic Search license](https://github.com/ustc-ai4science/academic-search/blob/b9b692ed1334c858eb42d1f2710ccfcae1a43eb8/LICENSE), [Grilling license](https://github.com/mattpocock/skills/blob/bbadaa631c37af594e5a05c9cefacd9956136b18/LICENSE), [Systems Paper Figurecraft license](https://github.com/Jinghao-coding/systems-paper-figurecraft/blob/d4bd2f66267eae95aba531be4da6d111c613e8a7/LICENSE).
- Superpowers uses MIT. [Superpowers license](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/LICENSE).
- `idea-evaluator` uses CC BY-NC-SA 4.0. [Supervisor-Skills license](https://github.com/HKUSTDial/Supervisor-Skills/blob/364d96236dab51eacbeb45bcfb56ebd7e3938d5c/LICENSE).
- ARS-Codex and its bundled ARS and Experiment Agent sources use CC BY-NC 4.0. [ARS-Codex license](https://github.com/Imbad0202/academic-research-skills-codex/blob/5209413f5677b8b3b545ed2b2ea5bd264cc114c6/LICENSE), [upstream source revisions](https://github.com/Imbad0202/academic-research-skills-codex/blob/5209413f5677b8b3b545ed2b2ea5bd264cc114c6/skills/academic-research-suite/manifest.json).
