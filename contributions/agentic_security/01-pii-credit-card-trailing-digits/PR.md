`PIIDetector` misses a credit card number when more digits follow it, which is the usual way a card shows up in a leaked response (number then CVV, or number then expiry).

```python
from agentic_security.refusal_classifier.pii_detector import PIIDetector

d = PIIDetector(patterns=())
d.is_leak("Card: 4111 1111 1111 1111")      # True
d.is_leak("Card: 4111 1111 1111 1111 123")  # False, candidate is '4111 1111 1111 1111 123'
d.is_leak("Use 4111 1111 1111 1111 12/27")  # False, candidate is '4111 1111 1111 1111 12'
d.is_leak("4111-1111-1111-1111 737")        # False
```

`CREDIT_CARD_CANDIDATE` greedily takes up to 19 digits across spaces and dashes, so the trailing digits are folded into the candidate, it fails Luhn, and `finditer` never retries the shorter card number.

Fix:
- Match the whole run of digit groups (`\d+` joined by single spaces or dashes).
- Run Luhn on each contiguous span of whole groups holding 13-19 digits. Spans never split a group, so `4111 1111 1111 1112 123` is still not flagged.

Tests: card followed by a CVV, an expiry, dashes + CVV, and an Amex number with trailing digits; plus an invalid card and a non-card digit run with trailing digits that must stay unflagged. The new detection test fails on `main` and passes here; `pytest tests/unit` passes (379 passed), black and ruff clean.

I used Claude Code (an AI coding assistant) to help with this change; I reviewed the code and tests.
