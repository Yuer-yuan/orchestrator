# RSI — Research Systems Intelligence Skill Kit

A collection of skills for academic and systems research on local machines and remote servers. The core workflow pairs a strategic orchestrator with a builder and an independent auditor, using `tmux` and optional SSH for worker handoffs.

## Quick start

```bash
git clone --recurse-submodules https://github.com/Yuer-yuan/orchestrator.git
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

### Third-party skill directories

Each third-party repository is a Git submodule under `skills/`. When migrating a clone that already initialized the previous layout, run `git submodule deinit --all` before `git pull --ff-only`. Initialize the modules at their recorded revisions with the following command.

```bash
git submodule update --init --depth 1
```

| Directory to mount (relative to this checkout) | Source revision |
|---|---|
| `skills/mattpocock-skills/skills/productivity/grilling` | [Matt Pocock's skills `bbadaa6`](https://github.com/mattpocock/skills/tree/bbadaa631c37af594e5a05c9cefacd9956136b18/skills/productivity/grilling) |
| `skills/academic-research-skills-codex/skills/academic-research-suite` | [ARS-Codex `v3.24.5+codex.1`](https://github.com/Imbad0202/academic-research-skills-codex/releases/tag/v3.24.5%2Bcodex.1) |
| `skills/academic-search` | [Academic Search `v1.4.0` (`b9b692e`)](https://github.com/ustc-ai4science/academic-search/commit/b9b692ed1334c858eb42d1f2710ccfcae1a43eb8) |
| `skills/supervisor-skills/skills/idea-evaluator` | [Supervisor-Skills `364d962`](https://github.com/HKUSTDial/Supervisor-Skills/tree/364d96236dab51eacbeb45bcfb56ebd7e3938d5c/skills/idea-evaluator) |
| `skills/superpowers/skills/brainstorming` | [Superpowers `v7.0.2`](https://github.com/obra/superpowers/tree/22f0b463e7a5e579904dd6211a520321035526f7/skills/brainstorming) |
| `skills/superpowers/skills/writing-plans` | [Superpowers `v7.0.2`](https://github.com/obra/superpowers/tree/22f0b463e7a5e579904dd6211a520321035526f7/skills/writing-plans) |
| `skills/systems-paper-figurecraft/skills/systems-paper-figurecraft` | [Systems Paper Figurecraft `d4bd2f6`](https://github.com/Jinghao-coding/systems-paper-figurecraft/tree/d4bd2f66267eae95aba531be4da6d111c613e8a7/skills/systems-paper-figurecraft) |
| `skills/research-drawio-skill/skills/add-svg` | [Research Drawio `8619cb9`](https://github.com/QIANJINYDX/research-drawio-skill/tree/8619cb9bef57a940ca1d5c54210dee87dbe067a0/skills/add-svg) |
| `skills/research-drawio-skill/skills/draw-science` | [Research Drawio `8619cb9`](https://github.com/QIANJINYDX/research-drawio-skill/tree/8619cb9bef57a940ca1d5c54210dee87dbe067a0/skills/draw-science) |
| `skills/research-drawio-skill/skills/research-draw` | [Research Drawio `8619cb9`](https://github.com/QIANJINYDX/research-drawio-skill/tree/8619cb9bef57a940ca1d5c54210dee87dbe067a0/skills/research-draw) |

Codex registers the namespaced entries as `mattpocock-skills:grilling`, `superpowers:brainstorming`, and `superpowers:writing-plans`.

For authenticated Semantic Scholar requests with `academic-search`, read `SEMANTIC_SCHOLAR_API_KEY` from your local environment and pass it as the `x-api-key` request header.

---

## 3. How to Mount & Deploy (Local or Remote Server)

### Option A — Antigravity (AGY)
Symlink the core skill into your project's `.agents/skills/` directory. Replace `/path/to/project` with your project's path.
```bash
mkdir -p /path/to/project/.agents/skills
ln -s "$rsi_root/skills/rsi-research-orchestrator" /path/to/project/.agents/skills/
```

### Option B — Claude Code (Local or Remote Server)
```bash
mkdir -p ~/.claude/skills
ln -s "$rsi_root/skills/rsi-research-orchestrator" ~/.claude/skills/
```

To add a third-party skill, link the directory listed in the table above. For example, use `ln -s "$rsi_root/skills/superpowers/skills/brainstorming" ~/.claude/skills/` for Superpowers' `brainstorming`.

### Option C — Sync to a Remote Research Server
Initialize the submodules you want to copy, then sync the checkout to a fresh destination on the server.

```bash
rsync -avz --exclude=.git "$rsi_root/" user@remote-server:~/rsi/
```
Mount the selected skill directories on the server, or check a remote worker pane from the laptop:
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
