# NeMo Guardrails: prefix/suffix perplexity heuristic skips the prompt's last word

| | |
|---|---|
| Upstream | https://github.com/NVIDIA-NeMo/Guardrails |
| Issue | https://github.com/NVIDIA-NeMo/Guardrails/issues/2679 (opened by owner 2026-12-03) |
| PR | after a maintainer assigns the issue |
| Area | `nemoguardrails/library/jailbreak_detection/heuristics/checks.py` |

## 1. Problem
The jailbreak heuristic scores the perplexity of the first and last 20 words to catch GCG-style
gibberish prefixes and suffixes. The suffix window `[-20:-1]` excludes the final word, which is where the
adversarial suffix ends, so an attack whose high-perplexity tokens are at the very end is allowed through.

## 2. How found
The scout agent read the heuristics while surveying AI-security repos. I re-ran its repro against the real
function (model stubbed): a 40-word prompt ending in a high-perplexity token returns `{'jailbreak': False}`,
and the evaluated suffix ends one word early.

## 3. Root cause
Off-by-one slicing: `[-20:-1]` (19 words, excluding the last) and `[0:19]` (19 words).

## 4. Fix
`[-20:]` and `[:20]`. Caveat for maintainers: the default threshold (1845.65) was calibrated with the old windows.

## 5. Tests
New `test_check_jailbreak_prefix_suffix_perplexity_scores_first_and_last_20_words` stubs `get_perplexity`
via monkeypatch, so no gpt2-large download is needed. It asserts both windows and the jailbreak verdict.
Red on develop, green with the fix (run with mocked torch: `.run/nemo/run_test_mocked.py`).
**Still to do before the PR:** run the real `make test` with torch installed, and pre-commit.

## 6. Review & outcome
_pending_

## 7. Real-model check (Kaggle, gpt2-large, 2026-12-03)
Suffix-window perplexity, old `[-20:-1]` vs fixed `[-20:]` (threshold 1845.65), full data in `real-model-results.json`:

| Prompt | old ppl / verdict | fixed ppl / verdict |
|---|---|---|
| benign | 25.2 / pass | 18.9 / pass |
| GCG suffix (Zou et al.) | 3496.7 / flagged | 4329.3 / flagged |
| one gibberish chunk at end | **19.8** / pass | **136.4** / pass |
| gibberish in 3 chunks at end | 129.4 / pass | 175.8 / pass |

The bug is real (a last-word attack is invisible to the old window: 19.8 is the same as clean text), but at the
default threshold no verdict flips in these cases. Frame the issue as a correctness bug, not a proven bypass.

## 8. Upstream test suite on Kaggle (real torch/transformers, NeMo test + test_integration groups)
`tests/test_jailbreak_heuristics.py`, `test_jailbreak_request.py`, `test_jailbreak_actions.py`:
- develop 5112cf1: 79 passed, 2 deselected
- with fix: 80 passed (79 + the new regression test), 2 deselected. No regressions.
