# ACTLR2 — Auxiliary Control Register 2

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-actlr2.html)

Provides additional space to the ACTLR register to hold **IMPLEMENTATION DEFINED** trap functionality for execution at EL1 and EL0.

### Configuration

This register is banked between ACTLR2 and ACTLR2_S and ACTLR2_NS.

AArch32 System register ACTLR2 bits [31:0] are architecturally mapped to AArch64 System register [ACTLR_EL1[63:32]](AArch64-actlr_el1.md).

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to ACTLR2 are **UNDEFINED**.

In Armv8.0 and Armv8.1, it is **IMPLEMENTATION DEFINED** whether this register is implemented, or whether it causes **UNDEFINED** exceptions when accessed. The implementation of this register can be detected by examining [ID_MMFR4](AArch32-id_mmfr4.md).AC2.

From Armv8.2, this register must be implemented.

### Attributes

ACTLR2 is a 32-bit register.

This register has the following instances:

- ACTLR2, when EL3 is not implemented or FEAT_AA64 is implemented.
- ACTLR2_S, when FEAT_AA32EL3 is implemented.
- ACTLR2_NS, when FEAT_AA32EL3 is implemented.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:0]` | IMPLEMENTATION DEFINED |

#### IMPLEMENTATION DEFINED, bits [31:0]

**IMPLEMENTATION DEFINED**.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b000, CRn = 0b0001, CRm = 0b0000, opc2 = 0b011)`

```asl
if !IsFeatureImplemented(FEAT_AA32EL1) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T1 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T1 == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TACR == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TAC == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) then
        R(t) = ACTLR2_NS();
    else
        R(t) = ACTLR2();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && ELUsingAArch32(EL3) then
        R(t) = ACTLR2_NS();
    else
        R(t) = ACTLR2();
    end;
elsif PSTATE.EL == EL3 then
    if SCR().NS == '0' then
        R(t) = ACTLR2_S();
    else
        R(t) = ACTLR2_NS();
    end;
end;
```

```asm
MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b000, CRn = 0b0001, CRm = 0b0000, opc2 = 0b011)`

```asl
if !IsFeatureImplemented(FEAT_AA32EL1) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T1 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T1 == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TACR == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TAC == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) then
        ACTLR2_NS() = R(t);
    else
        ACTLR2() = R(t);
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && ELUsingAArch32(EL3) then
        ACTLR2_NS() = R(t);
    else
        ACTLR2() = R(t);
    end;
elsif PSTATE.EL == EL3 then
    if SCR().NS == '0' then
        ACTLR2_S() = R(t);
    else
        ACTLR2_NS() = R(t);
    end;
end;
```
