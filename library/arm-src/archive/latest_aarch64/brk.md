# BRK — Breakpoint instruction

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/brk.html)

This instruction generates a Breakpoint Instruction exception. The PE records the exception in *ESR_ELx*, using the EC value 0x3C, and captures the value of the immediate argument in *ESR_ELx*.ISS.

Within a guarded memory region, while *PSTATE*.BTYPE != 0b00, a `BRK` instruction will not generate a Branch Target exception and will generate a Breakpoint Instruction exception as normal. For more information, see *PSTATE.BTYPE*.

| 31..29 | 28..26 | 25..24 | 23..21 | 20..5 | 4..2 | 1..0 |
| --- | --- | --- | --- | --- | --- | --- |
| 110 | 101 | 00 | 001 (opc) | imm16 | 000 (op2) | 00 (LL) |

#### Encoding

```asm
BRK #<imm>
```

#### Decode

```asl
let comment : bits(16) = imm16;
if IsFeatureImplemented(FEAT_BTI) then
    SetBTypeCompatible(TRUE);
end;
```

## Assembler Symbols

- **`<imm>`**: Is a 16-bit unsigned immediate, in the range 0 to 65535, encoded in the "imm16" field.

## Operation

```asl
AArch64_SoftwareBreakpoint(comment);
```
