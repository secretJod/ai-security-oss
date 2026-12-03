# NVIDIA-NeMo/Guardrails: project notes

- NVIDIA's guardrails toolkit (~7.5k★). Maintainers merge daily, with some external merges.
- **Strict process (CONTRIBUTING.md + AI_POLICY.md):**
  - Issues are opened **by a human, by hand**, through templates. Agents must not submit issues.
  - No PR until the issue is triaged and **assigned to you**.
  - Conventional-commit PR titles. Every commit is DCO-signed (`git commit -s`).
  - Disclose AI use in the PR (tool and extent). **No AI co-author trailers.**
  - CodeRabbit/Greptile bot review must pass.
- Clone: `.tools/clones/NeMo-Guardrails`. Tests: `make test TEST=tests/test_jailbreak_heuristics.py`.
- Known/duplicate: `is_content_safe` fail-open is tracked in #2044 (+ #2207, #2601, #2174). Skip.

## Contributions
| # | Title | Issue | PR | Status |
|---|---|---|---|---|
| 01 | Prefix/suffix perplexity never scores last word | #2679 | — | issue opened 2026-12-03, waiting for triage/assignment |
