# microsoft/PyRIT — project notes

- Microsoft AI Red Team's red-teaming framework. Merges external fixes within ~1 business day.
- Process: open an issue first → wait for maintainer response → PR. CLA bot on first PR.
- PR titles use prefixes: `FIX:`, `FEAT:`, `MAINT:`, `TEST:`, `DOC:`.
- Local env: `.tools/clones/pyrit/.venv` (sparse clone: pyrit/, tests/, build_scripts/, doc/contributing).
  Install: `UV_CACHE_DIR=.tools/uv-cache uv pip install -p .venv/bin/python -e ".[dev]"`

## Contributions
| # | Title | Issue | PR | Status |
|---|---|---|---|---|
| 01 | Cipher descriptions don't explain digit mapping | [#4363](https://github.com/microsoft/PyRIT/issues/4363) | [#4364](https://github.com/microsoft/PyRIT/pull/4364) | open, awaiting review |

## Scouting log for #02 (2026-11-17)
- good-first-issue: only #511 (parent epic). help-wanted unassigned: #3871 (has PR #3935), #3753 (deep replay-contract change; prior PR closed) → skip.
- Morse description vs converter: consistent.
- Fuzzed ~60 no-arg text converters with edge inputs (.run/fuzz_converters.py): only intentional, well-messaged ValueErrors. Simple converters are well hardened → look at scorers / prompt targets next.
- 2026-11-18: #4238 (SequentialAttack) already has two contributors waiting on maintainers; PyRIT is crowded like garak. Moved #02 to agentic_security.
