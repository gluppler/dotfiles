# PMXEVTYPER — Performance Monitors Selected Event Type Register

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-pmxevtyper.html)

When [PMSELR](AArch32-pmselr.md).SEL selects an event counter, this accesses a [PMEVTYPER\<n\>](AArch32-pmevtypern.md) register. When [PMSELR](AArch32-pmselr.md).SEL selects the cycle counter, this accesses [PMCCFILTR](AArch32-pmccfiltr.md).

### Configuration

AArch32 System register PMXEVTYPER bits [31:0] are architecturally mapped to AArch64 System register [PMXEVTYPER_EL0[31:0]](AArch64-pmxevtyper_el0.md).

This register is present only when FEAT_AA32 is implemented and FEAT_PMUv3 is implemented. Otherwise, direct accesses to PMXEVTYPER are **UNDEFINED**.

### Attributes

PMXEVTYPER is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:0]` | ETR |

#### ETR, bits [31:0]

Event type register or [PMCCFILTR](AArch32-pmccfiltr.md).

When [PMSELR](AArch32-pmselr.md).SEL == 31, this register accesses [PMCCFILTR](AArch32-pmccfiltr.md).

Otherwise, this register accesses [PMEVTYPER\<n\>](AArch32-pmevtypern.md) where n is the value in [PMSELR](AArch32-pmselr.md).SEL.

## Access Instructions

If FEAT_FGT is implemented, and [PMSELR](AArch32-pmselr.md).SEL is not 31 and is greater than or equal to the number of accessible event counters, then the behavior of permitted reads and writes of [PMXEVTYPER](AArch32-pmxevtyper.md) is as follows:

- If [PMSELR](AArch32-pmselr.md).SEL is greater than or equal to the Effective value of [PMCCR](pmu.pmccr.md).EPMN, the access is **UNDEFINED**.
- Otherwise, the access is trapped to EL2.

If FEAT_FGT is not implemented, and [PMSELR](AArch32-pmselr.md).SEL is not 31 and is greater than or equal to the number of accessible event counters, then reads and writes of [PMXEVTYPER](AArch32-pmxevtyper.md) are **CONSTRAINED UNPREDICTABLE**, and the following behaviors are permitted:

- Accesses to the register are **UNDEFINED**.
- Accesses to the register behave as RAZ/WI.
- Accesses to the register execute as a `NOP`
- Accesses to the register behave as if [PMSELR](AArch32-pmselr.md).SEL has an **UNKNOWN** value less than the number of event counters accessible at the current Exception level and Security state.
- Accesses to the register behave as if [PMSELR](AArch32-pmselr.md).SEL is 31.
- If EL2 is implemented and enabled in the current Security state, and [PMSELR](AArch32-pmselr.md).SEL is less than the number of implemented event counters, accesses from EL1 or permitted accesses from EL0 are trapped to EL2.

Permitted reads and writes of PMXEVTYPER are RAZ/WI if all of the following are true:

- FEAT_PMUv3p9 is implemented.
- EL0 is the current Exception level.
- EL1 is using AArch64.
- [PMUSERENR_EL0](AArch64-pmuserenr_el0.md).UEN is 1.
- Any of the following are true:
  - [PMSELR](AArch32-pmselr.md).SEL is not '31' and [PMUACR_EL1](AArch64-pmuacr_el1.md).P<UInt([PMSELR](AArch32-pmselr.md).SEL)> is 0.
  - [PMSELR](AArch32-pmselr.md).SEL is '31' and [PMUACR_EL1](AArch64-pmuacr_el1.md).C is 0.

Permitted writes of PMXEVTYPER are ignored if all of the following are true:

- FEAT_PMUv3p9 is implemented.
- EL0 is the current Exception level.
- EL1 is using AArch64.
- [PMUSERENR_EL0](AArch64-pmuserenr_el0.md).UEN is 1.
- Any of the following are true:
  - [PMSELR](AArch32-pmselr.md).SEL is not 31 and [PMUSERENR_EL0](AArch64-pmuserenr_el0.md).ER is 1.
  - [PMSELR](AArch32-pmselr.md).SEL is 31 and [PMUSERENR_EL0](AArch64-pmuserenr_el0.md).CR is 1.

> In EL0, an access is permitted if it is enabled by [PMUSERENR](AArch32-pmuserenr.md).EN or [PMUSERENR_EL0](AArch64-pmuserenr_el0.md).{UEN,EN}.
>
> If EL2 is implemented and enabled in the current Security state, at EL0 and EL1:
>
> - If EL2 is using AArch32, [HDCR](AArch32-hdcr.md).HPMN identifies the number of accessible event counters.
> - If EL2 is using AArch64, [MDCR_EL2](AArch64-mdcr_el2.md).HPMN identifies the number of accessible event counters.
>
> Otherwise, the number of accessible event counters is determined by the Effective value of PMCCR.EPMN. For more information, see [HDCR](AArch32-hdcr.md).HPMN, [MDCR_EL2](AArch64-mdcr_el2.md).HPMN and PMCCR.EPMN.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b000, CRn = 0b1001, CRm = 0b1101, opc2 = 0b001)`

```asl
if !(IsFeatureImplemented(FEAT_AA32) && IsFeatureImplemented(FEAT_PMUv3)) then
    Undefined();
elsif UInt(PMSELR().SEL) != 31 && UInt(PMSELR().SEL) >= GetNumEventCountersSelfHosted() then
    if IsFeatureImplemented(FEAT_FGT) then
        Undefined();
    else
        ConstrainUnpredictableProcedure(Unpredictable_PMUEVENTCOUNTER);
    end;
elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TPM == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    if IsFeatureImplemented(FEAT_AA64EL1) && !ELUsingAArch32(EL1) && (PMUSERENR_EL0().EN == '0' && (!IsFeatureImplemented(FEAT_PMUv3p9) || PMUSERENR_EL0().UEN == '0')) then
        AArch64_AArch32SystemAccessTraptoEL1orEL2(0x03);
    elsif IsFeatureImplemented(FEAT_AA32EL1) && ELUsingAArch32(EL1) && PMUSERENR().EN == '0' then
        if EL2Enabled() && (IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2)) && HCR_EL2().TGE == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && (IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2)) && HCR().TGE == '1' then
            AArch32_TakeHypTrapException(0x00);
        else
            Undefined();
        end;
    elsif EL2Enabled() && (IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2)) && EffectivelyAtEL0NotInHost() && HSTR_EL2().T9 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && (IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2)) && HSTR().T9 == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif EL2Enabled() && (IsFeatureImplemented(FEAT_AA64EL1) && !ELUsingAArch32(EL1)) && EffectivelyAtEL0NotInHost() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGRTR_EL2().PMEVTYPERn_EL0 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && (IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2)) && MDCR_EL2().TPM == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && (IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2)) && HDCR().TPM == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif EL2Enabled() && UInt(PMSELR().SEL) != 31 && UInt(PMSELR().SEL) >= GetNumEventCountersAccessible() then
        if !IsFeatureImplemented(FEAT_FGT) then
            ConstrainUnpredictableProcedure(Unpredictable_PMUEVENTCOUNTER);
        elsif IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) then
            AArch32_TakeHypTrapException(0x03);
        else
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        end;
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TPM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_AArch32SystemAccessTrap(EL3, 0x03);
        end;
    else
        if IsFeatureImplemented(FEAT_PMUv3p9) && IsFeatureImplemented(FEAT_AA64EL1) && !ELUsingAArch32(EL2) && PMUSERENR_EL0().UEN == '1' && ((UInt(PMSELR().SEL) != 31 && PMUACR_EL1()[UInt(PMSELR().SEL)] == '0') || (UInt(PMSELR().SEL) == 31 && PMUACR_EL1().C == '0')) then
            R(t) = Zeros{32};
        elsif UInt(PMSELR().SEL) == 31 then
            R(t) = PMCCFILTR();
        else
            R(t) = PMEVTYPER(UInt(PMSELR().SEL));
        end;
    end;
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T9 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T9 == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && MDCR_EL2().TPM == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HDCR().TPM == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif EL2Enabled() && UInt(PMSELR().SEL) != 31 && UInt(PMSELR().SEL) >= GetNumEventCountersAccessible() then
        if !IsFeatureImplemented(FEAT_FGT) then
            ConstrainUnpredictableProcedure(Unpredictable_PMUEVENTCOUNTER);
        elsif IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) then
            AArch32_TakeHypTrapException(0x03);
        else
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        end;
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TPM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_AArch32SystemAccessTrap(EL3, 0x03);
        end;
    else
        if UInt(PMSELR().SEL) == 31 then
            R(t) = PMCCFILTR();
        else
            R(t) = PMEVTYPER(UInt(PMSELR().SEL));
        end;
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TPM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_AArch32SystemAccessTrap(EL3, 0x03);
        end;
    else
        if UInt(PMSELR().SEL) == 31 then
            R(t) = PMCCFILTR();
        else
            R(t) = PMEVTYPER(UInt(PMSELR().SEL));
        end;
    end;
elsif PSTATE.EL == EL3 then
    if UInt(PMSELR().SEL) == 31 then
        R(t) = PMCCFILTR();
    else
        R(t) = PMEVTYPER(UInt(PMSELR().SEL));
    end;
end;
```

```asm
MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b000, CRn = 0b1001, CRm = 0b1101, opc2 = 0b001)`

```asl
if !(IsFeatureImplemented(FEAT_AA32) && IsFeatureImplemented(FEAT_PMUv3)) then
    Undefined();
elsif UInt(PMSELR().SEL) != 31 && UInt(PMSELR().SEL) >= GetNumEventCountersSelfHosted() then
    if IsFeatureImplemented(FEAT_FGT) then
        Undefined();
    else
        ConstrainUnpredictableProcedure(Unpredictable_PMUEVENTCOUNTER);
    end;
elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TPM == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    if IsFeatureImplemented(FEAT_AA64EL1) && !ELUsingAArch32(EL1) && (PMUSERENR_EL0().EN == '0' && (!IsFeatureImplemented(FEAT_PMUv3p9) || PMUSERENR_EL0().UEN == '0')) then
        AArch64_AArch32SystemAccessTraptoEL1orEL2(0x03);
    elsif IsFeatureImplemented(FEAT_AA32EL1) && ELUsingAArch32(EL1) && PMUSERENR().EN == '0' then
        if EL2Enabled() && (IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2)) && HCR_EL2().TGE == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && (IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2)) && HCR().TGE == '1' then
            AArch32_TakeHypTrapException(0x00);
        else
            Undefined();
        end;
    elsif EL2Enabled() && (IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2)) && EffectivelyAtEL0NotInHost() && HSTR_EL2().T9 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && (IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2)) && HSTR().T9 == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif EL2Enabled() && (IsFeatureImplemented(FEAT_AA64EL1) && !ELUsingAArch32(EL1)) && EffectivelyAtEL0NotInHost() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGWTR_EL2().PMEVTYPERn_EL0 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && (IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2)) && MDCR_EL2().TPM == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && (IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2)) && HDCR().TPM == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif EL2Enabled() && UInt(PMSELR().SEL) != 31 && UInt(PMSELR().SEL) >= GetNumEventCountersAccessible() then
        if !IsFeatureImplemented(FEAT_FGT) then
            ConstrainUnpredictableProcedure(Unpredictable_PMUEVENTCOUNTER);
        elsif IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) then
            AArch32_TakeHypTrapException(0x03);
        else
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        end;
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TPM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_AArch32SystemAccessTrap(EL3, 0x03);
        end;
    else
        if IsFeatureImplemented(FEAT_PMUv3p9) && IsFeatureImplemented(FEAT_AA64EL1) && !ELUsingAArch32(EL2) && PMUSERENR_EL0().UEN == '1' && ((UInt(PMSELR().SEL) != 31 && (PMUACR_EL1()[UInt(PMSELR().SEL)] == '0' || PMUSERENR_EL0().ER == '1')) || (UInt(PMSELR().SEL) == 31 && (PMUACR_EL1().C == '0' || PMUSERENR_EL0().CR == '1'))) then
            return;
        elsif UInt(PMSELR().SEL) == 31 then
            PMCCFILTR() = R(t);
        else
            PMEVTYPER(UInt(PMSELR().SEL)) = R(t);
        end;
    end;
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T9 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T9 == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && MDCR_EL2().TPM == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HDCR().TPM == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif EL2Enabled() && UInt(PMSELR().SEL) != 31 && UInt(PMSELR().SEL) >= GetNumEventCountersAccessible() then
        if !IsFeatureImplemented(FEAT_FGT) then
            ConstrainUnpredictableProcedure(Unpredictable_PMUEVENTCOUNTER);
        elsif IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) then
            AArch32_TakeHypTrapException(0x03);
        else
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        end;
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TPM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_AArch32SystemAccessTrap(EL3, 0x03);
        end;
    else
        if UInt(PMSELR().SEL) == 31 then
            PMCCFILTR() = R(t);
        else
            PMEVTYPER(UInt(PMSELR().SEL)) = R(t);
        end;
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TPM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_AArch32SystemAccessTrap(EL3, 0x03);
        end;
    else
        if UInt(PMSELR().SEL) == 31 then
            PMCCFILTR() = R(t);
        else
            PMEVTYPER(UInt(PMSELR().SEL)) = R(t);
        end;
    end;
elsif PSTATE.EL == EL3 then
    if UInt(PMSELR().SEL) == 31 then
        PMCCFILTR() = R(t);
    else
        PMEVTYPER(UInt(PMSELR().SEL)) = R(t);
    end;
end;
```
