# Reliability Math, Queues & Tail Latency

Capacity planning and reliability targets rely on queueing laws, probability composition, and isolating tail-latency amplification.

## Availability Nines & Composition

| Availability | Max Downtime / Year | Max Downtime / Month |
| --- | --- | --- |
| `99%` (two nines) | `3.65 days` | `7.31 hours` |
| `99.9%` (three nines) | `8.77 hours` | `43.8 minutes` |
| `99.99%` (four nines) | `52.6 minutes` | `4.38 minutes` |
| `99.999%` (five nines) | `5.26 minutes` | `26.3 seconds` |

- **Series components** (`k` critical dependencies): `A_total = prod(A_i)`. Five `99.9%` services in series yield `0.999^5 = 99.5%`.
- **Parallel redundant components**: `A_total = 1 - prod(1 - A_i)`. Two independent `99%` paths yield `1 - 0.01^2 = 99.99%`.

## Little's Law & Queueing Saturation

`L = lambda * W`

where `L` is average in-flight requests, `lambda` is arrival rate (`req/s`), and `W` is mean residence time (`s`).

For an `M/M/1` queue with utilization `rho = lambda / mu < 1`:

`W = 1 / (mu - lambda) = W_service / (1 - rho)`

At `rho = 50%`, queue wait doubles latency (`2x`). At `rho = 90%`, latency jumps `10x`. Keep steady-state utilization below `~60–70%` so burst arrivals do not cause unbounded queue buildup.

## Tail-Latency Amplification & Hedged Requests

If one user request fans out in parallel to `N` backend shards and each shard has `p99` slow rate (`1%`), the probability that *at least one* shard is slow is:

`P(slow) = 1 - (1 - 0.01)^N`

For `N = 50` shards: `1 - 0.99^50 = 39.5%` of user requests hit the `p99` tail! Mitigate with **hedged requests** (send a backup read after `p95` delay if the first hasn't returned, capped by a retry budget) and **early load shedding** based on queue sojourn time (`CoDel`/LIFO drop) rather than FIFO tail-drop.
