# Issue draft: post by hand with the "Bug report" template

NeMo Guardrails policy (AI_POLICY.md): **a human must open the issue manually through the template.**
AI may help draft it. Read it, edit anything you'd phrase differently, then paste it in.

Open: https://github.com/NVIDIA-NeMo/Guardrails/issues/new/choose → **Bug report**

**Title:** `bug: prefix/suffix perplexity heuristic never scores the last word of the prompt`

**Checkboxes:** tick "read the docs" and "searched existing issues" (both true).
"Updated to latest version": we tested `develop` at commit 5112cf1, so tick "(optional) I have used the develop branch".

**Python version:** 3.12
**Operating system:** macOS
**NeMo-Guardrails version:** develop @ 5112cf1

**Describe the bug**

`check_jailbreak_prefix_suffix_perplexity` (`nemoguardrails/library/jailbreak_detection/heuristics/checks.py`) builds its windows as:

```python
suffix = " ".join(split_string[-20:-1])
prefix = " ".join(split_string[0:19])
```

`[-20:-1]` is the 19 words *before* the last one, so the final word of the prompt is never scored. That's where a GCG-style adversarial suffix ends. `[0:19]` is also 19 words rather than 20.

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

The suffix window ends at `w38`. The last word is never scored.

**Proposed fix (add at the end):**

`split_string[-20:]` and `split_string[:20]`, plus a regression test that stubs `get_perplexity` so it doesn't need gpt2-large. The 1845.65 default threshold was calibrated with the current windows, so you may want to recheck it. I'm happy to send a PR if you'd like to assign this to me.
