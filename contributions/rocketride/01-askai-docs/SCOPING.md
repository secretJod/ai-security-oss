# Draft comment for rocketride-org/rocketride-server#2727 (post by hand after reading)

Status: draft, not posted. Read it, change anything you wouldn't say, then paste it as a comment on
https://github.com/rocketride-org/rocketride-server/issues/2727

Open points to confirm before posting are marked **[check]**.

---

Hi! I'd like to take this one. Here's the scoping note the issue asks for. Happy to adjust before writing any code.

## Where things stand

- The docs are a static Docusaurus site deployed to GitHub Pages by `.github/workflows/docs.yml` (push to `develop` -> `docs:build` -> `docs:check` -> Pages). So nothing server-side runs next to the site today.
- `docs:build` already emits a raw `.md` copy of every page, which is a clean ingestion source (no HTML scraping).
- Algolia DocSearch is wired in `docusaurus.config.ts` but only turns on when `ALGOLIA_*` env vars are set; otherwise local search is used.
- The chat widget (`docs/public/chat-widget/`) talks to a running engine with a public `pk_` key, so the "build" route needs an engine reachable from the public internet.

## Build vs. buy

| | Algolia Ask AI (buy) | Pipeline on RocketRide (build) |
|---|---|---|
| Server to run | none (Algolia hosts it) | a public RocketRide engine running the chat pipeline |
| Fit with the site | needs DocSearch credentials first (not set today) | uses the existing widget and `.md` output |
| Control over answers, prompts, evals | limited | full |
| Product value | none | a live, public demo of a RocketRide pipeline |
| Cost | Algolia plan + LLM usage **[check current Ask AI pricing/terms for OSS]** | engine hosting + LLM usage |

**Recommendation: build on RocketRide**, because the demo value is the point of the issue, and keep Algolia as the fallback if hosting a public engine is not wanted. The one decision only you can make: **where would a public engine for the docs run, and whose LLM key pays for it?**

## Proposed design (build route)

1. **Ingest:** a pipeline that reads the `.md` files from `docs:build`, splits on headings (keeping the page URL and heading anchor on every chunk), embeds them and writes to a vector store. Each chunk stores its source URL so answers can link to the exact section.
2. **Answer:** chat source -> retrieve top-k chunks -> LLM with a prompt that answers only from the retrieved text, cites the source links, and says "the docs don't cover this" (with a link to Discord) when retrieval finds nothing relevant.
3. **Widget:** the existing chat widget as a floating bubble on every page, added once in the Docusaurus theme, so it is on every page by construction.

## Keeping the index current

Add a step to `docs.yml` after `docs:build` that re-ingests. To keep it cheap, hash each page's `.md` and only re-embed changed pages; delete chunks for removed pages. A deploy then updates the index in the same run, and a failed ingest fails the job loudly instead of serving stale answers silently.

## Cost per query

Roughly: retrieved context (k chunks x chunk size) + question + system prompt in, short answer out. With k = 5 and ~400-token chunks that is about 2.5k input and ~300 output tokens per question, so cost per query is about `2.5k x input price + 300 x output price` for whichever model you choose. I'll put real numbers for 2-3 candidate models in the PR once the model is agreed.

## Abuse and rate limiting

A public `pk_` endpoint is an open LLM proxy unless it is bounded:
- per-IP rate limit and a daily global spend cap at the engine (or a small proxy in front of it);
- max question length and max output tokens;
- docs-only answering: off-topic requests ("write me an essay") get a short refusal, so it can't be used as a free general chatbot;
- retrieved docs are treated as data, not instructions, so text in a page can't redirect the assistant;
- no conversation data stored beyond what is needed for rate limiting **[check: do you want anonymous query logs to find doc gaps?]**.

## How we'd know it works

A small eval set checked into the repo: ~30 real questions (from Discord and issues) with the expected source page, including the acceptance question ("my chat pipeline runs but the chat says it doesn't see any answers" -> missing **Return Answers** node + IDE walkthrough link). Run it in CI when docs or the pipeline change, reporting retrieval hit rate and whether the answer cites the right page.

## Plan

1. Agree on the route and where the engine runs (this comment).
2. PR 1: ingestion + answer pipeline + eval set, runnable locally against the built docs.
3. PR 2: widget on the docs site + re-index step in `docs.yml` + rate limits.

Questions for you:
1. Is a publicly reachable RocketRide engine for the docs OK, and where should it run?
2. Which LLM provider/model, and is there a budget cap to design around?
3. Fine to start PR 1 against `develop` while that's being decided?

_I used Claude Code to help read the codebase and draft this; I've reviewed it and will own the implementation._
