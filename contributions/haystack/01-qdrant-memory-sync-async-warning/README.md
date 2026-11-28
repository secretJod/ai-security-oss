# haystack-core-integrations #4271: warn when a `:memory:` Qdrant store mixes sync and async clients

**Issue:** https://github.com/deepset-ai/haystack-core-integrations/issues/4271

## Problem
`QdrantDocumentStore(location=":memory:")` lazily creates a `QdrantClient` for sync methods and an
`AsyncQdrantClient` for async methods. Each one gets its own separate in-memory database. If you write with
`write_documents_async()` and then read with `count_documents()`, you get 0 back, with no error and no warning (`repro.py`: `async: 1 sync: 0`).

## How found
Scouting for unclaimed, maintainer-scoped issues. The maintainer (sjrl) had already ruled out sharing state
(#1480, #3093) and suggested a warning when the second client is created on a `:memory:` store.

## Fix
`_warn_if_in_memory_clients_diverge()` runs after each client is created. When the location is `:memory:` and
both clients now exist, it logs one warning that points to using a single API, or `url`/`host`. The warning fires only once,
because each client is created only once. The `location` docstring also mentions the limitation.

## Tests
Three unit tests in `tests/test_document_store_async.py`:
- async client first, then sync: warns exactly once, even after more calls;
- sync client first, then async: warns once;
- stores that only use one client: no warning.

The two warning tests fail without the fix. The full Qdrant unit suite passes (219), and ruff is clean.

## Review & outcome
Not submitted. Another contributor opened PR #4347 with the same fix on 2026-11-27, before we claimed the issue, so we did not open a duplicate. Lesson: claim the issue as soon as the fix is verified.
