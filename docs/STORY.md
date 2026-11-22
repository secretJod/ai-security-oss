# The story so far (2026-11-16 → 2026-11-22)

## Goal
Build a credible, visible track record in **AI security open source** to support a move to a remote
applied-AI / AI-security role. The work should be real, reviewable and defensible in an interview, not volume.

## 1. Setup (Nov 16–17)
- **One master repo** (`Open-Source/`) holds everything: rules, plan, journal, and one folder per contribution.
  Upstream clones, virtualenvs, caches and tools live in `.tools/` and scratch files in `.run/`. Both are
  git-ignored, so nothing is installed globally.
- **Identity fix.** Git and the GitHub connector were set to the wrong account. All work now goes under **secretJod** with the GitHub private noreply email
  (`144058972+secretJod@users.noreply.github.com`), so every commit counts on the right profile.
- **Tooling.** The GitHub connector was read-only for other people's repos (403 on issue/fork), so the
  official `gh` CLI went into `.tools/gh` and is logged in as secretJod. A newer `uv` (`.tools/uvtool`) and
  Python 3.15 (`.tools/uv-python`) were added for projects that need them.
- **Agents** (`.claude/agents/`): `scout` finds and verifies candidate bugs, `contributor` implements one in a
  clone, and `reviewer` checks it like a strict maintainer. Rules are in `RULES.md`.

## 2. Picking where to contribute
| Repo | Finding | Decision |
|---|---|---|
| NVIDIA/garak | ~100 open PRs. Three bugs I found by reading code (API-key regexes without capture groups, `set`-order breaking `--seed`, zero step size) already had PRs from others | Skip for now: saturated |
| microsoft/PyRIT | Merges outside fixes within days; process is issue first, then PR, plus a CLA | Contribution #1 |
| protectai/llm-guard | Archived | No |
| NeMo-Guardrails, guardrails-ai | 0 external merges in 30 days | No |
| Giskard | Mostly staff merges; open bugs tied to internal tracker | No |
| msoedov/agentic_security | 16 open PRs, about 11 outside merges a month, fast maintainer | Contributions #2 and #3 |

Lesson: the most-starred repos have a lot of people (many using AI tools) competing for the same "good
first issues". Bugs found by reading the code, in responsive mid-size projects, get merged.

## 3. Contributions

### #1 microsoft/PyRIT: cipher descriptions omitted digit encoding ([#4364](https://github.com/microsoft/PyRIT/pull/4364), merged Nov 19)
- **Bug:** `AtbashConverter`/`CaesarConverter` also transform digits, but the "expert" description sent to the
  target model only explained letters. "Bake at 180 for 25 minutes" became "819… 74" with no way to decode it.
  Cipher-jailbreak tests therefore under-measured model susceptibility.
- **Found by** comparing each converter with its YAML template, then reproducing with the installed package.
- **Fix:** documented the digit mapping in both templates (kept the encoding, since PR #2830 made it
  intentional). Tests check that each description's digit example matches the converter output.
  Full-text tests were updated. 3,173 converter tests passed.
- **Process:** filed issue [#4363](https://github.com/microsoft/PyRIT/issues/4363), opened the PR and signed the
  Microsoft CLA. The Copilot review asked for `_async` test names. Maintainer jbolor21 renamed one test and
  I renamed the other. Approved and merged.

### #2 agentic_security: credit cards followed by CVV/expiry not detected ([#386](https://github.com/msoedov/agentic_security/pull/386), merged Nov 18)
- **Bug:** the candidate regex `(?:\d[ -]?){13,19}` greedily swallowed a trailing CVV/expiry, so the Luhn
  check failed and the leak went unreported. `4111 1111 1111 1111 123` was missed.
- **Fix:** match the whole run of digit groups, then run Luhn on each contiguous span of *whole* groups with
  13–19 digits. Not splitting inside groups keeps false positives low.
- **Lesson:** my first "not a card" test number happened to pass Luhn (1 in 10 random numbers do). I caught
  it, replaced it with a verified example, and recorded it.

### #3 agentic_security: `/.dockerenv` checks never detected ([#388](https://github.com/msoedov/agentic_security/pull/388), merged Nov 19)
- **Bug:** `\b/\.dockerenv\b` needs a word character before `/`, so `ls /.dockerenv` never matched and only
  `foo/.dockerenv` did. The behaviour was inverted.
- **Fix:** `/\.dockerenv\b` plus a test for three realistic forms.

## 4. Numbers
- 3 PRs opened, **3 merged**, across 2 projects (one of them Microsoft's).
- Every fix had a failing test before and a passing test after, the project's full unit suite green, and linters clean.
- Average time from PR to merge: about 1 day.

## 5. What I'd say in an interview
- How to find bugs in security tooling: look at the line between "what the tool claims" and "what the
  regex/template actually does". Detectors fail silently, so a missed detection looks the same as a safe model.
- Why small PRs: maintainers merge what they can verify in minutes. A repro, a red/green test and one concern per PR.
- How AI tools fit in: they speed up reading and testing, and I own the judgment and review. Each PR says so.

## 6. Next
- #4 in a third project for breadth (scout agent running).
- Later: one small original tool built from what these bugs taught (e.g. a detector-regression test kit).
