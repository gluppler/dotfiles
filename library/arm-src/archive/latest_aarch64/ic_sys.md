# IC — Instruction cache operation

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/ic_sys.html)

For more information, see *op0 == 0b01, cache maintenance, TLB maintenance, address translation, prediction restriction, BRBE, Trace Extension, Guarded Control Stack, and FEAT_RME_GPC3 instructions*.

This is an alias of [SYS](sys.md). This means:

- The encodings in this description are named to match the encodings of [SYS](sys.md).
- The description of [SYS](sys.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

| 31..29 | 28..26 | 25..22 | 21 | 20..19 | 18..16 | 15..12 | 11..8 | 7..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 110 | 101 | 0100 | 0 (L) | 01 | op1 | 0111 (CRn) | CRm | op2 | Rt |

#### Encoding

```asm
IC <ic_op>{, <Xt>}
```

*is equivalent to*

```asm
SYS #<op1>, C7, <Cm>, #<op2>{, <Xt>}
```

*and is the preferred disassembly when `SysOp(op1, '0111', CRm, op2) == Sys_IC`.*

## Assembler Symbols

- **`<ic_op>`**: Is an IC operation name, as listed for the IC system instruction pages, encoded in "(op1 :: CRm :: op2)":

  | op1 | CRm | op2 | \<ic_op\> | Description |
  | --- | --- | --- | --- | --- |
  | 000 | 0001 | 000 | IALLUIS | For more information, see IC IALLUIS. |
  | 000 | 0101 | 000 | IALLU | For more information, see IC IALLU. |
  | 011 | 0101 | 001 | IVAU | For more information, see IC IVAU. |
- **`<Xt>`**: Is the 64-bit name of the optional general-purpose source register, defaulting to '11111', encoded in the "Rt" field.

### Operation

The description of [SYS](sys.md) gives the operational pseudocode for this instruction.
