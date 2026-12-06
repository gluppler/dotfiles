# Out-of-Order Execution, SIMD & Roofline

Superscalar out-of-order (OoO) cores extract instruction-level parallelism (ILP) dynamically while maintaining sequential program semantics through in-order commit.

## Register Renaming & Tomasulo + ROB

1. **Decode & Rename**: Architectural registers (`r0..r31`) are mapped via the Register Alias Table (`RAT`) to a larger pool of physical registers (`PRF`), eliminating false `WAR` and `WAW` hazards.
2. **Issue / Reservation Stations**: Renamed micro-ops wait in issue queues until all source operand tags are broadcast on the Common Data Bus (`CDB`).
3. **Execute (Out-of-Order)**: Independent ALU, branch, and load/store units execute as soon as operands are ready.
4. **Commit / Retire (In-Order)**: The Reorder Buffer (`ROB`) commits results to architectural state strictly in program order, enabling **precise exceptions** and clean **branch misprediction rollback**.

## Load/Store Queue & Memory Disambiguation

- Loads check the Store Queue (`STQ`) for older uncommitted stores to the same physical address (`store-to-load forwarding`).
- Speculative memory disambiguation predicts whether a load depends on an older store with an unresolved address; on a false positive, only the dependent load chain (or pipeline) replays.

## SIMD & Roofline Performance Model

SIMD (`ARM NEON`, `SVE`, `x86 AVX2/AVX-512`) applies one instruction across `4–16` packed lanes simultaneously. Whether a kernel is **compute-bound** or **memory-bandwidth-bound** is determined by its **Operational Intensity (`I`)** (`FLOP / Byte` transferred from DRAM):

`P_attainable = min(P_peak, I * BW_mem)`

**Worked example:** A core with `P_peak = 64 GFLOP/s` and `BW_mem = 32 GB/s` has a ridge point at `I_ridge = 64 / 32 = 2.0 FLOP/Byte`. A vector dot-product (`1` multiply + `1` add = `2 FLOP` per `2 * 4 = 8 Bytes` of `f32` = `0.25 FLOP/Byte`) is **memory-bound** at `0.25 * 32 = 8 GFLOP/s` (`12.5%` of peak) unless cache-blocked/fused with more arithmetic per loaded byte.
