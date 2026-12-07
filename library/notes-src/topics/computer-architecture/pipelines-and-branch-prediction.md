# Pipelines, Hazards & Branch Prediction

A classic 5-stage RISC pipeline (`IF -> ID -> EX -> MEM -> WB`) overlaps five instructions in flight, trading single-cycle latency for throughput (`IPC -> 1` in scalar in-order cores).

## Pipeline Hazards & Forwarding

::figure pipeline-hazards

| Hazard Type | Cause | Hardware Mitigation | Residual Stall |
| --- | --- | --- | --- |
| Structural | Two stages need same resource (e.g., unified memory) | Split L1 I-Cache & D-Cache, dual-port register file | 0 cycles |
| Data (RAW) | `EX` needs result just computed by prior `EX`/`MEM` | `EX->EX` and `MEM->EX` forwarding muxes | 0 cycles for ALU->ALU; **1 cycle** for Load->Use |
| Data (WAR/WAW) | Out-of-order writeback overwrites or reads out of turn | Register renaming (ROB / physical register file) | 0 cycles |
| Control | Branch target & taken/not-taken unknown until `EX`/`ID` | Branch Target Buffer (BTB) + dynamic predictor | Flush penalty = pipeline depth to resolve |

**CPU Performance Equation:**

`T_exec = IC * CPI * T_clk`

With `f_clk = 4.0 GHz` (`T_clk = 0.25 ns`), `IC = 10^9` instructions, and `CPI = 0.8`: `T_exec = 10^9 * 0.8 * 0.25e-9 = 0.20 s`.

## Dynamic Branch Predictors

Misprediction flushes `N` in-flight stages (`14–20` cycles on modern deep OoO cores), making predictor accuracy critical:

- **2-bit Saturating Counter**: States `00` (Strongly NT), `01` (Weakly NT), `10` (Weakly T), `11` (Strongly T). Prevents a single loop exit from flipping the prediction twice.
- **gshare**: XORs global branch history register (`GHR`) with lower bits of `PC` to index a Pattern History Table (`PHT`), capturing correlated branches (`if (a) ... if (b)`).
- **2bcgskew**: Skewed multi-bank predictor using different hash functions per bank with majority vote to minimize aliasing conflicts.
- **O-GEHL (Optimized Geometric History Length)**: Sums predictions across multiple tables indexed by geometric history lengths (`L(i) = alpha^i * L(1)`), capturing both very short and very long loop correlations.
- **TAGE (TAgged GEometric history length)**: State-of-the-art predictor combining a base bimodal table with tagged geometric-history-length tables; longest matching tag wins, allocating new entries on mispredictions.
