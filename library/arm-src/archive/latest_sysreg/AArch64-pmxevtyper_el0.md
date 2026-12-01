# PMXEVTYPER_EL0 — Performance Monitors Selected Event Type Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-pmxevtyper_el0.html)

When [PMSELR_EL0](AArch64-pmselr_el0.md).SEL selects an event counter, this accesses a [PMEVTYPER\<n\>_EL0](AArch64-pmevtypern_el0.md) register. When [PMSELR_EL0](AArch64-pmselr_el0.md).SEL selects the cycle counter, this accesses [PMCCFILTR_EL0](AArch64-pmccfiltr_el0.md).

### Configuration

AArch64 System register PMXEVTYPER_EL0 bits [31:0] are architecturally mapped to AArch32 System register [PMXEVTYPER[31:0]](AArch32-pmxevtyper.md).

This register is present only when FEAT_PMUv3 is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to PMXEVTYPER_EL0 are **UNDEFINED**.

### Attributes

PMXEVTYPER_EL0 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:0]` | EVTYPERn |

#### EVTYPERn, bits [63:0]

When [PMSELR_EL0](AArch64-pmselr_el0.md).SEL == 31, this register accesses [PMCCFILTR_EL0](AArch64-pmccfiltr_el0.md).

Otherwise, this register accesses [PMEVTYPER\<n\>_EL0](AArch64-pmevtypern_el0.md) where n is the value in [PMSELR_EL0](AArch64-pmselr_el0.md).SEL.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

If FEAT_FGT is implemented, and [PMSELR_EL0](AArch64-pmselr_el0.md).SEL is not 31 and is greater than or equal to the number of accessible event counters, then the behavior of permitted reads and writes of [PMXEVTYPER_EL0](AArch64-pmxevtyper_el0.md) is as follows:

- If [PMSELR_EL0](AArch64-pmselr_el0.md).SEL is greater than or equal to the Effective value of [PMCCR](pmu.pmccr.md).EPMN, the access is **UNDEFINED**.
- Otherwise, the access is trapped to EL2.

If FEAT_FGT is not implemented, and [PMSELR_EL0](AArch64-pmselr_el0.md).SEL is not 31 and is greater than or equal to the number of accessible event counters, then reads and writes of PMXEVTYPER_EL0 are **CONSTRAINED UNPREDICTABLE**, and the following behaviors are permitted:

- Accesses to the register are **UNDEFINED**.
- Accesses to the register behave as RAZ/WI.
- Accesses to the register execute as a `NOP`.
- Accesses to the register behave as if [PMSELR_EL0](AArch64-pmselr_el0.md).SEL has an **UNKNOWN** value less than the number of event counters accessible at the current Exception level and Security state.
- Accesses to the register behave as if [PMSELR_EL0](AArch64-pmselr_el0.md).SEL is 31.
- If EL2 is implemented and enabled in the current Security state, [PMSELR_EL0](AArch64-pmselr_el0.md) is less than the number of implemented event counters, accesses from EL1 or permitted accesses from EL0 are trapped to EL2.

Permitted reads and writes of PMXEVTYPER_EL0 are RAZ/WI if all of the following are true:

- FEAT_PMUv3p9 is implemented.
- EL0 is the current Exception level.
- [PMUSERENR_EL0](AArch64-pmuserenr_el0.md).UEN is 1.
- Any of the following are true:
  - [PMSELR_EL0](AArch64-pmselr_el0.md).SEL is not 31 and [PMUACR_EL1](AArch64-pmuacr_el1.md).P<UInt([PMSELR_EL0](AArch64-pmselr_el0.md).SEL)> is 0.
  - [PMSELR_EL0](AArch64-pmselr_el0.md).SEL is 31 and [PMUACR_EL1](AArch64-pmuacr_el1.md).C is 0.

Permitted writes of PMXEVTYPER_EL0 are ignored if all of the following are true:

- FEAT_PMUv3p9 is implemented.
- EL0 is the current Exception level.
- [PMUSERENR_EL0](AArch64-pmuserenr_el0.md).UEN is 1.
- Any of the following are true:
  - [PMSELR_EL0](AArch64-pmselr_el0.md).SEL is not 31 and [PMUSERENR_EL0](AArch64-pmuserenr_el0.md).ER is 1.
  - [PMSELR_EL0](AArch64-pmselr_el0.md).SEL is 31 and [PMUSERENR_EL0](AArch64-pmuserenr_el0.md).CR is 1.

> In EL0, an access is permitted if it is enabled by [PMUSERENR_EL0](AArch64-pmuserenr_el0.md).{UEN,EN}.
>
> If EL2 is implemented and enabled in the current Security state, in EL1 and EL0, [MDCR_EL2](AArch64-mdcr_el2.md).HPMN identifies the number of accessible event counters.
>
> Otherwise, the number of accessible event counters is determined by the Effective value of [PMCCR](pmu.pmccr.md).EPMN. For more information, see [MDCR_EL2](AArch64-mdcr_el2.md).HPMN and [PMCCR](pmu.pmccr.md).EPMN.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, PMXEVTYPER_EL0
```

Encoding: `(op0 = 0b11, op1 = 0b011, CRn = 0b1001, CRm = 0b1101, op2 = 0b001)`

```asl
if !(IsFeatureImplemented(FEAT_PMUv3) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif UInt(PMSELR_EL0().SEL) != 31 && UInt(PMSELR_EL0().SEL) >= GetNumEventCountersSelfHosted() then
    if IsFeatureImplemented(FEAT_FGT) then
        Undefined();
    else
        ConstrainUnpredictableProcedure(Unpredictable_PMUEVENTCOUNTER);
    end;
elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && MDCR_EL3().TPM == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    if PMUSERENR_EL0().EN == '0' && (!IsFeatureImplemented(FEAT_PMUv3p9) || PMUSERENR_EL0().UEN == '0') then
        AArch64_SystemAccessTraptoEL1orEL2(0x18);
    elsif EL2Enabled() && EffectivelyAtEL0NotInHost() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGRTR_EL2().PMEVTYPERn_EL0 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && MDCR_EL2().TPM == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && UInt(PMSELR_EL0().SEL) != 31 && UInt(PMSELR_EL0().SEL) >= GetNumEventCountersAccessible() then
        if !IsFeatureImplemented(FEAT_FGT) then
            ConstrainUnpredictableProcedure(Unpredictable_PMUEVENTCOUNTER);
        else
            AArch64_SystemAccessTrap(EL2, 0x18);
        end;
    elsif HaveEL(EL3) && MDCR_EL3().TPM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif IsFeatureImplemented(FEAT_PMUv3p9) && PMUSERENR_EL0().UEN == '1' && ((UInt(PMSELR_EL0().SEL) != 31 && PMUACR_EL1()[UInt(PMSELR_EL0().SEL)] == '0') || (UInt(PMSELR_EL0().SEL) == 31 && PMUACR_EL1().C == '0')) then
        X{64}(t) = Zeros{64};
    elsif UInt(PMSELR_EL0().SEL) == 31 then
        X{64}(t) = PMCCFILTR_EL0();
    else
        X{64}(t) = PMEVTYPER_EL0(UInt(PMSELR_EL0().SEL));
    end;
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGRTR_EL2().PMEVTYPERn_EL0 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && MDCR_EL2().TPM == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && UInt(PMSELR_EL0().SEL) != 31 && UInt(PMSELR_EL0().SEL) >= GetNumEventCountersAccessible() then
        if !IsFeatureImplemented(FEAT_FGT) then
            ConstrainUnpredictableProcedure(Unpredictable_PMUEVENTCOUNTER);
        else
            AArch64_SystemAccessTrap(EL2, 0x18);
        end;
    elsif HaveEL(EL3) && MDCR_EL3().TPM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif UInt(PMSELR_EL0().SEL) == 31 then
        X{64}(t) = PMCCFILTR_EL0();
    else
        X{64}(t) = PMEVTYPER_EL0(UInt(PMSELR_EL0().SEL));
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && MDCR_EL3().TPM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif UInt(PMSELR_EL0().SEL) == 31 then
        X{64}(t) = PMCCFILTR_EL0();
    else
        X{64}(t) = PMEVTYPER_EL0(UInt(PMSELR_EL0().SEL));
    end;
elsif PSTATE.EL == EL3 then
    if UInt(PMSELR_EL0().SEL) == 31 then
        X{64}(t) = PMCCFILTR_EL0();
    else
        X{64}(t) = PMEVTYPER_EL0(UInt(PMSELR_EL0().SEL));
    end;
end;
```

```asm
MSR PMXEVTYPER_EL0, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b011, CRn = 0b1001, CRm = 0b1101, op2 = 0b001)`

```asl
if !(IsFeatureImplemented(FEAT_PMUv3) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif UInt(PMSELR_EL0().SEL) != 31 && UInt(PMSELR_EL0().SEL) >= GetNumEventCountersSelfHosted() then
    if IsFeatureImplemented(FEAT_FGT) then
        Undefined();
    else
        ConstrainUnpredictableProcedure(Unpredictable_PMUEVENTCOUNTER);
    end;
elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && MDCR_EL3().TPM == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    if PMUSERENR_EL0().EN == '0' && (!IsFeatureImplemented(FEAT_PMUv3p9) || PMUSERENR_EL0().UEN == '0') then
        AArch64_SystemAccessTraptoEL1orEL2(0x18);
    elsif EL2Enabled() && EffectivelyAtEL0NotInHost() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGWTR_EL2().PMEVTYPERn_EL0 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && MDCR_EL2().TPM == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && UInt(PMSELR_EL0().SEL) != 31 && UInt(PMSELR_EL0().SEL) >= GetNumEventCountersAccessible() then
        if !IsFeatureImplemented(FEAT_FGT) then
            ConstrainUnpredictableProcedure(Unpredictable_PMUEVENTCOUNTER);
        else
            AArch64_SystemAccessTrap(EL2, 0x18);
        end;
    elsif HaveEL(EL3) && MDCR_EL3().TPM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif IsFeatureImplemented(FEAT_PMUv3p9) && PMUSERENR_EL0().UEN == '1' && ((UInt(PMSELR_EL0().SEL) != 31 && (PMUACR_EL1()[UInt(PMSELR_EL0().SEL)] == '0' || PMUSERENR_EL0().ER == '1')) || (UInt(PMSELR_EL0().SEL) == 31 && (PMUACR_EL1().C == '0' || PMUSERENR_EL0().CR == '1'))) then
        return;
    elsif UInt(PMSELR_EL0().SEL) == 31 then
        PMCCFILTR_EL0() = X{64}(t);
    else
        PMEVTYPER_EL0(UInt(PMSELR_EL0().SEL)) = X{64}(t);
    end;
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGWTR_EL2().PMEVTYPERn_EL0 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && MDCR_EL2().TPM == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && UInt(PMSELR_EL0().SEL) != 31 && UInt(PMSELR_EL0().SEL) >= GetNumEventCountersAccessible() then
        if !IsFeatureImplemented(FEAT_FGT) then
            ConstrainUnpredictableProcedure(Unpredictable_PMUEVENTCOUNTER);
        else
            AArch64_SystemAccessTrap(EL2, 0x18);
        end;
    elsif HaveEL(EL3) && MDCR_EL3().TPM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif UInt(PMSELR_EL0().SEL) == 31 then
        PMCCFILTR_EL0() = X{64}(t);
    else
        PMEVTYPER_EL0(UInt(PMSELR_EL0().SEL)) = X{64}(t);
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && MDCR_EL3().TPM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif UInt(PMSELR_EL0().SEL) == 31 then
        PMCCFILTR_EL0() = X{64}(t);
    else
        PMEVTYPER_EL0(UInt(PMSELR_EL0().SEL)) = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    if UInt(PMSELR_EL0().SEL) == 31 then
        PMCCFILTR_EL0() = X{64}(t);
    else
        PMEVTYPER_EL0(UInt(PMSELR_EL0().SEL)) = X{64}(t);
    end;
end;
```
