# GCSSS2 — Guarded Control Stack Switch Stack 2

[Archive index](../README.md) · [AArch64 system instructions](AArch64-sysindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-gcsss2.html)

Validates that the most recent entry of the Guarded Control Stack that is getting switched to contains an In-progress GCS cap record, stores a Valid GCS cap record to the Guarded Control Stack that is getting switched from, and sets Xt to the address of that Valid GCS cap record.

### Configuration

This instruction is present only when FEAT_GCS is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to GCSSS2 are **UNDEFINED**.

### Attributes

GCSSS2 is a 64-bit System instruction.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:0]` | OA |

#### OA, bits [63:0]

Outgoing address, for the outgoing Guarded Control Stack.

## Executing GCSSS2

This system instruction is an alias of the SYSL instruction.

Accesses to this instruction use the following encodings in the System instruction encoding space:

```asm
GCSSS2 <Xt>
```

Encoding: `(op0 = 0b01, op1 = 0b011, CRn = 0b0111, CRm = 0b0111, op2 = 0b011)`

```asl
if !(IsFeatureImplemented(FEAT_GCS) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    if GCSEnabled(EL0) then
        X{64}(t) = GCSSS2();
    end;
elsif PSTATE.EL == EL1 then
    if GCSEnabled(EL1) then
        X{64}(t) = GCSSS2();
    end;
elsif PSTATE.EL == EL2 then
    if GCSEnabled(EL2) then
        X{64}(t) = GCSSS2();
    end;
elsif PSTATE.EL == EL3 then
    if GCSEnabled(EL3) then
        X{64}(t) = GCSSS2();
    end;
end;
```
