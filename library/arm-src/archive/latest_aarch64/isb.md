# ISB — Instruction synchronization barrier

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/isb.html)

This instruction flushes the pipeline in the PE and is a context synchronization event. For more information, see *Instruction Synchronization Barrier (ISB)*.

| 31..29 | 28..26 | 25..12 | 11..8 | 7 | 6..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- |
| 110 | 101 | 01000000110011 | CRm | 1 | 10 (opc) | 11111 (Rt) |

#### Encoding

```asm
ISB {<option>|#<imm>}
```

#### Decode

```asl
// no additional decoding required
```

## Assembler Symbols

- **`<option>`**: Specifies an optional limitation on the barrier operation. Values are:

  - **SY**: Full system barrier operation, encoded as CRm = 0b1111. Can be omitted.

  All other encodings of "CRm" are reserved. The corresponding instructions execute as full system barrier operations, but must not be relied upon by software.
- **`<imm>`**: Is an optional 4-bit unsigned immediate, in the range 0 to 15, defaulting to 15 and encoded in the "CRm" field.

## Operation

```asl
InstructionSynchronizationBarrier();

if IsFeatureImplemented(FEAT_BRBE) && BRBEBranchOnISB() then
    BRBEISB();
end;
```
