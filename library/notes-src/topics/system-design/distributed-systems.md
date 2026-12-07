# Distributed Systems, Clocks & Consensus

Over unreliable asynchronous networks, nodes experience packet loss, reordering, clock drift, and gray failures. Consensus and quorum protocols establish ordering and durability invariants despite partial failure.

## CAP & PACELC

::figure raft-quorum

- **CAP**: Under a network partition (`P`), a stateful service must choose between linearizable consistency (`C`) and total availability (`A`).
- **PACELC**: Even when there is *no* partition (`E`), systems trade off latency (`L`) against consistency (`C`) (e.g., synchronous replication vs local read/write).

## Logical & Hybrid Clocks

Physical wall clocks (`NTP`) can jump backward or skew by milliseconds.

- **Lamport Clocks**: Scalar counter `c = max(c_local, c_msg) + 1`. Guarantees `a -> b => C(a) < C(b)`, but not the converse.
- **Vector Clocks**: Array `V[1..N]` detects true concurrency (`V_a || V_b`) vs causal ordering (`V_a < V_b`).
- **HLC (Hybrid Logical Clocks)**: Combines physical timestamp (`pt`) with logical counter (`l`), bounding clock drift while preserving causal `happens-before`.

## Raft Consensus & Fencing Tokens

Raft decomposes consensus into:
1. **Leader Election**: Randomized election timeouts (`150–300 ms`) break split votes; candidate needs majority (`floor(N/2) + 1`) and must hold a log at least as up-to-date as voters.
2. **Log Replication**: Leader appends entry, replicates via `AppendEntries`, and commits once stored on a majority.
3. **Safety**: Only leaders with all committed entries can be elected (`RequestVote` log check).

**Split-brain prevention:** Leases alone are unsafe under GC pauses or clock skew. Issue monotonically increasing **fencing tokens** (`term, index`) from consensus and require storage targets to reject stale tokens.

## Quorums & Consistent Hashing

For `N` replicas, write quorum `W`, and read quorum `R`:

`W + R > N`

ensures read and write quorums overlap by at least one up-to-date replica (e.g., `N = 3, W = 2, R = 2`). Note that sloppy quorums (`hinted handoff`) relax this to preserve availability at the cost of stale reads. Consistent hashing with **virtual nodes (`vnodes`)** maps keys and shards onto a `[0, 2^64)` ring so adding or removing a node moves only `~1/K` of keys.
