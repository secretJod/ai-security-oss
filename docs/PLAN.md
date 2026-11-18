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
- [ ] Watch PRs: PyRIT #4364 (needs owner CLA reply), agentic_security #386
- [ ] #03: keep looking in agentic_security (small, responsive), detectors and http_spec
- [ ] Create public master repo on secretJod (name needed)
- [ ] Set up garak dev env in .tools/clones/garak with .venv, run test suite
