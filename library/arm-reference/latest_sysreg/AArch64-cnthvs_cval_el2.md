# CNTHVS_CVAL_EL2 — Counter-timer Secure Virtual Timer CompareValue Register (EL2)

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-cnthvs_cval_el2.html)

Holds the compare value for the Secure EL2 virtual timer.

### Configuration

AArch64 System register CNTHVS_CVAL_EL2 bits [63:0] are architecturally mapped to AArch32 System register [CNTHVS_CVAL[63:0]](AArch32-cnthvs_cval.md).

This register is present only when FEAT_SEL2 is implemented, FEAT_VHE is implemented, and FEAT_AA64 is implemented. Otherwise, direct accesses to CNTHVS_CVAL_EL2 are **UNDEFINED**.

If EL2 is not implemented, this register is **RES0** from EL3.

### Attributes

CNTHVS_CVAL_EL2 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:0]` | CompareValue |

#### CompareValue, bits [63:0]

Holds the Secure EL2 virtual timer CompareValue.

When [CNTHVS_CTL_EL2](AArch64-cnthvs_ctl_el2.md).ENABLE is 1, and TimerConditionMet is TRUE for the Secure EL2 virtual timer, the timer condition is met and all of the following are true:

- [CNTHVS_CTL_EL2](AArch64-cnthvs_ctl_el2.md).ISTATUS is set to 1.
- If [CNTHVS_CTL_EL2](AArch64-cnthvs_ctl_el2.md).IMASK is 0, an interrupt is generated.

TimerConditionMet is defined by 'Operation of the CompareValue views of the timers'.

The CompareValue view of the timer acts like a 64-bit upcounter timer.

When [CNTHVS_CTL_EL2](AArch64-cnthvs_ctl_el2.md).ENABLE is 0, the timer condition is not met, but [CNTVCT_EL0](AArch64-cntvct_el0.md) continues to count.

If the Generic counter is implemented at a size less than 64 bits, then this field is permitted to be implemented at the same width as the counter, and the upper bits are **RES0**.

The value of this field is treated as zero-extended in all counter calculations.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, CNTHVS_CVAL_EL2
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b1110, CRm = 0b0100, op2 = 0b010)`

```asl
if !(IsFeatureImplemented(FEAT_SEL2) && IsFeatureImplemented(FEAT_VHE) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if !IsCurrentSecurityState(SS_Secure) then
        Undefined();
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if !IsCurrentSecurityState(SS_Secure) then
        Undefined();
    else
        X{64}(t) = CNTHVS_CVAL_EL2();
    end;
elsif PSTATE.EL == EL3 then
    if SCR_EL3().EEL2 == '0' then
        Undefined();
    else
        X{64}(t) = CNTHVS_CVAL_EL2();
    end;
end;
```

```asm
MSR CNTHVS_CVAL_EL2, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b1110, CRm = 0b0100, op2 = 0b010)`

```asl
if !(IsFeatureImplemented(FEAT_SEL2) && IsFeatureImplemented(FEAT_VHE) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if !IsCurrentSecurityState(SS_Secure) then
        Undefined();
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if !IsCurrentSecurityState(SS_Secure) then
        Undefined();
    else
        CNTHVS_CVAL_EL2() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    if SCR_EL3().EEL2 == '0' then
        Undefined();
    else
        CNTHVS_CVAL_EL2() = X{64}(t);
    end;
end;
```

```asm
MRS <Xt>, CNTV_CVAL_EL0
```

Encoding: `(op0 = 0b11, op1 = 0b011, CRn = 0b1110, CRm = 0b0011, op2 = 0b010)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif EffectivelyAtEL0NotInHost() then
    if CNTKCTL_EL1().EL0VTEN == '0' then
        AArch64_SystemAccessTraptoEL1orEL2(0x18);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_ECV) && CNTHCTL_EL2().EL1TVT == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        X{64}(t) = CNTV_CVAL_EL0();
    end;
elsif EffectivelyAtEL0InHost() then
    if CNTHCTL_EL2().EL0VTEN == '0' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif IsCurrentSecurityState(SS_Secure) then
        X{64}(t) = CNTHVS_CVAL_EL2();
    else
        X{64}(t) = CNTHV_CVAL_EL2();
    end;
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_ECV) && CNTHCTL_EL2().EL1TVT == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EffectiveHCR_EL2_NVx() IN {'111'} then
        X{64}(t) = NVMem(0x168);
    else
        X{64}(t) = CNTV_CVAL_EL0();
    end;
elsif PSTATE.EL == EL2 then
    if ELIsInHost(EL2) && IsCurrentSecurityState(SS_Secure) && IsFeatureImplemented(FEAT_SEL2) then
        X{64}(t) = CNTHVS_CVAL_EL2();
    elsif ELIsInHost(EL2) && !IsCurrentSecurityState(SS_Secure) then
        X{64}(t) = CNTHV_CVAL_EL2();
    else
        X{64}(t) = CNTV_CVAL_EL0();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = CNTV_CVAL_EL0();
end;
```

```asm
MSR CNTV_CVAL_EL0, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b011, CRn = 0b1110, CRm = 0b0011, op2 = 0b010)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif EffectivelyAtEL0NotInHost() then
    if CNTKCTL_EL1().EL0VTEN == '0' then
        AArch64_SystemAccessTraptoEL1orEL2(0x18);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_ECV) && CNTHCTL_EL2().EL1TVT == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        CNTV_CVAL_EL0() = X{64}(t);
    end;
elsif EffectivelyAtEL0InHost() then
    if CNTHCTL_EL2().EL0VTEN == '0' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif IsCurrentSecurityState(SS_Secure) then
        CNTHVS_CVAL_EL2() = X{64}(t);
    else
        CNTHV_CVAL_EL2() = X{64}(t);
    end;
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_ECV) && CNTHCTL_EL2().EL1TVT == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EffectiveHCR_EL2_NVx() IN {'111'} then
        NVMem(0x168) = X{64}(t);
    else
        CNTV_CVAL_EL0() = X{64}(t);
    end;
elsif PSTATE.EL == EL2 then
    if ELIsInHost(EL2) && IsCurrentSecurityState(SS_Secure) && IsFeatureImplemented(FEAT_SEL2) then
        CNTHVS_CVAL_EL2() = X{64}(t);
    elsif ELIsInHost(EL2) && !IsCurrentSecurityState(SS_Secure) then
        CNTHV_CVAL_EL2() = X{64}(t);
    else
        CNTV_CVAL_EL0() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    CNTV_CVAL_EL0() = X{64}(t);
end;
```
