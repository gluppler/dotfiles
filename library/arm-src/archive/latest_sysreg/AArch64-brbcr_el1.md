# BRBCR_EL1 — Branch Record Buffer Control Register (EL1)

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-brbcr_el1.html)

Controls the Branch Record Buffer.

### Configuration

This register is present only when FEAT_BRBE is implemented. Otherwise, direct accesses to BRBCR_EL1 are **UNDEFINED**.

### Attributes

BRBCR_EL1 is a 64-bit register.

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
| `[1]` | E1BRE |
| `[0]` | E0BRE |

#### Bits [63:24]

Reserved, **RES0**.

#### EXCEPTION, bit [23]

Enable the recording of entry to EL1 through an exception.

| EXCEPTION | Meaning |
| --- | --- |
| 0b0 | Disable the recording of Branch records for exceptions when taken to EL1. |
| 0b1 | Enable the recording of Branch records for exceptions when taken to EL1. |

The reset behavior of this field is:

- On a Cold reset, when FEAT_BRBEv1p1 is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_BRBEv1p1 is not implemented, this field resets to an architecturally **UNKNOWN** value.

#### ERTN, bit [22]

Allow the recording Branch records for exception return instructions from EL1.

| ERTN | Meaning |
| --- | --- |
| 0b0 | Disable the recording Branch records for exception return instructions from EL1. |
| 0b1 | Enable the recording Branch records for exception return instructions from EL1. |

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
| 0b1 | If either EL2 is not implemented or [BRBCR_EL2](AArch64-brbcr_el2.md).FZPSS is 1, then a BRBE freeze event occurs when a successful Capture event occurs. |

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### FZP, bit [8] when FEAT_PMUv3 is implemented

Freeze BRBE on PMU overflow.

| FZP | Meaning |
| --- | --- |
| 0b0 | Branch recording is not affected by this control. |
| 0b1 | A BRBE freeze event occurs when the PE is in a Non-prohibited region, [BRBFCR_EL1](AArch64-brbfcr_el1.md).PAUSED is 0, and any of the following applies:<br>• For any event counter [PMEVCNTR\<m\>_EL0](AArch64-pmevcntrn_el0.md) in the first range, [PMOVSCLR_EL0](AArch64-pmovsclr_el0.md)[m] is 1.<br>• FEAT_PMUv3_ICNTR is implemented and [PMOVSCLR_EL0](AArch64-pmovsclr_el0.md).F0 is 1.<br>For more information about event counter ranges, see [MDCR_EL2](AArch64-mdcr_el2.md).HPMN. |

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
| 0b01 | Virtual timestamp. The BRBE recorded timestamp is the physical counter value, minus the value of [CNTVOFF_EL2](AArch64-cntvoff_el2.md). |  |
| 0b10 | Guest physical timestamp. The BRBE recorded timestamp is the physical counter value minus a physical offset. If any of the following are true, the physical offset is zero, otherwise the physical offset is the value of [CNTPOFF_EL2](AArch64-cntpoff_el2.md):<br>• EL3 is implemented and [SCR_EL3](AArch64-scr_el3.md).ECVEn == 0.<br>• EL2 is implemented and [CNTHCTL_EL2](AArch64-cnthctl_el2.md).ECV == 0.<br>• FEAT_ECV_POFF is not implemented. | When FEAT_ECV is implemented |
| 0b11 | Physical timestamp. The BRBE recorded timestamp is the physical counter value. |  |

All other values are reserved.

This field is ignored by the PE when EL2 is implemented and [BRBCR_EL2](AArch64-brbcr_el2.md).TS != `0b00`.

The reset behavior of this field is:

- On a Cold reset, when FEAT_BRBEv1p1 is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_BRBEv1p1 is not implemented, this field resets to an architecturally **UNKNOWN** value.

#### MPRED, bit [4]

Mask the recording of mispredicts.

| MPRED | Meaning |
| --- | --- |
| 0b0 | Disable the recording of mispredict information. |
| 0b1 | Allow the recording of mispredict information. |

The reset behavior of this field is:

- On a Cold reset, when FEAT_BRBEv1p1 is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_BRBEv1p1 is not implemented, this field resets to an architecturally **UNKNOWN** value.

#### CC, bit [3]

Enable the recording of cycle count information.

| CC | Meaning |
| --- | --- |
| 0b0 | Disable the recording of cycle count information. |
| 0b1 | Allow the recording of cycle count information. |

The reset behavior of this field is:

- On a Cold reset, when FEAT_BRBEv1p1 is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_BRBEv1p1 is not implemented, this field resets to an architecturally **UNKNOWN** value.

#### Bit [2]

Reserved, **RES0**.

#### E1BRE, bit [1]

EL1 Branch recording enable.

| E1BRE | Meaning |
| --- | --- |
| 0b0 | Branch recording prohibited at EL1. |
| 0b1 | Branch recording enabled at EL1. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### E0BRE, bit [0]

EL0 Branch recording enable.

| E0BRE | Meaning |
| --- | --- |
| 0b0 | Branch recording prohibited at EL0. |
| 0b1 | Branch recording enabled at EL0. |

This field is ignored by the PE when all of the following are true:

- The Effective value of [HCR_EL2](AArch64-hcr_el2.md).TGE is 1.
- EL2 is implemented and enabled in the current Security state.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

## Access Instructions

When the Effective value of [HCR_EL2](AArch64-hcr_el2.md).E2H is 1, without explicit synchronization, accesses from EL3 using the accessor name BRBCR_EL1 or BRBCR_EL12 are not guaranteed to be ordered with respect to accesses using the other accessor name.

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

#### When FEAT_VHE is implemented

```asm
MRS <Xt>, BRBCR_EL12
```

Encoding: `(op0 = 0b10, op1 = 0b101, CRn = 0b1001, CRm = 0b0000, op2 = 0b000)`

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
    if EffectiveHCR_EL2_NVx() == '101' then
        X{64}(t) = NVMem(0x8E0);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if ELIsInHost(EL2) then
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
            X{64}(t) = BRBCR_EL1();
        end;
    else
        Undefined();
    end;
elsif PSTATE.EL == EL3 then
    if ELIsInHost(EL2) then
        X{64}(t) = BRBCR_EL1();
    else
        Undefined();
    end;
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

#### When FEAT_VHE is implemented

```asm
MSR BRBCR_EL12, <Xt>
```

Encoding: `(op0 = 0b10, op1 = 0b101, CRn = 0b1001, CRm = 0b0000, op2 = 0b000)`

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
    if EffectiveHCR_EL2_NVx() == '101' then
        NVMem(0x8E0) = X{64}(t);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if ELIsInHost(EL2) then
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
            BRBCR_EL1() = X{64}(t);
        end;
    else
        Undefined();
    end;
elsif PSTATE.EL == EL3 then
    if ELIsInHost(EL2) then
        BRBCR_EL1() = X{64}(t);
    else
        Undefined();
    end;
end;
```
