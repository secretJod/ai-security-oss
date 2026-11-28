# kafka-python: an empty `bootstrap_servers` entry silently became localhost:9092

**PR:** https://github.com/dpkp/kafka-python/pull/3215 (opened 2026-11-29)

## Problem
`bootstrap_servers="b1:9092,b2:9092,"` has a trailing comma, which is common when the value is built from env vars. The
client added a third bootstrap host `('', 9092)`, and `getaddrinfo('')` resolves that to localhost. The result is
noisy connection errors, or bootstrapping against a local broker nobody configured.

## How found
A scout agent read the less-used config-parsing paths in Kafka/RabbitMQ Python clients. The candidates were ranked by how
often each repo merges outside PRs, and kafka-python ranked highest. I reproduced it without a broker, and searched issues and PRs for duplicates (none).

## Root cause
`kafka/cluster.py` `collect_hosts()` splits on `,` and passes every piece, including empty ones, to
`get_ip_port_afi`, which defaults the host to `''` and the port to 9092.

## Fix
Strip each entry, remove the `PROTOCOL://` prefix, and skip the entry if nothing is left. This matches the Java client's
`ClientUtils.parseAndValidateAddresses`.

## Tests
`test_collect_hosts__ignores_empty_entries`, with 5 parametrized cases. It fails before the fix and passes after. Full unit suite: 2764 passed.

## Review & outcome
_pending_
