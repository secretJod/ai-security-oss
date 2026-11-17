# NVIDIA/garak — scouting notes (2026-11-16)

- ~100 open PRs; most "good first issue" items already have 1-5 competing PRs.
- Bugs I found by reading code were already covered:
  - apikey detector ignores regexes without capture groups (github_access_token, mongodb conn string) → PR #2431
  - sysprompt_extraction set-order breaks --seed reproducibility → issue #2352 / PR #2355
  - divergence RepeatedToken zero step size → PR #2432
- Verdict: saturated; revisit later for larger, maintainer-requested work. Local env ready at .tools/clones/garak/.venv.
- Note: maintainers accept AI-assisted reports when disclosed (see #2352).
