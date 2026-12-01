# BRBCR_EL2 — Branch Record Buffer Control Register (EL2)

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-brbcr_el2.html)

Controls the Branch Record Buffer.

### Configuration

This register is present only when FEAT_BRBE is implemented. Otherwise, direct accesses to BRBCR_EL2 are **UNDEFINED**.

If EL2 is not implemented, this register is **RES0** from EL3.

### Attributes

BRBCR_EL2 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:24]` | RES0 |
| `[23]` | EXCEPTION |
| `[22]` | ERTN |
| `[21:10]` | RES0 |
| `[9]` | FZPSS |
| `[8]` | FZP |
| `[7]` | RES0 |
| `[6:5]` | TS |
| `[4]` | MPRED |
| `[3]` | CC |
| `[2]` | RES0 |
| `[1]` | E2BRE |
| `[0]` | E0HBRE |

#### Bits [63:24]

Reserved, **RES0**.

#### EXCEPTION, bit [23]

Enable the recording of entry to EL2 through an exception.

| EXCEPTION | Meaning |
| --- | --- |
| 0b0 | Disable the recording of Branch records for exceptions when taken to EL2. |
| 0b1 | Enable the recording of Branch records for exceptions when taken to EL2. |

The reset behavior of this field is:

- On a Cold reset, when FEAT_BRBEv1p1 is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_BRBEv1p1 is not implemented, this field resets to an architecturally **UNKNOWN** value.

#### ERTN, bit [22]

Allow the recording Branch records for exception return instructions from EL2.

| ERTN | Meaning |
| --- | --- |
| 0b0 | Disable the recording Branch records for exception return instructions from EL2. |
| 0b1 | Enable the recording Branch records for exception return instructions from EL2. |

The reset behavior of this field is:

- On a Cold reset, when FEAT_BRBEv1p1 is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_BRBEv1p1 is not implemented, this field resets to an architecturally **UNKNOWN** value.

#### Bits [21:10]

Reserved, **RES0**.

#### FZPSS, bit [9] when FEAT_PMUv3_SS is implemented

Freeze BRBE on PMU Snapshot.

| FZPSS | Meaning |
| --- | --- |
| 0b0 | Branch recording is not affected by this control. |
| 0b1 | If [BRBCR_EL1](AArch64-brbcr_el1.md).FZPSS is 1, then a BRBE freeze event occurs when a PMU snapshot occurs. |

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### FZP, bit [8] when FEAT_PMUv3 is implemented

Freeze BRBE on PMU overflow.

| FZP | Meaning |
| --- | --- |
| 0b0 | Branch recording is not affected by this control. |
| 0b1 | A BRBE freeze event occurs when the PE is in a Non-prohibited region, [BRBFCR_EL1](AArch64-brbfcr_el1.md).PAUSED is 0, and, for any event counter [PMEVCNTR\<m\>_EL0](AArch64-pmevcntrn_el0.md) in the second range, [PMOVSCLR_EL0](AArch64-pmovsclr_el0.md)[m] is 1.<br>For more information about event counter ranges, see [MDCR_EL2](AArch64-mdcr_el2.md).HPMN. |

The reset behavior of this field is:

- On a Cold reset, when FEAT_BRBEv1p1 is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_BRBEv1p1 is not implemented, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bit [7]

Reserved, **RES0**.

#### TS, bits [6:5]

Timestamp Control.

| TS | Meaning | Applies when |
| --- | --- | --- |
| 0b00 | Timestamp controlled by [BRBCR_EL1](AArch64-brbcr_el1.md).TS. |  |
| 0b01 | Virtual timestamp. The BRBE recorded timestamp is the physical counter value, minus the value of [CNTVOFF_EL2](AArch64-cntvoff_el2.md). |  |
| 0b10 | Guest physical timestamp. The BRBE recorded timestamp is the physical counter value minus a physical offset. If any of the following are true, the physical offset is zero, otherwise the physical offset is the value of [CNTPOFF_EL2](AArch64-cntpoff_el2.md):<br>• EL3 is implemented and [SCR_EL3](AArch64-scr_el3.md).ECVEn == 0.<br>• EL2 is implemented and [CNTHCTL_EL2](AArch64-cnthctl_el2.md).ECV == 0.<br>• FEAT_ECV_POFF is not implemented. | When FEAT_ECV is implemented |
| 0b11 | Physical timestamp. The BRBE recorded timestamp is the physical counter value. |  |

The reset behavior of this field is:

- On a Cold reset, when FEAT_BRBEv1p1 is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_BRBEv1p1 is not implemented, this field resets to an architecturally **UNKNOWN** value.

#### MPRED, bit [4]

Mask the recording of mispredicts.

| MPRED | Meaning |
| --- | --- |
| 0b0 | Disable the recording of mispredict information. |
| 0b1 | Allow the recording of mispredict information. |

If EL2 is not implemented, then the Effective value of this field is 1, other than for a direct read of the register.

The reset behavior of this field is:

- On a Cold reset, when FEAT_BRBEv1p1 is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_BRBEv1p1 is not implemented, this field resets to an architecturally **UNKNOWN** value.

#### CC, bit [3]

Enable the recording of cycle count information.

| CC | Meaning |
| --- | --- |
| 0b0 | Disable the recording of cycle count information. |
| 0b1 | Allow the recording of cycle count information. |

If EL2 is not implemented, then the Effective value of this field is 1, other than for a direct read of the register.

The reset behavior of this field is:

- On a Cold reset, when FEAT_BRBEv1p1 is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_BRBEv1p1 is not implemented, this field resets to an architecturally **UNKNOWN** value.

#### Bit [2]

Reserved, **RES0**.

#### E2BRE, bit [1]

EL2 Branch recording enable.

| E2BRE | Meaning |
| --- | --- |
| 0b0 | Branch recording prohibited at EL2. |
| 0b1 | Branch recording enabled at EL2. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### E0HBRE, bit [0]

EL0 Branch recording enable.

| E0HBRE | Meaning |
| --- | --- |
| 0b0 | Branch recording prohibited at EL0 when the Effective value of [HCR_EL2](AArch64-hcr_el2.md).TGE is 1. |
| 0b1 | Branch recording enabled at EL0 when the Effective value of [HCR_EL2](AArch64-hcr_el2.md).TGE is 1. |

This field is ignored by the PE when any of the following are true:

- The Effective value of [HCR_EL2](AArch64-hcr_el2.md).TGE is 0.
- EL2 is disabled in the current Security state.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

## Access Instructions

When the Effective value of [HCR_EL2](AArch64-hcr_el2.md).E2H is 1, without explicit synchronization, accesses from EL2 using the accessor name BRBCR_EL2 or BRBCR_EL1 are not guaranteed to be ordered with respect to accesses using the other accessor name.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, BRBCR_EL1
```

Encoding: `(op0 = 0b10, op1 = 0b001, CRn = 0b1001, CRm = 0b0000, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_BRBE) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().SBRBE != '11' && SCR_EL3().NS == '0' then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().SBRBE IN {'x0'} && SCR_EL3().NS == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGRTR_EL2().nBRBCTL == '0' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && MDCR_EL3().SBRBE != '11' && SCR_EL3().NS == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif HaveEL(EL3) && MDCR_EL3().SBRBE IN {'x0'} && SCR_EL3().NS == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif EffectiveHCR_EL2_NVx() IN {'111'} then
        X{64}(t) = NVMem(0x8E0);
    else
        X{64}(t) = BRBCR_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && MDCR_EL3().SBRBE != '11' && SCR_EL3().NS == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif HaveEL(EL3) && MDCR_EL3().SBRBE IN {'x0'} && SCR_EL3().NS == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif ELIsInHost(EL2) then
        X{64}(t) = BRBCR_EL2();
    else
        X{64}(t) = BRBCR_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = BRBCR_EL1();
end;
```

```asm
MRS <Xt>, BRBCR_EL2
```

Encoding: `(op0 = 0b10, op1 = 0b100, CRn = 0b1001, CRm = 0b0000, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_BRBE) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && MDCR_EL3().SBRBE != '11' && SCR_EL3().NS == '0' then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && MDCR_EL3().SBRBE IN {'x0'} && SCR_EL3().NS == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && MDCR_EL3().SBRBE != '11' && SCR_EL3().NS == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif HaveEL(EL3) && MDCR_EL3().SBRBE IN {'x0'} && SCR_EL3().NS == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = BRBCR_EL2();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = BRBCR_EL2();
end;
```

```asm
MSR BRBCR_EL1, <Xt>
```

Encoding: `(op0 = 0b10, op1 = 0b001, CRn = 0b1001, CRm = 0b0000, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_BRBE) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().SBRBE != '11' && SCR_EL3().NS == '0' then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().SBRBE IN {'x0'} && SCR_EL3().NS == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGWTR_EL2().nBRBCTL == '0' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && MDCR_EL3().SBRBE != '11' && SCR_EL3().NS == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif HaveEL(EL3) && MDCR_EL3().SBRBE IN {'x0'} && SCR_EL3().NS == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif EffectiveHCR_EL2_NVx() IN {'111'} then
        NVMem(0x8E0) = X{64}(t);
    else
        BRBCR_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && MDCR_EL3().SBRBE != '11' && SCR_EL3().NS == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif HaveEL(EL3) && MDCR_EL3().SBRBE IN {'x0'} && SCR_EL3().NS == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif ELIsInHost(EL2) then
        BRBCR_EL2() = X{64}(t);
    else
        BRBCR_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    BRBCR_EL1() = X{64}(t);
end;
```

```asm
MSR BRBCR_EL2, <Xt>
```

Encoding: `(op0 = 0b10, op1 = 0b100, CRn = 0b1001, CRm = 0b0000, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_BRBE) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && MDCR_EL3().SBRBE != '11' && SCR_EL3().NS == '0' then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && MDCR_EL3().SBRBE IN {'x0'} && SCR_EL3().NS == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && MDCR_EL3().SBRBE != '11' && SCR_EL3().NS == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif HaveEL(EL3) && MDCR_EL3().SBRBE IN {'x0'} && SCR_EL3().NS == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        BRBCR_EL2() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    BRBCR_EL2() = X{64}(t);
end;
```
