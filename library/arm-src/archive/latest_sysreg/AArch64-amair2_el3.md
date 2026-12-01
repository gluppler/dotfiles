# AMAIR2_EL3 — Extended Auxiliary Memory Attribute Indirection Register (EL3)

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-amair2_el3.html)

Provides **IMPLEMENTATION DEFINED** memory attributes for the memory regions specified by [MAIR2_EL3](AArch64-mair2_el3.md).

### Configuration

This register is present only when FEAT_AIE is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to AMAIR2_EL3 are **UNDEFINED**.

### Attributes

AMAIR2_EL3 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:0]` | IMPLEMENTATION DEFINED |

#### IMPLEMENTATION DEFINED, bits [63:0]

**IMPLEMENTATION DEFINED**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, AMAIR2_EL3
```

Encoding: `(op0 = 0b11, op1 = 0b110, CRn = 0b1010, CRm = 0b0011, op2 = 0b001)`

```asl
if !(IsFeatureImplemented(FEAT_AIE) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    X{64}(t) = AMAIR2_EL3();
end;
```

```asm
MSR AMAIR2_EL3, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b110, CRn = 0b1010, CRm = 0b0011, op2 = 0b001)`

```asl
if !(IsFeatureImplemented(FEAT_AIE) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    if IsFeatureImplemented(FEAT_FGWTE3) && FGWTE3_EL3().AMAIR2_EL3 == '1' then
        AArch64_SystemAccessTrap(EL3, 0x18);
    else
        AMAIR2_EL3() = X{64}(t);
    end;
end;
```
