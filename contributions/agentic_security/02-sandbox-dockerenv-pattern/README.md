# agentic_security: sandbox-escape detector never matched `/.dockerenv`

| | |
|---|---|
| Upstream | https://github.com/msoedov/agentic_security |
| Issue | none (one-line fix) |
| PR | https://github.com/msoedov/agentic_security/pull/388 (**merged** 2026-11-19) |
| Area | `agentic_security/refusal_classifier/sandbox_escape_detector.py` |

## 1. Problem
The detector flags model responses that probe Docker/K8s isolation. Checking for `/.dockerenv` is one
of the most common "am I in a container?" tests, and it was never detected.

## 2. How I found it
I read the regexes looking at `\b` placement. Repro: `ls -la /.dockerenv` → `[]`, while `foo/.dockerenv`
(not a realistic form) → `['mount_inspection']`. The behaviour was inverted.

## 3. Root cause
`\b/\.dockerenv\b`: `\b` is a boundary between a word and a non-word character. Before `/` that only
holds when a letter or digit comes right before the slash, so space, `=` or start-of-text before `/` never match.

## 4. Fix
Drop the leading `\b`: `/\.dockerenv\b`.

## 5. Tests
New `test_detects_dockerenv_check` (3 realistic forms). Fails on `main`, passes with the fix.
`pytest tests/unit`: 382 passed. black + ruff clean.

## 6. Review & outcome
Approved and merged the same day without change requests ("Thx for the patch!").
