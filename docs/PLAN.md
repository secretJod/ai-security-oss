# Plan

## Goal
Build a credible AI-security OSS footprint: merged PRs in recognized projects + 1 small original tool later.

## Target repos (shortlist, verify activity before each pick)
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
- [ ] PyRIT #02: scout scorers / targets (converters exhausted)
- [ ] Create public master repo on secretJod (name needed)
- [ ] Set up garak dev env in .tools/clones/garak with .venv, run test suite
