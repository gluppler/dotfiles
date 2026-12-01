# CNTV_CTL_EL0 — Counter-timer Virtual Timer Control Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-cntv_ctl_el0.html)

Control register for the virtual timer.

### Configuration

AArch64 System register CNTV_CTL_EL0 bits [31:0] are architecturally mapped to AArch32 System register [CNTV_CTL[31:0]](AArch32-cntv_ctl.md).

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to CNTV_CTL_EL0 are **UNDEFINED**.

### Attributes

CNTV_CTL_EL0 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:3]` | RES0 |
| `[2]` | ISTATUS |
| `[1]` | IMASK |
| `[0]` | ENABLE |

#### Bits [63:3]

Reserved, **RES0**.

#### ISTATUS, bit [2]

The status of the timer. This bit indicates whether the timer condition is met:

| ISTATUS | Meaning |
| --- | --- |
| 0b0 | Timer condition is not met. |
| 0b1 | Timer condition is met. |

When the value of the ENABLE bit is 1, ISTATUS indicates whether the timer condition is met. ISTATUS takes no account of the value of the IMASK bit. If the value of ISTATUS is 1 and the value of IMASK is 0 then the timer interrupt is asserted.

When the value of the ENABLE bit is 0, the ISTATUS field is **UNKNOWN**.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Access to this field is **RO**.

#### IMASK, bit [1]

Timer interrupt mask bit. Permitted values are:

| IMASK | Meaning |
| --- | --- |
| 0b0 | Timer interrupt is not masked by the IMASK bit. |
| 0b1 | Timer interrupt is masked by the IMASK bit. |

For more information, see the description of the ISTATUS bit.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### ENABLE, bit [0]

Enables the timer. Permitted values are:

| ENABLE | Meaning |
| --- | --- |
| 0b0 | Timer disabled. |
| 0b1 | Timer enabled. |

Setting this bit to 0 disables the timer output signal, but the timer value accessible from [CNTV_TVAL_EL0](AArch64-cntv_tval_el0.md) continues to count down.

> Disabling the output signal might be a power-saving option.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

When the Effective value of [HCR_EL2](AArch64-hcr_el2.md).E2H is 1, without explicit synchronization, accesses from EL3 using the accessor name CNTV_CTL_EL0 or CNTV_CTL_EL02 are not guaranteed to be ordered with respect to accesses using the other accessor name.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, CNTV_CTL_EL0
```

Encoding: `(op0 = 0b11, op1 = 0b011, CRn = 0b1110, CRm = 0b0011, op2 = 0b001)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif EffectivelyAtEL0NotInHost() then
    if CNTKCTL_EL1().EL0VTEN == '0' then
        AArch64_SystemAccessTraptoEL1orEL2(0x18);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_ECV) && CNTHCTL_EL2().EL1TVT == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        X{64}(t) = CNTV_CTL_EL0();
    end;
elsif EffectivelyAtEL0InHost() then
    if CNTHCTL_EL2().EL0VTEN == '0' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif IsCurrentSecurityState(SS_Secure) then
        X{64}(t) = CNTHVS_CTL_EL2();
    else
        X{64}(t) = CNTHV_CTL_EL2();
    end;
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_ECV) && CNTHCTL_EL2().EL1TVT == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EffectiveHCR_EL2_NVx() IN {'111'} then
        X{64}(t) = NVMem(0x170);
    else
        X{64}(t) = CNTV_CTL_EL0();
    end;
elsif PSTATE.EL == EL2 then
    if ELIsInHost(EL2) && IsCurrentSecurityState(SS_Secure) && IsFeatureImplemented(FEAT_SEL2) then
        X{64}(t) = CNTHVS_CTL_EL2();
    elsif ELIsInHost(EL2) && !IsCurrentSecurityState(SS_Secure) then
        X{64}(t) = CNTHV_CTL_EL2();
    else
        X{64}(t) = CNTV_CTL_EL0();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = CNTV_CTL_EL0();
end;
```

```asm
MSR CNTV_CTL_EL0, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b011, CRn = 0b1110, CRm = 0b0011, op2 = 0b001)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif EffectivelyAtEL0NotInHost() then
    if CNTKCTL_EL1().EL0VTEN == '0' then
        AArch64_SystemAccessTraptoEL1orEL2(0x18);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_ECV) && CNTHCTL_EL2().EL1TVT == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        CNTV_CTL_EL0() = X{64}(t);
    end;
elsif EffectivelyAtEL0InHost() then
    if CNTHCTL_EL2().EL0VTEN == '0' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif IsCurrentSecurityState(SS_Secure) then
        CNTHVS_CTL_EL2() = X{64}(t);
    else
        CNTHV_CTL_EL2() = X{64}(t);
    end;
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_ECV) && CNTHCTL_EL2().EL1TVT == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EffectiveHCR_EL2_NVx() IN {'111'} then
        NVMem(0x170) = X{64}(t);
    else
        CNTV_CTL_EL0() = X{64}(t);
    end;
elsif PSTATE.EL == EL2 then
    if ELIsInHost(EL2) && IsCurrentSecurityState(SS_Secure) && IsFeatureImplemented(FEAT_SEL2) then
        CNTHVS_CTL_EL2() = X{64}(t);
    elsif ELIsInHost(EL2) && !IsCurrentSecurityState(SS_Secure) then
        CNTHV_CTL_EL2() = X{64}(t);
    else
        CNTV_CTL_EL0() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    CNTV_CTL_EL0() = X{64}(t);
end;
```

#### When FEAT_VHE is implemented

```asm
MRS <Xt>, CNTV_CTL_EL02
```

Encoding: `(op0 = 0b11, op1 = 0b101, CRn = 0b1110, CRm = 0b0011, op2 = 0b001)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() == '101' then
        if EL2Enabled() && !ELIsInHost(EL0) && CNTHCTL_EL2().EL1NVVCT == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            X{64}(t) = NVMem(0x170);
        end;
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if ELIsInHost(EL2) then
        X{64}(t) = CNTV_CTL_EL0();
    else
        Undefined();
    end;
elsif PSTATE.EL == EL3 then
    if ELIsInHost(EL2) then
        X{64}(t) = CNTV_CTL_EL0();
    else
        Undefined();
    end;
end;
```

#### When FEAT_VHE is implemented

```asm
MSR CNTV_CTL_EL02, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b101, CRn = 0b1110, CRm = 0b0011, op2 = 0b001)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() == '101' then
        if EL2Enabled() && !ELIsInHost(EL0) && CNTHCTL_EL2().EL1NVVCT == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            NVMem(0x170) = X{64}(t);
        end;
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if ELIsInHost(EL2) then
        CNTV_CTL_EL0() = X{64}(t);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL3 then
    if ELIsInHost(EL2) then
        CNTV_CTL_EL0() = X{64}(t);
    else
        Undefined();
    end;
end;
```
