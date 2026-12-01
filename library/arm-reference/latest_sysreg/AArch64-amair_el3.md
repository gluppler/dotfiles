# AMAIR_EL3 — Auxiliary Memory Attribute Indirection Register (EL3)

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-amair_el3.html)

Provides **IMPLEMENTATION DEFINED** memory attributes for the memory regions specified by [MAIR_EL3](AArch64-mair_el3.md).

### Configuration

This register is present only when EL3 is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to AMAIR_EL3 are **UNDEFINED**.

### Attributes

AMAIR_EL3 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:0]` | IMPLEMENTATION DEFINED |

AMAIR_EL3 is permitted to be cached in a TLB.

#### IMPLEMENTATION DEFINED, bits [63:0]

**IMPLEMENTATION DEFINED**.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, AMAIR_EL3
```

Encoding: `(op0 = 0b11, op1 = 0b110, CRn = 0b1010, CRm = 0b0011, op2 = 0b000)`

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
    X{64}(t) = AMAIR_EL3();
end;
```

```asm
MSR AMAIR_EL3, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b110, CRn = 0b1010, CRm = 0b0011, op2 = 0b000)`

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
    if IsFeatureImplemented(FEAT_FGWTE3) && FGWTE3_EL3().AMAIR_EL3 == '1' then
        AArch64_SystemAccessTrap(EL3, 0x18);
    else
        AMAIR_EL3() = X{64}(t);
    end;
end;
```
