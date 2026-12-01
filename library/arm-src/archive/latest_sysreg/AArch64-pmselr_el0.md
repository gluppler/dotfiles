# PMSELR_EL0 — Performance Monitors Event Counter Selection Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-pmselr_el0.html)

Selects the current event counter [PMEVCNTR\<n\>_EL0](AArch64-pmevcntrn_el0.md) or the cycle counter [PMCCNTR_EL0](AArch64-pmccntr_el0.md).

Used in conjunction with [PMXEVTYPER_EL0](AArch64-pmxevtyper_el0.md) to determine the event that increments a selected counter, and the modes and states in which the selected counter increments.

Used in conjunction with [PMXEVCNTR_EL0](AArch64-pmxevcntr_el0.md) to determine the value of a selected counter.

### Configuration

AArch64 System register PMSELR_EL0 bits [31:0] are architecturally mapped to AArch32 System register [PMSELR[31:0]](AArch32-pmselr.md).

This register is present only when FEAT_PMUv3 is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to PMSELR_EL0 are **UNDEFINED**.

### Attributes

PMSELR_EL0 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:5]` | RES0 |
| `[4:0]` | SEL |

#### Bits [63:5]

Reserved, **RES0**.

#### SEL, bits [4:0]

Event counter select. Selects the counter accessed by subsequent accesses to [PMXEVTYPER_EL0](AArch64-pmxevtyper_el0.md) and [PMXEVCNTR_EL0](AArch64-pmxevcntr_el0.md).

| SEL | Meaning |
| --- | --- |
| 0b00000..0b11110 | Select event counter [PMEVCNTR\<n\>_EL0](AArch64-pmevcntrn_el0.md), where n is the value of this field:<br>• `MRS` and `MSR` of [PMXEVTYPER_EL0](AArch64-pmxevtyper_el0.md) access [PMEVTYPER\<n\>_EL0](AArch64-pmevtypern_el0.md).<br>• `MRS` and `MSR` of [PMXEVCNTR_EL0](AArch64-pmxevcntr_el0.md) access [PMEVCNTR\<n\>_EL0](AArch64-pmevcntrn_el0.md). |
| 0b11111 | Select the cycle counter, [PMCCNTR_EL0](AArch64-pmccntr_el0.md):<br>• `MRS` and `MSR` of [PMXEVTYPER_EL0](AArch64-pmxevtyper_el0.md) access [PMCCFILTR_EL0](AArch64-pmccfiltr_el0.md).<br>• `MRS` and `MSR` of [PMXEVCNTR_EL0](AArch64-pmxevcntr_el0.md) are **CONSTRAINED UNPREDICTABLE**. For more information, see [PMXEVCNTR_EL0](AArch64-pmxevcntr_el0.md). |

If FEAT_FGT is not implemented and this field is set to a value greater than or equal to the number of implemented counters, but not equal to 31, then direct reads of this field return an **UNKNOWN** value.

For more information about the results of accesses to the event counters, including when PMSELR_EL0.SEL is set to the index of an unimplemented or inaccessible event counter, see [PMXEVTYPER_EL0](AArch64-pmxevtyper_el0.md) and [PMXEVCNTR_EL0](AArch64-pmxevcntr_el0.md).

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, PMSELR_EL0
```

Encoding: `(op0 = 0b11, op1 = 0b011, CRn = 0b1001, CRm = 0b1100, op2 = 0b101)`

```asl
if !(IsFeatureImplemented(FEAT_PMUv3) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && MDCR_EL3().TPM == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    if (IsFeatureImplemented(FEAT_PMUv3p9) && PMUSERENR_EL0().[UEN,ER,EN] == '000') || (!IsFeatureImplemented(FEAT_PMUv3p9) && PMUSERENR_EL0().[ER,EN] == '00') then
        AArch64_SystemAccessTraptoEL1orEL2(0x18);
    elsif EL2Enabled() && EffectivelyAtEL0NotInHost() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGRTR_EL2().PMSELR_EL0 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && MDCR_EL2().TPM == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && MDCR_EL3().TPM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = PMSELR_EL0();
    end;
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGRTR_EL2().PMSELR_EL0 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && MDCR_EL2().TPM == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && MDCR_EL3().TPM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = PMSELR_EL0();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && MDCR_EL3().TPM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = PMSELR_EL0();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = PMSELR_EL0();
end;
```

```asm
MSR PMSELR_EL0, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b011, CRn = 0b1001, CRm = 0b1100, op2 = 0b101)`

```asl
if !(IsFeatureImplemented(FEAT_PMUv3) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && MDCR_EL3().TPM == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    if (IsFeatureImplemented(FEAT_PMUv3p9) && PMUSERENR_EL0().[UEN,ER,EN] == '000') || (!IsFeatureImplemented(FEAT_PMUv3p9) && PMUSERENR_EL0().[ER,EN] == '00') then
        AArch64_SystemAccessTraptoEL1orEL2(0x18);
    elsif EL2Enabled() && EffectivelyAtEL0NotInHost() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGWTR_EL2().PMSELR_EL0 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && MDCR_EL2().TPM == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && MDCR_EL3().TPM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        PMSELR_EL0() = X{64}(t);
    end;
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGWTR_EL2().PMSELR_EL0 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && MDCR_EL2().TPM == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && MDCR_EL3().TPM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        PMSELR_EL0() = X{64}(t);
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && MDCR_EL3().TPM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        PMSELR_EL0() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    PMSELR_EL0() = X{64}(t);
end;
```
