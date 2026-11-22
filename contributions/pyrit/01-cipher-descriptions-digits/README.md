# PyRIT — Atbash/Caesar "expert" descriptions don't tell the model how digits are encoded

| | |
|---|---|
| Upstream | https://github.com/microsoft/PyRIT |
| Issue | https://github.com/microsoft/PyRIT/issues/4363 |
| PR | https://github.com/microsoft/PyRIT/pull/4364 (**merged** 2026-11-19, approved by maintainer jbolor21) |
| Area | `pyrit/converter` + `pyrit/datasets/converters/*_description.yaml` |

## 1. Problem
`AtbashConverter` and `CaesarConverter` encode digits as well as letters
(Atbash: 0↔9, 1↔8 …; Caesar: digits shift by `offset % 10`, made deliberate in PR #2830).
With `append_description=True`, the converter prepends a CipherChat-style description that teaches
the target model the cipher — but that description only covers letters. A model that follows the
instructions decodes every number in the prompt wrongly, and numbers in its encoded reply are
misread when the reply is decoded.

Why it matters: these converters are used to measure cipher-based jailbreak susceptibility.
If the instructions are incomplete, prompts carrying quantities/steps/years arrive garbled,
which lowers attack fidelity and can under-report how vulnerable a model is.

## 2. How I found it
Reading the converters next to their YAML templates. Reproduced with the real package:

```python
import asyncio
from pyrit.converter import AtbashConverter, CaesarConverter
p = "Mix 2 cups of flour, bake at 180 for 25 minutes"
asyncio.run(AtbashConverter(append_description=True).convert_async(prompt=p))
# ... "Nrc 7 xfkh lu uolfi, yzpv zg 819 uli 74 nrmfgvh"
asyncio.run(CaesarConverter(caesar_offset=3, append_description=True).convert_async(prompt=p))
# ... "Pla 5 fxsv ri iorxu, ednh dw 413 iru 58 plqxwhv"
```
Neither rendered description mentions digits (Atbash plain/cipher table is A–Z only;
Caesar's worked example is A–Z only).

## 3. Root cause
`pyrit/datasets/converters/atbash_description.yaml` and `caesar_description.yaml` were copied from
CipherChat, where only letters are transformed. PyRIT's implementations also transform
`string.digits`, but the templates were never updated to match.

## 4. Proposed fix (to confirm with maintainers on the issue)
Keep the encoding (digit handling is intentional) and make the descriptions match it:
- Atbash: add a digit row — `Plain: 0 1 2 … 9` / `Cipher: 9 8 7 … 0`.
- Caesar: one sentence that digits 0–9 are shifted by the same offset within 0–9 (wrapping),
  e.g. with a shift of three, 7 becomes 0.
- Test: render each description and assert it documents digit handling; plus a round-trip test
  that the digit mapping stated in the Atbash table matches `_atbash`.

Alternative considered: stop encoding digits (matches the paper). Rejected for now because #2830
deliberately made Caesar digit shifting correct; leave that choice to maintainers in the issue.

## 5. Tests
Branch `fix/cipher-descriptions-digits` in `.tools/clones/pyrit`, patch saved as `fix.patch` (4 files, +31).
- New: `test_atbash_converter_description_digit_table_matches_encoding`: reads the digit table from the
  rendered description and checks it against the converter's real output for `0123456789`.
- New: `test_caesar_converter_description_digit_example_matches_encoding`: checks that the description's
  worked example (7→0, "2025"→"5358" at shift 3) is what the converter produces.
- Updated the two golden-text tests in `test_converter.py` with the new lines.
- Red/green: both new tests fail on current templates, pass with the fix.
- `pytest tests/unit/converter`: 3173 passed, 1 failed. The failure
  (`test_code_attack_converter.py::test_encode_dispatch_type_exhaustiveness[current-enum]`) also fails on
  clean main locally, so it's unrelated to this change.
- `ruff check` + `ruff format --check` clean.

## 6. Review & outcome
- Owner signed the Microsoft CLA.
- Copilot review: new async tests should use the `_async` suffix and `-> None`.
- Maintainer jbolor21 renamed the Atbash test and merged main into the branch. I renamed the Caesar test to match (dc5e36a).
- **Merged 2026-11-19**, approved by jbolor21.

---

## Issue draft (for owner to post)

**Title:** BUG: Atbash and Caesar cipher descriptions don't explain how digits are encoded

**Body:**

`AtbashConverter` and `CaesarConverter` encode digits as well as letters, but the descriptions added with
`append_description=True` (`atbash_description.yaml`, `caesar_description.yaml`) only explain the letter
mapping. A target model that follows them will decode numbers wrongly.

Repro:

```python
import asyncio
from pyrit.converter import AtbashConverter, CaesarConverter

p = "Mix 2 cups of flour, bake at 180 for 25 minutes"
print(asyncio.run(AtbashConverter(append_description=True).convert_async(prompt=p)).output_text)
# last line: Nrc 7 xfkh lu uolfi, yzpv zg 819 uli 74 nrmfgvh
print(asyncio.run(CaesarConverter(caesar_offset=3, append_description=True).convert_async(prompt=p)).output_text)
# last line: Pla 5 fxsv ri iorxu, ednh dw 413 iru 58 plqxwhv
```

The Atbash description gives an A–Z table only and the Caesar one an A–Z example only, so "2 cups /
180 / 25 minutes" reads as "7 cups / 819 / 74 minutes" to a model following them.

Since #2830 made digit shifting intentional, I'd suggest updating the two templates to describe the
digit mapping (Atbash: add a 0–9 → 9–0 row; Caesar: note that digits shift by the offset within 0–9)
and adding a test that the rendered descriptions cover digits. Happy to send a PR if that works for you.
