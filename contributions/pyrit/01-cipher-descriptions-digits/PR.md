## Description

Fixes #4363.

`AtbashConverter` and `CaesarConverter` encode digits as well as letters, but the descriptions added with `append_description=True` only explained the letter mapping, so a target model following them decodes every number wrongly ("2 cups / 180 / 25 minutes" reads as "7 cups / 819 / 74 minutes" under Atbash).

- `atbash_description.yaml`: add a `0 1 2 … 9` → `9 8 7 … 0` row after the letter table, and say other characters are unchanged.
- `caesar_description.yaml`: say digits shift by the same number of positions within 0-9, with a worked example at shift three (7 → 0, "2025" → "5358").
- New tests check that each description's digit example matches what the converter actually produces, so the template and encoding can't drift apart again. The two full-text description tests in `test_converter.py` are updated for the new lines.

Digit encoding itself is unchanged (#2830 made the Caesar digit shift intentional).

This change was prepared with the help of Claude Code (an AI coding assistant). I reviewed the change and the tests.
