# Caches, Virtual Memory, Coherence & DRAM

Bridging the 100x+ latency gap between a 0.25 ns CPU cycle and ~60–100 ns DRAM access requires set-associative caches, virtual-to-physical translation, hardware coherence, and bank-aware DRAM scheduling.

## Cache Addressing & AMAT

::figure mesi-hierarchy

A `C`-byte cache with `B`-byte blocks and `A`-way associativity has `S = C / (B * A)` sets:

- **Block offset**: `log2(B)` bits (`6 bits` for `64 B` cache line).
- **Set index**: `log2(S)` bits.
- **Tag**: remaining upper address bits.

**Average Memory Access Time (AMAT):**

`AMAT = T_hit + MR * MissPenalty`

**Worked example:** `L1 hit = 1 ns`, `L1 miss rate = 4%`, `L2 hit = 4 ns`, `L2 local miss rate = 25%`, `DRAM penalty = 80 ns`. `AMAT = 1 + 0.04 * (4 + 0.25 * 80) = 1 + 0.04 * 24 = 1.96 ns`.

## Virtual Memory, Page Tables & TLB

- A `4 KiB` page (`12-bit` offset) on 48-bit virtual addresses walks a 4-level radix page table (`PGD -> PUD -> PMD -> PTE`). A **TLB miss** costs `4` dependent memory references (`~20–200` cycles) unless cached in intermediate paging-structure caches or coalesced with **2 MiB / 1 GiB hugepages**.
- **VIPT (Virtually Indexed, Physically Tagged)** L1 caches perform TLB lookup in parallel with cache indexing; this stays alias-free when `C / A <= PageSize` (e.g., `32 KiB`, 8-way with `4 KiB` pages: `32 KiB / 8 = 4 KiB`).

## MESI Coherence & False Sharing

Multi-core snooping or directory coherence tracks each `64 B` cache line in four states:

| State | Valid | Clean/Dirty | Exclusive | Permitted Local Ops |
| --- | --- | --- | --- | --- |
| **M** (Modified) | Yes | Dirty | Yes | Read & Write silently; must supply on remote read |
| **E** (Exclusive) | Yes | Clean | Yes | Read silently; upgrades to M on write without bus traffic |
| **S** (Shared) | Yes | Clean | No | Read silently; write requires invalidating peers (`RFO`) |
| **I** (Invalid) | No | — | No | Miss; triggers bus/directory transaction |

**False sharing:** Two threads modifying *different* variables that happen to sit in the *same* `64 B` cache line bounce the line back and forth between `M` and `I` across cores. Pad per-thread counters to `64 B` (`alignas(64)`) to eliminate coherence ping-pong.

## DRAM Organization & Row Buffers

DRAM is organized into channels -> ranks -> bank groups -> banks -> rows (`~8 KiB`) x columns. Accessing an already-open row (**row-buffer hit**, `tCAS ~ 14 ns`) is much faster than closing an open row (`tRP`, precharge) and opening another (`tRCD`, activate). Strided/sequential access maximizes row-buffer hits; random pointer chasing suffers full `tRP + tRCD + tCAS`.
