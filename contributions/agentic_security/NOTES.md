# msoedov/agentic_security: project notes

- LLM vulnerability scanner (fuzzing, jailbreak datasets, refusal/leak detectors). ~2k★, Python 3.15.
- Maintainer merges small external fixes within days; direct PRs without an issue are normal.
- Conventional commits: `fix(scope): ...`, `feat: ...`.
- Env: `.tools/clones/agentic_security/.venv` (Python 3.15 via `.tools/uvtool/bin/uv`); dev deps installed.
- Known open design question: #327 (leak detectors are counted as "refusals" in failureRate). Don't touch without maintainer input.

## Contributions
| # | Title | PR | Status |
|---|---|---|---|
| 01 | PII detector misses cards followed by CVV/expiry | [#386](https://github.com/msoedov/agentic_security/pull/386) | **merged** |
| 02 | Sandbox detector never matched `/.dockerenv` | [#388](https://github.com/msoedov/agentic_security/pull/388) | **merged** |
