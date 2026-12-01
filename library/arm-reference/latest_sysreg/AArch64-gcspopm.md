# GCSPOPM — Guarded Control Stack Pop

[Archive index](../README.md) · [AArch64 system instructions](AArch64-sysindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-gcspopm.html)

Loads the 64-bit doubleword that is pointed to by the current GCS pointer register, writes it to the destination register, and increments the current GCS pointer register by the size of a GCS procedure return record.

### Configuration

This instruction is present only when FEAT_GCS is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to GCSPOPM are **UNDEFINED**.

### Attributes

GCSPOPM is a 64-bit System instruction.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:0]` | Output |

#### Output, bits [63:0]

Output value for GCS procedure return record.

## Executing GCSPOPM

This system instruction is an alias of the SYSL instruction.

Accesses to this instruction use the following encodings in the System instruction encoding space:

```asm
GCSPOPM {<Xt>}
```

Encoding: `(op0 = 0b01, op1 = 0b011, CRn = 0b0111, CRm = 0b0111, op2 = 0b001)`

```asl
if !(IsFeatureImplemented(FEAT_GCS) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    if GCSEnabled(EL0) then
        X{64}(t) = GCSPOPM();
    end;
elsif PSTATE.EL == EL1 then
    if GCSEnabled(EL1) then
        X{64}(t) = GCSPOPM();
    end;
elsif PSTATE.EL == EL2 then
    if GCSEnabled(EL2) then
        X{64}(t) = GCSPOPM();
    end;
elsif PSTATE.EL == EL3 then
    if GCSEnabled(EL3) then
        X{64}(t) = GCSPOPM();
    end;
end;
```
