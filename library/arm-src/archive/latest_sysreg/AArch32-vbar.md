# VBAR — Vector Base Address Register

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-vbar.html)

When high exception vectors are not selected, holds the vector base address for exceptions that are not taken to Monitor mode or to Hyp mode.

Software must program VBAR(NS) with the required initial value as part of the PE boot sequence.

### Configuration

This register is banked between VBAR and VBAR_S and VBAR_NS.

AArch32 System register VBAR bits [31:0] are architecturally mapped to AArch64 System register [VBAR_EL1[31:0]](AArch64-vbar_el1.md).

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to VBAR are **UNDEFINED**.

### Attributes

VBAR is a 32-bit register.

This register has the following instances:

- VBAR, when EL3 is not implemented or FEAT_AA64 is implemented.
- VBAR_S, when FEAT_AA32EL3 is implemented.
- VBAR_NS, when FEAT_AA32EL3 is implemented.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:5]` | VBA |
| `[4:0]` | RES0 |

#### VBA, bits [31:5]

Vector Base Address. Bits[31:5] of the base address of the exception vectors for exceptions taken to this Exception level. Bits[4:0] of an exception vector are the exception offset.

The reset behavior of this field is:

- On a Warm reset, this field resets to an **IMPLEMENTATION DEFINED** value.

#### Bits [4:0]

Reserved, **RES0**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b000, CRn = 0b1100, CRm = 0b0000, opc2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_AA32EL1) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T12 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T12 == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) then
        R(t) = VBAR_NS();
    else
        R(t) = VBAR();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && ELUsingAArch32(EL3) then
        R(t) = VBAR_NS();
    else
        R(t) = VBAR();
    end;
elsif PSTATE.EL == EL3 then
    if SCR().NS == '0' then
        R(t) = VBAR_S();
    else
        R(t) = VBAR_NS();
    end;
end;
```

```asm
MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b000, CRn = 0b1100, CRm = 0b0000, opc2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_AA32EL1) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T12 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T12 == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) then
        VBAR_NS() = R(t);
    else
        VBAR() = R(t);
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && ELUsingAArch32(EL3) then
        VBAR_NS() = R(t);
    else
        VBAR() = R(t);
    end;
elsif PSTATE.EL == EL3 then
    if SCR().NS == '0' && CP15SDISABLE == HIGH then
        Undefined();
    elsif SCR().NS == '0' && CP15SDISABLE2 == HIGH then
        Undefined();
    else
        if SCR().NS == '0' then
            VBAR_S() = R(t);
        else
            VBAR_NS() = R(t);
        end;
    end;
end;
```
