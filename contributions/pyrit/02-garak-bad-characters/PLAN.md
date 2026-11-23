# PyRIT #02: garak BadCharacters scenario (issue #4075)

Issue: https://github.com/microsoft/PyRIT/issues/4075, part of the parity tracker #511.
Status on 2026-11-23: open, unassigned, 0 comments, no linked PR. Labelled `feature-request`, not `help wanted`, so ask before claiming.

## Claim comment (post on #4075)
> Hi! I'd like to work on this if it's still open. I fixed a cipher converter issue here before (#4364).
> Plan: a `BadCharacters` scenario under `pyrit/scenario/scenarios/garak/` modelled on `encoding.py`, covering the four
> Boucher et al. perturbation families (invisible chars, homoglyphs, bidi reordering, deletions). Each family gets
> a seeded per-prompt edit budget. I'd reuse the existing zero-width/confusable/bidi converters where they fit and add
> a small budgeted converter for the deletion/backspace case. I'm happy to adjust the scope. Could a maintainer
> label this help wanted / assign it if that works?

## Day plan
- **Day 1:** wait for a maintainer reply; read the garak probe and the PyRIT scenario framework; write converter tests first.
- **Day 2:** converter, then scenario wiring, then the run-size tests. Open a draft PR.
- **Day 3:** docs and notebook, full unit suite and pre-commit, then mark ready and address review.

Fallback: #3929 (garak malwaregen).
