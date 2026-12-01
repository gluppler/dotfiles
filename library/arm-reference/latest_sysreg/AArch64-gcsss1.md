# GCSSS1 — Guarded Control Stack Switch Stack 1

[Archive index](../README.md) · [AArch64 system instructions](AArch64-sysindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-gcsss1.html)

Validates that the stack being switched to contains a Valid GCS cap record, stores an In-progress GCS cap record on to the stack that is getting switched to and sets the current GCS pointer register to the stack that is getting switched to.

### Configuration

This instruction is present only when FEAT_GCS is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to GCSSS1 are **UNDEFINED**.

### Attributes

GCSSS1 is a 64-bit System instruction.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:0]` | IA |

#### IA, bits [63:0]

Incoming address, for the incoming Guarded Control Stack.

## Executing GCSSS1

This system instruction is an alias of the SYS instruction.

Accesses to this instruction use the following encodings in the System instruction encoding space:

```asm
GCSSS1 <Xt>
```

Encoding: `(op0 = 0b01, op1 = 0b011, CRn = 0b0111, CRm = 0b0111, op2 = 0b010)`

```asl
if !(IsFeatureImplemented(FEAT_GCS) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    if GCSEnabled(EL0) then
        GCSSS1(X{64}(t));
    end;
elsif PSTATE.EL == EL1 then
    if GCSEnabled(EL1) then
        GCSSS1(X{64}(t));
    end;
elsif PSTATE.EL == EL2 then
    if GCSEnabled(EL2) then
        GCSSS1(X{64}(t));
    end;
elsif PSTATE.EL == EL3 then
    if GCSEnabled(EL3) then
        GCSSS1(X{64}(t));
    end;
end;
```
