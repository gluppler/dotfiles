# AFSR1_EL3 — Auxiliary Fault Status Register 1 (EL3)

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-afsr1_el3.html)

Provides additional **IMPLEMENTATION DEFINED** fault status information for exceptions taken to EL3.

### Configuration

This register is present only when EL3 is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to AFSR1_EL3 are **UNDEFINED**.

### Attributes

AFSR1_EL3 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:0]` | IMPLEMENTATION DEFINED |

#### IMPLEMENTATION DEFINED, bits [63:0]

**IMPLEMENTATION DEFINED**.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, AFSR1_EL3
```

Encoding: `(op0 = 0b11, op1 = 0b110, CRn = 0b0101, CRm = 0b0001, op2 = 0b001)`

```asl
if !(HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    X{64}(t) = AFSR1_EL3();
end;
```

```asm
MSR AFSR1_EL3, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b110, CRn = 0b0101, CRm = 0b0001, op2 = 0b001)`

```asl
if !(HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    if IsFeatureImplemented(FEAT_FGWTE3) && FGWTE3_EL3().AFSR1_EL3 == '1' then
        AArch64_SystemAccessTrap(EL3, 0x18);
    else
        AFSR1_EL3() = X{64}(t);
    end;
end;
```
