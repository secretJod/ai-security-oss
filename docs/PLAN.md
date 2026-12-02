# Plan

## Goal
Build a credible AI-security OSS footprint: merged PRs in recognized projects + 1 small original tool later.

## Target repos (shortlist, verify activity before each pick)
- msoedov/agentic_security: best fit so far (responsive maintainer, low PR backlog)
- NVIDIA/garak — LLM vulnerability scanner (probes/detectors are small, well-scoped units)
- protectai/llm-guard — input/output scanners
- promptfoo/promptfoo — red-teaming plugins
- Azure/PyRIT — red-teaming framework
- protectai/modelscan — model file scanning
- meta-llama/PurpleLlama, guardrails-ai/guardrails

## Queue
- [x] GitHub identity = secretJod
- [x] garak scouted (saturated)
- [x] PyRIT #01 filed: issue #4363, PR #4364 (watch for review + CLA)
- [x] #02 → agentic_security PR #386 (PII credit-card detection)
- [x] PyRIT #4364, agentic_security #386 and #388 all merged
- [x] #03 → agentic_security PR #388 (/.dockerenv regex)
- [ ] #04 NeMo Guardrails: OWNER posts issue by hand (contributions/nemo-guardrails/01-*/ISSUE.md) → wait for assignment → full test run → PR (DCO, no AI co-author)
- [ ] Create public master repo on secretJod (name needed)
- [ ] Set up garak dev env in .tools/clones/garak with .venv, run test suite

## Scope update (2026-11-24)
The owner widened the scope beyond AI security to include AI/LLM software engineering (frameworks, inference, agents, eval tooling), guardrails, and general dev tooling. AI security stays the core theme; the other areas add breadth.

## Own projects
- mcp-sentinel: repo created; pushed, CI green, v0.1.0 released. Next: v0.1.0 release tag, an "MCP tool-poisoning" write-up, and a link from the portfolio README.

## Next (2026-11-29)
1. NeMo issue: the owner posts it by hand; then PR.
2. Find our own bugs by reading code (the method that got 3 merges): inspect_ai, huggingface_hub, haystack-core-integrations. Claim or file the same day.
3. mcp-sentinel v0.2: catch split-field instructions; a `discover` command that reads Claude/Cursor configs.


- lumen (C++/CUDA, own project): one part per day per docs/ROADMAP.md in the lumen repo; update lumen/docs/DEVLOG.md daily. Days 1-3 done (2026-12-02); next: day 4 tokenizer.
