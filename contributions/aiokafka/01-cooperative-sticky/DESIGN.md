# Draft comment for aio-libs/aiokafka#1126 (not posted yet)

Issue: https://github.com/aio-libs/aiokafka/issues/1126 (open, unassigned, no PR; users asking since 2025).
Read against aiokafka `master` (shallow clone, 2026-12-02).

---

Hi! I'd like to work on this. Since it's more than a new assignor, here's how I'd approach it before writing code. Happy to change any of it.

## Why it's more than an assignor

`CooperativeStickyAssignor` only makes sense with the cooperative rebalance protocol from KIP-429. Today aiokafka is eager-only:

- `GroupCoordinator._on_join_prepare` revokes the whole previous assignment before every join;
- `SubscriptionState` builds a brand-new `Assignment` each rebalance, and the per-partition state (positions, committed-offset futures) lives on that object, so every partition goes back to `AWAITING_RESET` and the fetcher stops everything while `reassignment_in_progress`;
- `ConsumerProtocolMemberMetadata` is version 0, which has no `owned_partitions` field.

So the gain (members keep consuming the partitions they keep) needs changes in four places. I'd split it into small PRs, each useful and reviewable on its own:

## Proposed PRs

1. **Protocol, no behaviour change.** Add consumer protocol subscription v1 (`owned_partitions`), still decoding v0 from older members. Assignors declare which rebalance protocols they support (`EAGER`, `COOPERATIVE`). The group uses cooperative only when every configured assignor supports it, as in the Java client. Eager stays the default.
2. **`CooperativeStickyAssignor`.** Reuse the existing sticky algorithm and add the cooperative step: a partition that moves from member A to member B is left out of B's assignment in this round (A still owns it). A then revokes it and the follow-up rebalance gives it to B. Unit tests ported from the Java client's `CooperativeStickyAssignorTest` cases.
3. **Coordinator + subscription state.**
   - In cooperative mode, `_on_join_prepare` revokes nothing up front (except when partitions are lost).
   - After the join, `revoked = owned - new` and `added = new - owned`. Call `on_partitions_revoked(revoked)` and `on_partitions_assigned(added)` only for those, and rejoin if `revoked` is non-empty.
   - The new `Assignment` carries over the `TopicPartitionState` of retained partitions, so their positions survive and the fetcher keeps fetching them during the rebalance.
   - Lost partitions (generation reset, fenced member) are revoked in full. aiokafka's listener has no `on_partitions_lost`, so I'd call `on_partitions_revoked` for them, which is the Java default. Open to adding `on_partitions_lost` if you prefer.
   - Auto-commit before revoking only the revoked partitions.
4. **Integration test + measurement.** On the existing Docker test setup: 3 consumers on a 12-partition topic, a 4th joins. Check that no message is lost or processed twice beyond at-least-once, and that consumers keep receiving records for retained partitions during the rebalance (with eager they all stop). I'd report the consumption gap for both modes.

## Compatibility

- The default stays `RoundRobin`/eager, so nothing changes unless a user opts in.
- Moving a running group from eager to cooperative needs two rolling bounces, as in Java: first `[CooperativeStickyAssignor, <current>]`, then cooperative only. I'll document this.
- KIP-429 is entirely client-side (the broker passes the metadata through), so no new broker version is needed. The newer KIP-848 server-side protocol is separate and out of scope here.

## Questions

1. Does this split work for you, and is the Java-style "cooperative only if all assignors support it" rule OK?
2. `on_partitions_lost`: map to `on_partitions_revoked` (simpler), or add the new callback?
3. Any concerns about carrying `TopicPartitionState` across `Assignment` objects? That's the most delicate part, and I'd like it to fit the way you see the subscription state evolving.

I'll start with PR 1 once you're happy with the direction.

_I used Claude Code to help read the codebase and draft this; I've reviewed it and will own the implementation._
