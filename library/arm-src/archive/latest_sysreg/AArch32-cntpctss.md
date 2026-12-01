# CNTPCTSS — Counter-timer Self-Synchronized Physical Count register

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-cntpctss.html)

Holds the 64-bit physical count value.

### Configuration

AArch32 System register CNTPCTSS bits [63:0] are architecturally mapped to AArch64 System register [CNTPCTSS_EL0[63:0]](AArch64-cntpctss_el0.md).

This register is present only when FEAT_AA32 is implemented and FEAT_ECV is implemented. Otherwise, direct accesses to CNTPCTSS are **UNDEFINED**.

All reads to the CNTPCTSS occur in program order relative to reads to [CNTPCT](AArch32-cntpct.md) or CNTPCTSS.

This register is a view of the [CNTPCT](AArch32-cntpct.md) register for which reads appear to occur in program order relative to other instructions, without the need for any explicit synchronization. Reads of this register return a value consistent with the counter not being read until the read instruction is known to be non-speculative.

### Attributes

CNTPCTSS is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:0]` | SSPhysicalCount |

#### SSPhysicalCount, bits [63:0]

Self-Synchronized Physical count value.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <Rt2>, <CRm>
```

Encoding: `(coproc = 0b1111, CRm = 0b1110, opc1 = 0b1000)`

```asl
if !(IsFeatureImplemented(FEAT_AA32) && IsFeatureImplemented(FEAT_ECV)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    if IsFeatureImplemented(FEAT_AA64EL1) && !ELUsingAArch32(EL1) && EffectivelyAtEL0NotInHost() && CNTKCTL_EL1().EL0PCTEN == '0' then
        AArch64_AArch32SystemAccessTraptoEL1orEL2(0x04);
    elsif IsFeatureImplemented(FEAT_AA32EL1) && ELUsingAArch32(EL1) && CNTKCTL().PL0PCTEN == '0' then
        if EL2Enabled() && (IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2)) && HCR_EL2().TGE == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x04);
        elsif EL2Enabled() && (IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2)) && HCR().TGE == '1' then
            AArch32_TakeHypTrapException(0x00);
        else
            Undefined();
        end;
    elsif EL2Enabled() && (IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2)) && !ELIsInHost(EL2) && CNTHCTL_EL2().E2H0.EL1PCTEN == '0' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x04);
    elsif ELIsInHost(EL2) && (IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2)) && EffectiveTGEforEL0Traps() == '0' && CNTHCTL_EL2().E2H1.EL1PCTEN == '0' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x04);
    elsif EffectivelyAtEL0InHost() && (IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2)) && CNTHCTL_EL2().EL0PCTEN == '0' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x04);
    elsif EL2Enabled() && (IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2)) && CNTHCTL().PL1PCTEN == '0' then
        AArch32_TakeHypTrapException(0x04);
    else
        if IsFeatureImplemented(FEAT_ECV_POFF) && EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && (!HaveEL(EL3) || SCR_EL3().ECVEn == '1') && CNTHCTL_EL2().ECV == '1' && EffectivelyAtEL0NotInHost() then
            R(t, t2) = PhysicalCountInt() - CNTPOFF_EL2();
        else
            R(t, t2) = PhysicalCountInt();
        end;
    end;
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && !ELIsInHost(EL2) && CNTHCTL_EL2().E2H0.EL1PCTEN == '0' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x04);
    elsif ELIsInHost(EL2) && CNTHCTL_EL2().E2H1.EL1PCTEN == '0' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x04);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && CNTHCTL().PL1PCTEN == '0' then
        AArch32_TakeHypTrapException(0x04);
    else
        if IsFeatureImplemented(FEAT_ECV_POFF) && EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && (!HaveEL(EL3) || SCR_EL3().ECVEn == '1') && CNTHCTL_EL2().ECV == '1' then
            R(t, t2) = PhysicalCountInt() - CNTPOFF_EL2();
        else
            R(t, t2) = PhysicalCountInt();
        end;
    end;
elsif PSTATE.EL == EL2 then
    R(t, t2) = PhysicalCountInt();
elsif PSTATE.EL == EL3 then
    R(t, t2) = PhysicalCountInt();
end;
```
