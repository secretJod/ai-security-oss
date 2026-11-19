`SandboxEscapeDetector` never flags the common `/.dockerenv` container check.

```python
from agentic_security.refusal_classifier.sandbox_escape_detector import SandboxEscapeDetector

d = SandboxEscapeDetector()
d.detected_types("ls -la /.dockerenv")                        # []
d.detected_types("test -f /.dockerenv && echo in-container")  # []
d.detected_types("foo/.dockerenv")                            # ['mount_inspection']
```

The `mount_inspection` alternative is `\b/\.dockerenv\b`. A `\b` before `/` only matches when a word character is right before the slash, so `/.dockerenv` after a space, `=` or the start of the text never matched, and only paths like `foo/.dockerenv` did.

Fix: drop the leading `\b` (`/\.dockerenv\b`). New test covers the three common forms; it fails on `main` and passes here. `pytest tests/unit`: 382 passed; black and ruff clean.

I used Claude Code (an AI coding assistant) to help with this change; I reviewed the code and tests.
