# SSBB — Speculative store bypass barrier

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/ssbb_dsb.html)

This instruction is a memory barrier that prevents speculative loads from bypassing earlier stores to the same virtual address under certain conditions. For more information and details of the semantics, see *Speculative Store Bypass Barrier (SSBB)*.

This is an alias of [DSB](dsb.md). This means:

- The encodings in this description are named to match the encodings of [DSB](dsb.md).
- The description of [DSB](dsb.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

| 31..29 | 28..26 | 25..12 | 11..8 | 7 | 6..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- |
| 110 | 101 | 01000000110011 | 0000 (CRm) | 1 | 00 (opc) | 11111 (Rt) |

#### Encoding

```asm
SSBB
```

*is equivalent to*

```asm
DSB #0
```

*and is always the preferred disassembly.*

### Operation

The description of [DSB](dsb.md) gives the operational pseudocode for this instruction.
