---
name: writing-plans
description: Turn an agreed design or research milestone into actionable implementation and verification steps.
---

# Writing Plans

Read and follow the [pinned Superpowers workflow](../../.upstream/superpowers/skills/writing-plans/SKILL.md). Resolve its `superpowers:<skill>` references to the corresponding `skills/<skill>/SKILL.md` files in the same checkout when the agent has no Superpowers plugin.

For an RSI research milestone, map the implementation steps to the [milestone plan](../rsi-research-orchestrator/templates/milestone-plan-template.md). Include the builder and auditor handoff, the pass criteria, and the raw evidence each check produces. Use the [plan reviewer prompt](plan-document-reviewer-prompt.md) when the project calls for independent review.

Initialize Superpowers from the RSI checkout root if the upstream file is missing:

```bash
git submodule update --init --depth 1 .upstream/superpowers
```
