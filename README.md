# RSI — Research Systems Intelligence Skill Kit

The author has tested only the **method → evaluation** portion of this workflow. The repository also includes optional skills for tasks such as literature search, figure preparation, and manuscript review.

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

## Method and evaluation

The orchestrator records the baseline and evaluation criteria for a milestone. The builder proposes a method and the auditor reviews the design. The builder then implements the method and runs the comparison. The auditor checks the reported metrics against the raw results.

---

## Companion skills

- For systems benchmarking, see [systems-research-velocity](skills/systems-research-velocity/SKILL.md).
- For importing a paper from PDF or HTML, see [paper-ingest](skills/paper-ingest/SKILL.md).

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

## Mount and deploy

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
