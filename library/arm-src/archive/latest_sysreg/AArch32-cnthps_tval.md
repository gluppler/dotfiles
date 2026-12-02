# CNTHPS_TVAL — Counter-timer Secure Physical Timer TimerValue Register (EL2)

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-cnthps_tval.html)

Provides AArch32 access from EL0 to the timer value for the Secure EL2 physical timer.

### Configuration

This register is banked between CNTHPS_TVAL and CNTHPS_TVAL_S and CNTHPS_TVAL_NS.

AArch32 System register CNTHPS_TVAL bits [31:0] are architecturally mapped to AArch64 System register [CNTHPS_TVAL_EL2[31:0]](AArch64-cnthps_tval_el2.md).

This register is present only when FEAT_AA32 is implemented and FEAT_SEL2 is implemented. Otherwise, direct accesses to CNTHPS_TVAL are **UNDEFINED**.

### Attributes

CNTHPS_TVAL is a 32-bit register.

This register has the following instances:

- CNTHPS_TVAL, when EL3 is not implemented or FEAT_AA64 is implemented.
- CNTHPS_TVAL_S, when FEAT_AA32EL3 is implemented.
- CNTHPS_TVAL_NS, when FEAT_AA32EL3 is implemented.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:0]` | TimerValue |

#### TimerValue, bits [31:0]

The TimerValue view of the EL2 physical timer.

On a read of this register:

- If [CNTHPS_CTL](AArch32-cnthps_ctl.md).ENABLE is 0, the value returned is **UNKNOWN**.
- If [CNTHPS_CTL](AArch32-cnthps_ctl.md).ENABLE is 1, the value returned is ([CNTHPS_CVAL](AArch32-cnthps_cval.md) - [CNTPCT](AArch32-cntpct.md)).

On a write of this register, [CNTHPS_CVAL](AArch32-cnthps_cval.md) is set to ([CNTPCT](AArch32-cntpct.md) + TimerValue), where TimerValue is treated as a signed 32-bit integer.

When [CNTHPS_CTL](AArch32-cnthps_ctl.md).ENABLE is 1, the timer condition is met when ([CNTPCT](AArch32-cntpct.md) - [CNTHPS_CVAL](AArch32-cnthps_cval.md)) is greater than or equal to zero. This means that TimerValue acts like a 32-bit downcounter timer. When the timer condition is met:

- [CNTHPS_CTL](AArch32-cnthps_ctl.md).ISTATUS is set to 1.
- If [CNTHPS_CTL](AArch32-cnthps_ctl.md).IMASK is 0, an interrupt is generated.

When [CNTHPS_CTL](AArch32-cnthps_ctl.md).ENABLE is 0, the TimerValue cannot be read but continues to decrement. When the timer is enabled, the TimerValue represents the elapsed time whether that time was spent enabled or disabled.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

This register is accessed using the encoding for [CNTP_TVAL](AArch32-cntp_tval.md).

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b000, CRn = 0b1110, CRm = 0b0010, opc2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_AA32) then
    Undefined();
elsif PSTATE.EL == EL0 then
    if IsFeatureImplemented(FEAT_AA64EL1) && !ELUsingAArch32(EL1) && EffectivelyAtEL0NotInHost() && CNTKCTL_EL1().EL0PTEN == '0' then
        AArch64_AArch32SystemAccessTraptoEL1orEL2(0x03);
    elsif IsFeatureImplemented(FEAT_AA32EL1) && ELUsingAArch32(EL1) && CNTKCTL().PL0PTEN == '0' then
        if EL2Enabled() && (IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2)) && HCR_EL2().TGE == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && (IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2)) && HCR().TGE == '1' then
            AArch32_TakeHypTrapException(0x00);
        else
            Undefined();
        end;
    elsif EL2Enabled() && (IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2)) && !ELIsInHost(EL2) && CNTHCTL_EL2().EL1PCEN == '0' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif ELIsInHost(EL2) && (IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2)) && EffectiveTGEforEL0Traps() == '0' && CNTHCTL_EL2().EL1PTEN == '0' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EffectivelyAtEL0InHost() && (IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2)) && CNTHCTL_EL2().EL0PTEN == '0' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && (IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2)) && CNTHCTL().PL1PCEN == '0' then
        AArch32_TakeHypTrapException(0x03);
    elsif EffectivelyAtEL0InHost() && IsCurrentSecurityState(SS_Secure) && IsFeatureImplemented(FEAT_SEL2) then
        if CNTHPS_CTL_EL2().ENABLE == '0' then
            R(t) = ARBITRARY:bits(32);
        else
            R(t) = (CNTHPS_CVAL_EL2() - PhysicalCountInt())[31:0];
        end;
    elsif EffectivelyAtEL0InHost() && !IsCurrentSecurityState(SS_Secure) then
        if CNTHP_CTL_EL2().ENABLE == '0' then
            R(t) = ARBITRARY:bits(32);
        else
            R(t) = (CNTHP_CVAL_EL2() - PhysicalCountInt())[31:0];
        end;
    elsif IsFeatureImplemented(FEAT_ECV_POFF) && EL2Enabled() && (IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2)) && (!HaveEL(EL3) || SCR_EL3().ECVEn == '1') && CNTHCTL_EL2().ECV == '1' && EffectivelyAtEL0NotInHost() then
        if CNTP_CTL().ENABLE == '0' then
            R(t) = ARBITRARY:bits(32);
        else
            R(t) = (CNTP_CVAL() - (PhysicalCountInt() - CNTPOFF_EL2()))[31:0];
        end;
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) then
        if SCR().NS == '1' then
            if CNTP_CTL_NS().ENABLE == '0' then
                R(t) = ARBITRARY:bits(32);
            else
                R(t) = (CNTP_CVAL_NS() - PhysicalCountInt())[31:0];
            end;
        else
            if CNTP_CTL_S().ENABLE == '0' then
                R(t) = ARBITRARY:bits(32);
            else
                R(t) = (CNTP_CVAL_S() - PhysicalCountInt())[31:0];
            end;
        end;
    else
        if CNTP_CTL().ENABLE == '0' then
            R(t) = ARBITRARY:bits(32);
        else
            R(t) = (CNTP_CVAL() - PhysicalCountInt())[31:0];
        end;
    end;
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && !ELIsInHost(EL2) && CNTHCTL_EL2().EL1PCEN == '0' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif ELIsInHost(EL2) && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && CNTHCTL_EL2().EL1PTEN == '0' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && CNTHCTL().PL1PCEN == '0' then
        AArch32_TakeHypTrapException(0x03);
    elsif IsFeatureImplemented(FEAT_ECV_POFF) && EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && (!HaveEL(EL3) || SCR_EL3().ECVEn == '1') && CNTHCTL_EL2().ECV == '1' then
        if CNTP_CTL().ENABLE == '0' then
            R(t) = ARBITRARY:bits(32);
        else
            R(t) = (CNTP_CVAL() - (PhysicalCountInt() - CNTPOFF_EL2()))[31:0];
        end;
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) then
        if CNTP_CTL_NS().ENABLE == '0' then
            R(t) = ARBITRARY:bits(32);
        else
            R(t) = (CNTP_CVAL_NS() - PhysicalCountInt())[31:0];
        end;
    else
        if CNTP_CTL().ENABLE == '0' then
            R(t) = ARBITRARY:bits(32);
        else
            R(t) = (CNTP_CVAL() - PhysicalCountInt())[31:0];
        end;
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) then
        if CNTP_CTL_NS().ENABLE == '0' then
            R(t) = ARBITRARY:bits(32);
        else
            R(t) = (CNTP_CVAL_NS() - PhysicalCountInt())[31:0];
        end;
    else
        if CNTP_CTL().ENABLE == '0' then
            R(t) = ARBITRARY:bits(32);
        else
            R(t) = (CNTP_CVAL() - PhysicalCountInt())[31:0];
        end;
    end;
elsif PSTATE.EL == EL3 then
    if SCR().NS == '0' then
        if CNTP_CTL_S().ENABLE == '0' then
            R(t) = ARBITRARY:bits(32);
        else
            R(t) = (CNTP_CVAL_S() - PhysicalCountInt())[31:0];
        end;
    else
        if CNTP_CTL_NS().ENABLE == '0' then
            R(t) = ARBITRARY:bits(32);
        else
            R(t) = (CNTP_CVAL_NS() - PhysicalCountInt())[31:0];
        end;
    end;
end;
```

```asm
MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b000, CRn = 0b1110, CRm = 0b0010, opc2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_AA32) then
    Undefined();
elsif PSTATE.EL == EL0 then
    if IsFeatureImplemented(FEAT_AA64EL1) && !ELUsingAArch32(EL1) && EffectivelyAtEL0NotInHost() && CNTKCTL_EL1().EL0PTEN == '0' then
        AArch64_AArch32SystemAccessTraptoEL1orEL2(0x03);
    elsif IsFeatureImplemented(FEAT_AA32EL1) && ELUsingAArch32(EL1) && CNTKCTL().PL0PTEN == '0' then
        if EL2Enabled() && (IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2)) && HCR_EL2().TGE == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && (IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2)) && HCR().TGE == '1' then
            AArch32_TakeHypTrapException(0x00);
        else
            Undefined();
        end;
    elsif EL2Enabled() && (IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2)) && !ELIsInHost(EL2) && CNTHCTL_EL2().EL1PCEN == '0' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif ELIsInHost(EL2) && (IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2)) && EffectiveTGEforEL0Traps() == '0' && CNTHCTL_EL2().EL1PTEN == '0' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EffectivelyAtEL0InHost() && (IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2)) && CNTHCTL_EL2().EL0PTEN == '0' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && (IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2)) && CNTHCTL().PL1PCEN == '0' then
        AArch32_TakeHypTrapException(0x03);
    elsif EffectivelyAtEL0InHost() && IsCurrentSecurityState(SS_Secure) && IsFeatureImplemented(FEAT_SEL2) then
        CNTHPS_CVAL_EL2() = SignExtend{64}(R(t)) + PhysicalCountInt();
    elsif EffectivelyAtEL0InHost() && !IsCurrentSecurityState(SS_Secure) then
        CNTHP_CVAL_EL2() = SignExtend{64}(R(t)) + PhysicalCountInt();
    elsif IsFeatureImplemented(FEAT_ECV_POFF) && EL2Enabled() && (IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2)) && (!HaveEL(EL3) || SCR_EL3().ECVEn == '1') && CNTHCTL_EL2().ECV == '1' && EffectivelyAtEL0NotInHost() then
        CNTP_CVAL() = (SignExtend{64}(R(t)) + PhysicalCountInt()) - CNTPOFF_EL2();
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) then
        if SCR().NS == '1' then
            CNTP_CVAL_NS() = SignExtend{64}(R(t)) + PhysicalCountInt();
        else
            CNTP_CVAL_S() = SignExtend{64}(R(t)) + PhysicalCountInt();
        end;
    else
        CNTP_CVAL() = SignExtend{64}(R(t)) + PhysicalCountInt();
    end;
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && !ELIsInHost(EL2) && CNTHCTL_EL2().EL1PCEN == '0' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif ELIsInHost(EL2) && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && CNTHCTL_EL2().EL1PTEN == '0' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && CNTHCTL().PL1PCEN == '0' then
        AArch32_TakeHypTrapException(0x03);
    elsif IsFeatureImplemented(FEAT_ECV_POFF) && EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && (!HaveEL(EL3) || SCR_EL3().ECVEn == '1') && CNTHCTL_EL2().ECV == '1' then
        CNTP_CVAL() = (SignExtend{64}(R(t)) + PhysicalCountInt()) - CNTPOFF_EL2();
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) then
        CNTP_CVAL_NS() = SignExtend{64}(R(t)) + PhysicalCountInt();
    else
        CNTP_CVAL() = SignExtend{64}(R(t)) + PhysicalCountInt();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) then
        CNTP_CVAL_NS() = SignExtend{64}(R(t)) + PhysicalCountInt();
    else
        CNTP_CVAL() = SignExtend{64}(R(t)) + PhysicalCountInt();
    end;
elsif PSTATE.EL == EL3 then
    if SCR().NS == '0' then
        CNTP_CVAL_S() = SignExtend{64}(R(t)) + PhysicalCountInt();
    else
        CNTP_CVAL_NS() = SignExtend{64}(R(t)) + PhysicalCountInt();
    end;
end;
```
