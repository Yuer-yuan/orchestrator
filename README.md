# RSI Research Orchestrator

RSI stands for *recursive self-improvement*, an aspiration for this project.

The author has tested only the **method → evaluation** portion of this workflow. The repository also includes optional skills for tasks such as literature search, figure preparation, and manuscript review.

## Quick start

```bash
git clone --recurse-submodules https://github.com/Yuer-yuan/orchestrator.git
cd orchestrator
```

1. In your project's `.agents/skills/`, add a symlink for each skill you use, starting with [`skills/rsi-research-orchestrator/`](skills/rsi-research-orchestrator/).
2. Set your project's rules with the [constitution template](skills/rsi-research-orchestrator/templates/constitution-template.md) and plan the first experiment with the [milestone template](skills/rsi-research-orchestrator/templates/milestone-plan-template.md).
3. Start the builder and auditor in separate `tmux` panes. Adapt the [dispatch prompts](skills/rsi-research-orchestrator/templates/dispatch-prompts.md) and use the [tmux and SSH guide](skills/rsi-research-orchestrator/references/remote-and-tmux-ops.md) for handoffs.

---

## Method and evaluation

The orchestrator records the baseline and evaluation criteria for a milestone. The builder proposes a method and the auditor reviews the design. The builder then implements the method and runs the comparison. The auditor checks the reported metrics against the raw results.

---

## Companion skills

- For systems benchmarking, see [systems-research-velocity](skills/systems-research-velocity/SKILL.md).
- For importing a paper from PDF or HTML, see [paper-ingest](skills/paper-ingest/SKILL.md) and its [PDF conversion requirements](skills/paper-ingest/references/environment.md).

### Third-party skill directories

Each third-party repository is a Git submodule under `skills/`. Every six hours, [Sync skill submodules](https://github.com/Yuer-yuan/orchestrator/actions/workflows/sync-submodules.yml) checks the upstream `main` branches and commits changed revisions to this repository.

To use the synced revisions in an existing clone, run the commands below. If your clone still uses the previous submodule layout, run `git submodule deinit --all` first.

```bash
git pull --ff-only
git submodule update --init
```

To fetch upstream changes locally between syncs, run `git submodule update --init --remote`.

| Skill directory (relative to this checkout) | Upstream source |
|---|---|
| `skills/mattpocock-skills/skills/productivity/grilling` | [Matt Pocock's skills](https://github.com/mattpocock/skills/tree/main/skills/productivity/grilling) |
| `skills/academic-research-skills-codex/skills/academic-research-suite` | [ARS-Codex](https://github.com/Imbad0202/academic-research-skills-codex/tree/main/skills/academic-research-suite) |
| `skills/academic-search` | [Academic Search](https://github.com/ustc-ai4science/academic-search) |
| `skills/supervisor-skills/skills/idea-evaluator` | [Supervisor-Skills](https://github.com/HKUSTDial/Supervisor-Skills/tree/main/skills/idea-evaluator) |
| `skills/superpowers/skills/brainstorming` | [Superpowers](https://github.com/obra/superpowers/tree/main/skills/brainstorming) |
| `skills/superpowers/skills/writing-plans` | [Superpowers](https://github.com/obra/superpowers/tree/main/skills/writing-plans) |
| `skills/thesis-figure-skill/skills/thesis-figure-skill` | [thesis-figure-skill](https://github.com/0xE1337/thesis-figure-skill/tree/main/skills/thesis-figure-skill) |

For authenticated Semantic Scholar requests with `academic-search`, read `SEMANTIC_SCHOLAR_API_KEY` from your local environment and pass it as the `x-api-key` request header.

## Licenses

RSI uses the repository's [GPL-3.0 license](LICENSE). Third-party components retain their own terms.

- `academic-search`, `grilling`, and `thesis-figure-skill` use MIT. [Academic Search license](https://github.com/ustc-ai4science/academic-search/blob/main/LICENSE), [Grilling license](https://github.com/mattpocock/skills/blob/main/LICENSE), [thesis-figure-skill license](https://github.com/0xE1337/thesis-figure-skill/blob/main/LICENSE).
- Superpowers uses MIT. [Superpowers license](https://github.com/obra/superpowers/blob/main/LICENSE).
- `idea-evaluator` uses CC BY-NC-SA 4.0. [Supervisor-Skills license](https://github.com/HKUSTDial/Supervisor-Skills/blob/main/LICENSE).
- ARS-Codex and its bundled ARS and Experiment Agent sources use CC BY-NC 4.0. [ARS-Codex license](https://github.com/Imbad0202/academic-research-skills-codex/blob/main/LICENSE), [upstream source revisions](https://github.com/Imbad0202/academic-research-skills-codex/blob/main/skills/academic-research-suite/manifest.json).
