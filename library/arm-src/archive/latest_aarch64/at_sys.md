# AT — Address translate

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/at_sys.html)

For more information, see *op0 == 0b01, cache maintenance, TLB maintenance, address translation, prediction restriction, BRBE, Trace Extension, Guarded Control Stack, and FEAT_RME_GPC3 instructions*.

This is an alias of [SYS](sys.md). This means:

- The encodings in this description are named to match the encodings of [SYS](sys.md).
- The description of [SYS](sys.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

| 31..29 | 28..26 | 25..22 | 21 | 20..19 | 18..16 | 15..12 | 11..8 | 7..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 110 | 101 | 0100 | 0 (L) | 01 | op1 | 0111 (CRn) | 100x (CRm) | op2 | Rt |

#### Encoding

```asm
AT <at_op>, <Xt>
```

*is equivalent to*

```asm
SYS #<op1>, C7, <Cm>, #<op2>, <Xt>
```

*and is the preferred disassembly when `SysOp(op1, '0111', CRm, op2) == Sys_AT`.*

## Assembler Symbols

- **`<at_op>`**: Is an AT operation name, as listed for the AT system instruction group, encoded in "(op1 :: CRm :: op2)":

  | op1 | CRm | op2 | \<at_op\> | Architectural Feature | Description |
  | --- | --- | --- | --- | --- | --- |
  | 000 | 1000 | 000 | S1E1R | - | For more information, see AT S1E1R. |
  | 000 | 1000 | 001 | S1E1W | - | For more information, see AT S1E1W. |
  | 000 | 1000 | 010 | S1E0R | - | For more information, see AT S1E0R. |
  | 000 | 1000 | 011 | S1E0W | - | For more information, see AT S1E0W. |
  | 000 | 1001 | 000 | S1E1RP | FEAT_PAN2 | For more information, see AT S1E1RP. |
  | 000 | 1001 | 001 | S1E1WP | FEAT_PAN2 | For more information, see AT S1E1WP. |
  | 000 | 1001 | 010 | S1E1A | FEAT_ATS1A | For more information, see AT S1E1A. |
  | 100 | 1000 | 000 | S1E2R | - | For more information, see AT S1E2R. |
  | 100 | 1000 | 001 | S1E2W | - | For more information, see AT S1E2W. |
  | 100 | 1000 | 100 | S12E1R | - | For more information, see AT S12E1R. |
  | 100 | 1000 | 101 | S12E1W | - | For more information, see AT S12E1W. |
  | 100 | 1000 | 110 | S12E0R | - | For more information, see AT S12E0R. |
  | 100 | 1000 | 111 | S12E0W | - | For more information, see AT S12E0W. |
  | 100 | 1001 | 010 | S1E2A | FEAT_ATS1A | For more information, see AT S1E2A. |
  | 110 | 1000 | 000 | S1E3R | - | For more information, see AT S1E3R. |
  | 110 | 1000 | 001 | S1E3W | - | For more information, see AT S1E3W. |
  | 110 | 1001 | 010 | S1E3A | FEAT_ATS1A | For more information, see AT S1E3A. |
- **`<Xt>`**: Is the 64-bit name of the general-purpose source register, encoded in the "Rt" field.

### Operation

The description of [SYS](sys.md) gives the operational pseudocode for this instruction.
