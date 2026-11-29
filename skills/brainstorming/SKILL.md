---
name: brainstorming
description: Explore design intent and tradeoffs before planning a substantive change or research experiment.
---

# Brainstorming

Read and follow the [pinned Superpowers workflow](../../.upstream/superpowers/skills/brainstorming/SKILL.md). Resolve its builder-check and visual-companion files from that upstream skill directory.

For an RSI research milestone, carry the agreed objective, starting baseline, pass criteria, and verification evidence into the [milestone template](../rsi-research-orchestrator/templates/milestone-plan-template.md). The [spec reviewer prompt](spec-document-reviewer-prompt.md) is available for an independent spec review. Hand the agreed design to RSI's [writing-plans entry](../writing-plans/SKILL.md) when the workflow calls for `superpowers:writing-plans`.

Initialize Superpowers from the RSI checkout root if the upstream file is missing:

```bash
git submodule update --init --depth 1 .upstream/superpowers
```
