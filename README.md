# AI Security: Open-Source Contributions

Fixes I've contributed to open-source **AI red-teaming and LLM security tools**. Each one is a real bug,
reproduced against the project's own code, fixed with tests, and reviewed and merged by the maintainers.

| # | Project | Fix | PR | Status |
|---|---|---|---|---|
| 1 | [microsoft/PyRIT](https://github.com/microsoft/PyRIT) (Microsoft AI Red Team) | Atbash/Caesar cipher instructions sent to the target model didn't explain how digits are encoded, so numbers in cipher attacks were decoded wrongly | [#4364](https://github.com/microsoft/PyRIT/pull/4364) | ✅ merged |
| 2 | [msoedov/agentic_security](https://github.com/msoedov/agentic_security) (LLM vulnerability scanner) | PII leak detector missed credit card numbers followed by a CVV or expiry date | [#386](https://github.com/msoedov/agentic_security/pull/386) | ✅ merged |
| 3 | [msoedov/agentic_security](https://github.com/msoedov/agentic_security) | Container-escape detector never matched `/.dockerenv` checks because of a misplaced regex word boundary | [#388](https://github.com/msoedov/agentic_security/pull/388) | ✅ merged |
| 4 | [dpkp/kafka-python](https://github.com/dpkp/kafka-python) (Python Kafka client) | A trailing comma in `bootstrap_servers` silently added a localhost:9092 bootstrap broker | [#3215](https://github.com/dpkp/kafka-python/pull/3215) | 🟡 open |

## My own project

**[mcp-sentinel](https://github.com/secretJod/mcp-sentinel):** an offline scanner for MCP tool-poisoning attacks: hidden instructions, invisible Unicode, tool shadowing, data-exfiltration parameters and rug pulls. It outputs text, JSON or SARIF for CI and has 229 tests.

## How I work

1. **Find real bugs.** I read detectors, parsers and attack converters, then try edge cases against the real code.
   I don't do typo fixes or cosmetic PRs.
2. **Prove it.** A minimal repro and a failing test come before any fix.
3. **Keep it small.** One concern per PR, the project's own style and linters, and the full test suite passing.
4. **Follow each project's process.** Issue first where they ask for it, CLA signed, review feedback addressed.
5. **Be transparent.** I use AI coding tools (Claude Code) and say so in each PR. I review every line myself.

## Layout

```
contributions/
  <project>/NOTES.md             project setup, conventions, scouting log
  <project>/NN-<slug>/README.md  problem → how found → root cause → fix → tests → review outcome
  <project>/NN-<slug>/PR.md      the PR description as submitted
  <project>/NN-<slug>/fix.patch  the exact change
docs/STORY.md                    the full narrative of how this was built
docs/PLAN.md · docs/JOURNAL.md   current queue and dated work log
```

- **[lumen](https://github.com/secretJod/lumen)**: LLM inference engine in modern C++20 with a CUDA backend, built one tested part per day.
