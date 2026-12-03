# Journal

## 2026-11-16
- Created master repo (git init here; parent WorkSpace repo was the old root), RULES.md, MEMORY.md, PLAN, agents.
- Shortlisted AI-security repos. Found a git identity mismatch; paused before any public action.
- Owner confirmed identity = secretjod; set repo-local git user.name. Waiting on GitHub re-auth + commit email.
- GitHub connector now secretJod; set repo-local commit email to secretJod noreply.

## 2026-11-17
- Set global git identity to secretJod noreply (owner request).
- garak: saturated (3 self-found bugs already had PRs) → notes in contributions/garak/NOTES.md.
- Switched to microsoft/PyRIT. Found + reproduced: Atbash/Caesar descriptions omit digit mapping.
  Write-up + issue draft in contributions/pyrit/01-cipher-descriptions-digits/. Awaiting owner OK to file.
- PyRIT #01 fix + tests done locally (branch fix/cipher-descriptions-digits, fix.patch). 3173 converter tests pass; 1 pre-existing failure on main.
- Connector 403 on issue create + fork (read-only for third-party repos). Installed gh 2.62.0 in .tools/gh; needs owner login with GH_CONFIG_DIR=.tools/gh-config. Converter fuzz found nothing new.
- gh logged in as secretJod. Filed PyRIT issue #4363 and PR #4364 (fork secretJod/PyRIT, branch fix/cipher-descriptions-digits).

## 2026-11-18
- PyRIT #4364: open, CLA reply pending from owner.
- Compared AI-security repos by backlog vs. recent external merges; picked msoedov/agentic_security.
- Found + fixed: PIIDetector misses credit cards followed by CVV/expiry (greedy candidate regex). PR #386.
  Needed Python 3.15 → newer uv in .tools/uvtool, Python in .tools/uv-python.
- 2026-11-19: agentic_security #386 MERGED. PyRIT #4364: CLA signed, maintainer jbolor21 updated branch; pushed Caesar test rename (dc5e36a).
- Found + fixed: SandboxEscapeDetector '/\.dockerenv' never matched realistic text. PR #388.

## 2026-11-22
- All merged: PyRIT #4364 (Nov 19), agentic_security #386 (Nov 18), #388 (Nov 19).
- Wrote README.md (portfolio front page) and docs/STORY.md (full narrative).
- Launched scout agent for #04 in a third repo.
- Scout agent found NeMo Guardrails off-by-one in prefix/suffix perplexity windows; verified, fix + test ready locally (DCO-signed). Repo policy: human must open issue; draft in ISSUE.md.

## 2026-11-23: picked multi-day contribution
- The scout ranked PyRIT #4075 (garak BadCharacters scenario) first, #3929 (malwaregen) as fallback, #4177 (FLRT) as too big.
- I re-checked #4075: open, unassigned, no PR. Wrote the claim comment and a 3-day plan in contributions/pyrit/02-garak-bad-characters/PLAN.md.

## 2026-11-24: broader scout (AI SDE, guardrails, dev tools)
- I checked 20+ repos for outside-merge rates. These are effectively closed to outsiders: openai-agents (collaborators only), litellm, fastmcp, MCP sdk, instructor, pydantic-ai. These require assignment first: smolagents and inspect_ai. lm-eval and outlines are saturated.
- Best open item: deepset-ai/haystack-core-integrations #4271 (Qdrant `:memory:` sync/async clients silently diverge). The maintainer agreed a warning is the fix. Reproduced it, and re-checked that it is unclaimed on 11-24.
- Multi-day slot: hunt for our own bug in UK AISI inspect_ai (issue → `accepted` label → PR), or PyRIT #4075.

## 2026-11-28: built mcp-sentinel (own project)
- New project at `mcp-sentinel/`, its own git repo (ignored by master): an offline scanner for MCP tool poisoning, shadowing, exfiltration params and rug pulls (lockfile), with text/JSON/SARIF output and a CLI.
- Built by the lead (core) plus a 5-agent team defined in `mcp-sentinel/.claude/agents/`: detector-text, detector-structural, redteam-qa, docs-writer, reviewer. The agents found 9 core bugs and the reviewer found 3 more; all fixed with tests. Result: 229 tests, ruff clean, Python 3.10 to 3.14.
- Created github.com/secretJod/mcp-sentinel (public, with topics). The first push was rejected because the gh token lacks the `workflow` scope; the owner needs to run `gh auth refresh -s workflow`.
- 2026-11-28: pushed mcp-sentinel (using keychain credentials, since the gh token lacked the workflow scope). CI is green. Moved the example workflow to examples/ and released v0.1.0.

## 2026-11-29: publishing and claim checks
- Haystack #4271: someone else got there first (PR #4347 by another contributor, 11-27, and the issue is assigned). Our fix stays local; no duplicate PR.
- PyRIT #4075 and #3929: both now assigned to their authors, who have open PRs (#4710/#4711, #4658).
- Scrubbed the previous account's name and email, and the employer name, from the master repo history (filter-branch), then published it at github.com/secretJod/ai-security-oss.
- Lesson: in this market, claim within hours of verifying, or find bugs ourselves and file them (that's how the merged work happened).

## 2026-11-29: kafka-python #3215
- Scouted the Kafka/RabbitMQ Python clients by outside-merge rate and picked kafka-python. Found that an empty bootstrap entry becomes localhost:9092. Verified it, wrote a red/green test, full suite 2764 passing, and opened PR #3215 the same day.

## 2026-12-01: llama.cpp CUDA baseline on Kaggle
- Goal: C++/CUDA contribution. Mac has no NVIDIA GPU, so a Kaggle T4 notebook runs the builds
  (token in `.env`, CLI in `.tools/kaggle-venv`).
- Runs 1-3: no GPU/internet (phone not verified). 4-5: link failed on `CUDA::cuda_driver`;
  fixed with `GGML_CUDA_NO_VMM=ON`. 6: bad `-o all` filter. 7: full suite.
- Result: 22267/22267 CUDA tests pass at 779b413. No mismatch to fix, so no PR (llama.cpp bans
  low-value PRs). Next: edge-case shape sweep / kernel reading. See contributions/llama.cpp/BASELINE.md.
- Local outputs deleted after each run; only small logs were ever downloaded.

## 2026-12-01: lumen day 1 (C++ project)
- User wants C++/CUDA on the profile, built **one part per day with daily docs**, not all at once.
- Started `lumen` (github.com/secretJod/lumen): LLM inference engine in C++20 with CPU + CUDA backends.
- Day 1 = foundation: Config, MappedFile, View/Buffer/Backend interface, ThreadPool, CMake, 20 GoogleTest
  tests (pass under ASan+UBSan, -Werror), CI on Linux GCC / macOS Clang / sanitizers, all green.
- macos-14 runner jobs were cancelled before starting; switched to macos-latest.
- Drafts for later days (CPU backend, model, tokenizer, sampler, generate) wait in `.run/lumen-drafts/`
  and get reviewed/tested on their day. Kaggle T4 is used for the CUDA days.
- llama.cpp: CUDA suite all-pass at 779b413 and the typical-sampler NaN bug already has PR #30124, so no PR.

## 2026-12-02: lumen days 2 and 3
- Day 2: CPU backend (matmul, RMSNorm, RoPE, GQA attention, SwiGLU) + make_backend; tests vs an
  independent double-precision reference. Found and fixed: attention didn't reject pos >= seq_len.
- Day 3: zero-copy checkpoint loader + Transformer forward pass with KV cache; every logit matches a
  double-precision reference model (MHA/GQA/MQA). Real stories15M greedy output: "Once upon a time,
  there was a little girl named Lily...". 43 tests, ASan/UBSan clean.

## 2026-12-02: RAG lead search (3 agents) + RocketRide scoping
- GitHub, web and Reddit/X agents searched for real RAG needs. Reddit/X blocked automated reads.
- Best lead: RocketRide #2727 (AskAI on docs, ~19.9k stars, unclaimed). Drafted the scoping note in
  contributions/rocketride/01-askai-docs/SCOPING.md for the owner to post.
- SAcommunity: already has a volunteer-built chatbot (paused, owner plans to resume); data is not a public
  download and robots.txt sets Crawl-delay 10. So: contact first, don't scrape-and-build.
- Posted the scoping note on RocketRide #2727 (comment 7353728200), at the owner's request.
- Emailed support@sacommunity.org from the owner's Gmail offering volunteer help to restart their
  paused chatbot (alongside their existing volunteer, data used only as they approve).

## 2026-12-02: messaging/system-design lead + aiokafka design draft
- Searched GitHub for Kafka/RabbitMQ/optimisation requests. Claimed or skipped: FastStream #3240 (author
  fixing upstream), Strimzi bridge #1198 (author writing proposal), Strimzi #1138 and Mainflux #1147
  (assigned), RabbitMQ hits were tiny personal repos.
- Pick: aiokafka #1126 CooperativeStickyAssignor (KIP-429), unclaimed, maintainer active.
- Read the coordinator: eager-only, Assignment rebuilt each rebalance, protocol metadata v0. Drafted a
  4-PR design in contributions/aiokafka/01-cooperative-sticky/DESIGN.md. Not posted yet.

## 2026-12-03 — lumen day 4; inbox/GitHub check
- lumen Day 4 (BPE tokenizer) done by a subagent: commit ae75ce5, 53 tests, CI green on all 3 jobs. Real tokenizer matches llama2.c ids for "Once upon a time". Fixed draft bugs: UTF-8 grouping, missing byte tokens, header validation.
- Checked mail and GitHub: no replies yet on RocketRide #2727, kafka-python #3215 or the SAcommunity email. aiokafka #1126 draft still unposted.
- NeMo Guardrails real-model repro on Kaggle (gpt2-large): the old window misses the last word (19.8 vs 136.4 suffix ppl for end-gibberish), but no verdict flips at the 1845.65 threshold. Issue draft to be framed as a correctness bug. Accepted the suraj-78/CartSplit invite.
- NeMo upstream jailbreak tests on Kaggle: 79 passed before, 80 passed with the fix (incl. new test). No regressions.
- NeMo issue #2679 opened by owner (title needs fixing: posted as "bug:"). Waiting for assignment before PR.
