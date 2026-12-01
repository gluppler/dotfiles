# TRFCR — Trace Filter Control Register

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-trfcr.html)

Provides EL1 controls for Trace.

### Configuration

AArch32 System register TRFCR bits [31:0] are architecturally mapped to AArch64 System register [TRFCR_EL1[31:0]](AArch64-trfcr_el1.md).

This register is present only when FEAT_AA32EL1 is implemented and FEAT_TRF is implemented. Otherwise, direct accesses to TRFCR are **UNDEFINED**.

### Attributes

TRFCR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:7]` | RES0 |
| `[6:5]` | TS |
| `[4:2]` | RES0 |
| `[1]` | E1TRE |
| `[0]` | E0TRE |

#### Bits [31:7]

Reserved, **RES0**.

#### TS, bits [6:5]

Timestamp Control. Controls which timebase is used for trace timestamps.

| TS | Meaning | Applies when |
| --- | --- | --- |
| 0b01 | Virtual timestamp. The traced timestamp is the physical counter value minus the value of [CNTVOFF](AArch32-cntvoff.md). |  |
| 0b10 | Guest physical timestamp. The traced timestamp is the physical counter value minus a physical offset. If any of the following are true, the physical offset is zero, otherwise the physical offset is the value of [CNTPOFF_EL2](AArch64-cntpoff_el2.md):<br>• EL3 is implemented and is using AArch32.<br>• EL3 is implemented, using AArch64, and [SCR_EL3](AArch64-scr_el3.md).ECVEn is 0.<br>• EL2 is using AArch32.<br>• EL2 is using AArch64 and [CNTHCTL_EL2](AArch64-cnthctl_el2.md).ECV is 0.<br>• FEAT_ECV_POFF is not implemented. | When FEAT_ECV is implemented |
| 0b11 | Physical timestamp. The traced timestamp is the physical counter value. |  |

All other values are reserved.

This field is ignored by the PE when any of the following are true:

- EL2 is implemented and [HTRFCR](AArch32-htrfcr.md).TS != `0b00`.
- `SelfHostedTraceEnabled()` == FALSE.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [4:2]

Reserved, **RES0**.

#### E1TRE, bit [1]

EL1 Trace Enable.

| E1TRE | Meaning |
| --- | --- |
| 0b0 | Tracing is prohibited in PL1 modes. |
| 0b1 | Tracing is allowed in PL1 modes. |

This field is ignored if `SelfHostedTraceEnabled`() == FALSE.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### E0TRE, bit [0]

EL0 Trace Enable.

| E0TRE | Meaning |
| --- | --- |
| 0b0 | Tracing is prohibited at EL0. |
| 0b1 | Tracing is allowed at EL0. |

This field is ignored if any of the following are true:

- `SelfHostedTraceEnabled`() == FALSE.
- EL2 is implemented and enabled in the current security state and [HCR](AArch32-hcr.md).TGE == 1.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b000, CRn = 0b0001, CRm = 0b0010, opc2 = 0b001)`

```asl
if !(IsFeatureImplemented(FEAT_AA32EL1) && IsFeatureImplemented(FEAT_TRF)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL IN {EL1, EL2} && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TTRF == '1' then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL IN {EL1, EL2} && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) && SDCR().TTRF == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T1 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T1 == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && MDCR_EL2().TTRF == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HDCR().TTRF == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TTRF == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_AArch32SystemAccessTrap(EL3, 0x03);
        end;
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) && PSTATE.M != M32_Monitor && SDCR().TTRF == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch32_TakeMonitorTrapException();
        end;
    else
        R(t) = TRFCR();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TTRF == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_AArch32SystemAccessTrap(EL3, 0x03);
        end;
    elsif HaveEL(EL3) && ELUsingAArch32(EL3) && SDCR().TTRF == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch32_TakeMonitorTrapException();
        end;
    else
        R(t) = TRFCR();
    end;
elsif PSTATE.EL == EL3 then
    if PSTATE.M != M32_Monitor && SDCR().TTRF == '1' then
        AArch32_TakeMonitorTrapException();
    else
        R(t) = TRFCR();
    end;
end;
```

```asm
MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b000, CRn = 0b0001, CRm = 0b0010, opc2 = 0b001)`

```asl
if !(IsFeatureImplemented(FEAT_AA32EL1) && IsFeatureImplemented(FEAT_TRF)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL IN {EL1, EL2} && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TTRF == '1' then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL IN {EL1, EL2} && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) && SDCR().TTRF == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T1 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T1 == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && MDCR_EL2().TTRF == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HDCR().TTRF == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TTRF == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_AArch32SystemAccessTrap(EL3, 0x03);
        end;
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) && PSTATE.M != M32_Monitor && SDCR().TTRF == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch32_TakeMonitorTrapException();
        end;
    else
        TRFCR() = R(t);
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TTRF == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_AArch32SystemAccessTrap(EL3, 0x03);
        end;
    elsif HaveEL(EL3) && ELUsingAArch32(EL3) && SDCR().TTRF == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch32_TakeMonitorTrapException();
        end;
    else
        TRFCR() = R(t);
    end;
elsif PSTATE.EL == EL3 then
    if PSTATE.M != M32_Monitor && SDCR().TTRF == '1' then
        AArch32_TakeMonitorTrapException();
    else
        TRFCR() = R(t);
    end;
end;
```
