# System Design & Resilience Patterns

Well-structured services isolate domain logic from I/O adapters, bound every queue, and fail fast before cascading saturation takes down upstream callers.

## Structural Patterns

- **Hexagonal (Ports & Adapters)**: Core domain state machines depend only on narrow interfaces (`ports`); storage, HTTP, and IPC drivers (`adapters`) plug in at the boundary, keeping unit tests deterministic and fast.
- **CQRS (Command Query Responsibility Segregation)**: Separate write validation/mutation paths from denormalized read projections when read/write patterns diverge sharply.
- **Actor Model**: Single-writer state encapsulated behind bounded message mailboxes eliminates shared-memory locks.

## Resilience & Traffic Control

| Pattern | Problem Solved | Key Parameter |
| --- | --- | --- |
| **Circuit Breaker** | Prevent hammering a failing dependency | Closed -> Open on error threshold -> Half-Open probe after cooldown |
| **Bulkhead** | Isolate noisy tenants or slow downstream pools | Separate worker/connection pools per dependency class |
| **Bounded Queue + Backpressure** | Prevent unbounded memory growth & OOM kills | Fixed capacity + explicit `429`/`503` rejection at ingress |
| **Token Bucket** | Smooth bursty traffic while enforcing average rate | `rate` (tokens/s) + `burst` (bucket capacity) |
| **Idempotency Keys** | Safe client retries on network timeouts | Client-supplied UUID + atomic `(key, response)` record |
| **Transactional Outbox** | Atomic DB commit + event publish without 2PC | Write domain row + `outbox` row in one local transaction; relay polls/CDCs |

## Retry & Timeout Discipline

Always pair **bounded per-attempt timeouts** with **exponential backoff + full jitter** (`sleep = random(0, min(cap, base * 2^attempt))`) and a **retry budget** (e.g., max 10–20% extra traffic). Retrying without jitter or caps creates synchronized thundering herds during recovery.
