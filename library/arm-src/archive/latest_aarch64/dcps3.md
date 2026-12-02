# DCPS3 — Debug change PE state to EL3

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/dcps3.html)

This instruction, when executed in Debug state:

- If executed at EL3, selects SP_EL3.
- Otherwise, changes the current Exception level and SP to EL3 using SP_EL3.

The target Exception level of a DCPS3 instruction is EL3.

On executing a DCPS3 instruction:

- ELR_EL3 becomes **UNKNOWN**.
- SPSR_EL3 becomes **UNKNOWN**.
- ESR_EL3 becomes **UNKNOWN**.
- DLR_EL0 and DSPSR_EL0 become **UNKNOWN**.
- The endianness is set according to SCTLR_EL3.EE.

This instruction is always **UNDEFINED** in Non-debug state.

This instruction is **UNDEFINED** at all Exception levels if either:

- *EDSCR*.SDD == 1.
- EL3 is not implemented.

For more information on the operation of the DCPS\<n\> instructions, see *DCPS*.

| 31..29 | 28..26 | 25..24 | 23..21 | 20..5 | 4..2 | 1..0 |
| --- | --- | --- | --- | --- | --- | --- |
| 110 | 101 | 00 | 101 (opc) | imm16 | 000 (op2) | 11 (LL) |

#### Encoding

```asm
DCPS3 {#<imm>}
```

#### Decode

```asl
// Empty.
```

## Assembler Symbols

- **`<imm>`**: Is an optional 16-bit unsigned immediate, in the range 0 to 65535, defaulting to 0 and encoded in the "imm16" field.

## Operation

```asl
if !Halted() then Undefined(); end;
DCPSInstruction(EL3);
```
