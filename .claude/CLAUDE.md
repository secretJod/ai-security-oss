# Project rules

      - Work only inside this repository. Never read, write or install anything outside it.
      - No global installs (no `npm i -g`, brew, `pip --user`). Install into the repo
        (`node_modules`, `.venv`, `.tools/`).
      - Caches, scratch files, screenshots and downloads go in `.run/` or `.tools/` (git-ignored).
      - Never write to ~/.claude or Claude's global memory. Project memory lives in this repo:
        `docs/PLAN.md` (requirements), `docs/JOURNAL.md` (what was done and why).
      - Start of every session: read docs/PLAN.md and the latest docs/JOURNAL.md entries.
      - End of every task: append a journal entry and update docs/PLAN.md.
      - Secrets only in `.env` files; never print or commit them.
