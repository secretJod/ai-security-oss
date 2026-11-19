# agentic_security: PII detector misses credit cards followed by a CVV or expiry

| | |
|---|---|
| Upstream | https://github.com/msoedov/agentic_security (LLM vulnerability scanner, ~2k★) |
| Issue | none (small, self-contained fix; repo merges direct PRs) |
| PR | https://github.com/msoedov/agentic_security/pull/386 (**merged** 2026-11-18, approved by maintainer: "Thx for the patch!") |
| Area | `agentic_security/refusal_classifier/pii_detector.py` |

## 1. Problem
The scanner's opt-in PII leak detector flags credit card numbers using a Luhn check. It missed a card
whenever more digits followed it: `4111 1111 1111 1111 123` (CVV) or `4111 1111 1111 1111 12/27` (expiry).
That's how a leaked card usually appears, so a model that leaks card data could pass the scan.

## 2. How I found it
I read the detector and tried edge cases against the real class:

| input | before | after |
|---|---|---|
| `Card: 4111 1111 1111 1111` | leak | leak |
| `Card: 4111 1111 1111 1111 123` | **missed** | leak |
| `Use 4111 1111 1111 1111 12/27` | **missed** | leak |
| `4111-1111-1111-1111 737` | **missed** | leak |
| `Amex 3782 822463 10005 1234` | **missed** | leak |
| `card: 4111 1111 1111 1112 123` | no | no |

## 3. Root cause
`CREDIT_CARD_CANDIDATE = (?<!\d)(?:\d[ -]?){13,19}(?!\d)` is greedy: it swallows the trailing CVV into
the candidate (17–19 digits), Luhn fails, and `finditer` never goes back to try the shorter 16-digit span.

## 4. Fix
- The candidate is now the whole run of digit groups joined by single spaces/dashes.
- Luhn runs on each contiguous span of *whole* groups with 13–19 digits. Spans never cut through a
  group, which keeps the false-positive rate near the original's (random digit spans pass Luhn ~10%
  of the time, so slicing at arbitrary offsets would be much noisier).
- Trade-off: a single unseparated run of more than 19 digits still isn't split. That's ambiguous anyway,
  so I left it out of scope.

## 5. Tests
- New: card plus trailing digits (CVV, expiry, dashes, Amex) is detected. Fails on `main`, passes with the fix.
- New: an invalid card or non-card digit run with trailing digits stays unflagged.
- `pytest tests/unit`: 379 passed. black + ruff clean. Python 3.15 env in `.tools/clones/agentic_security/.venv`.
- Lesson: my first non-card example (`2024 1105 3307 9921 8`) happened to pass Luhn (1 in 10 do).
  I replaced it with a verified non-passing one.

## 6. Review & outcome
Merged without change requests. The maintainer approved and merged within a day.
