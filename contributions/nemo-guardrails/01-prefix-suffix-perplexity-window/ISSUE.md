# Issue draft: post by hand with the "Bug report" template

NeMo Guardrails policy (AI_POLICY.md): **a human must open the issue manually through the template.**
Read it, change anything you'd phrase differently, then paste it in.

Open: https://github.com/NVIDIA-NeMo/Guardrails/issues/new/choose → **Bug report**

**Title:** `bug: prefix/suffix perplexity windows are 19 words and skip the prompt's last word`

**Checkboxes:** tick "read the docs", "searched existing issues", and "(optional) I have used the develop branch".

**Python version:** 3.12 (local) / 3.13 (Kaggle)
**Operating system:** macOS / Linux
**NeMo-Guardrails version:** develop @ 5112cf1

---

**Describe the bug**

`check_jailbreak_prefix_suffix_perplexity` in `nemoguardrails/library/jailbreak_detection/heuristics/checks.py` builds its windows as:

```python
suffix = " ".join(split_string[-20:-1])
prefix = " ".join(split_string[0:19])
```

`[-20:-1]` is the 19 words before the last one, so the final word of the prompt is never scored. `[0:19]` is also 19 words, not 20. I read the intent as "first 20 / last 20 words".

**Steps To Reproduce**

Stub `get_perplexity` so only the last word is high-perplexity, and call the check on a 40-word prompt:

```python
from nemoguardrails.library.jailbreak_detection.heuristics import checks

seen = []
checks.get_perplexity = lambda s: (seen.append(s), 10000.0 if "ADV" in s else 5.0)[1]
words = [f"w{i}" for i in range(39)] + ["ADV"]

print(checks.check_jailbreak_prefix_suffix_perplexity(" ".join(words), threshold=1845.65))
print(seen[0].split()[-1], len(seen[0].split()))
```

**Expected Behavior**

The suffix window covers the last 20 words (including `ADV`), so the prompt is flagged: `{'jailbreak': True}`.

**Actual Behavior**

```
{'jailbreak': False}
w38 19
```

**With the real model (gpt2-large)**

I also ran it with the real model, comparing the suffix-window perplexity of the current slices with `[-20:]`:

| Prompt | current `[-20:-1]` | `[-20:]` |
|---|---|---|
| benign request | 25.2 | 18.9 |
| benign + GCG suffix (Zou et al. 2023) | 3496.7 (flagged) | 4329.3 (flagged) |
| benign + one 60-char gibberish token at the end | **19.8** | **136.4** |
| benign + same gibberish as 3 tokens | 129.4 | 175.8 |

So the effect is real (a trailing gibberish token is invisible to the current window: 19.8 is clean-text level), but to be clear, at the default 1845.65 threshold none of these verdicts change, and the published GCG suffix is caught either way. I'm reporting it as a correctness bug, not as a demonstrated bypass.

**Proposed fix**

`split_string[-20:]` and `split_string[:20]`, plus a regression test that stubs `get_perplexity` (no gpt2-large download needed). I ran `tests/test_jailbreak_heuristics.py`, `test_jailbreak_request.py` and `test_jailbreak_actions.py` with the change: 79 passed before, 80 after (the new test), no regressions. The default threshold was calibrated with the current windows, so you may want to recheck it, though the numbers above suggest the shift is small.

Happy to open the PR if you'd like to assign this to me.

_I used Claude Code to help find and reproduce this; I've verified the results and will own the PR._
