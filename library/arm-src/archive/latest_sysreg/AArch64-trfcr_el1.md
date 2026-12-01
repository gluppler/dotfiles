# TRFCR_EL1 — Trace Filter Control Register (EL1)

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-trfcr_el1.html)

Provides EL1 controls for Trace.

### Configuration

AArch64 System register TRFCR_EL1 bits [31:0] are architecturally mapped to AArch32 System register [TRFCR[31:0]](AArch32-trfcr.md).

This register is present only when FEAT_TRF is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to TRFCR_EL1 are **UNDEFINED**.

### Attributes

TRFCR_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:12]` | RES0 |
| `[11]` | DnVM |
| `[10]` | KE |
| `[9:8]` | EE |
| `[7]` | RES0 |
| `[6:5]` | TS |
| `[4]` | RES0 |
| `[3]` | CX |
| `[2]` | RES0 |
| `[1]` | E1TRE |
| `[0]` | E0TRE |

#### Bits [63:12]

Reserved, **RES0**.

#### DnVM, bit [11] when FEAT_TRBEv1p1 is implemented and FEAT_NV is implemented

Reserved for software use in nested virtualization. See also [TRFCR_EL2](AArch64-trfcr_el2.md).DnVM.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### KE, bit [10] when FEAT_TRBE_EXC is implemented

Kernel exception enable for TRBE Profiling exceptions taken to EL1.

| KE | Meaning |
| --- | --- |
| 0b0 | TRBE Profiling exceptions taken to EL1 are always masked at EL1. |
| 0b1 | Enabled TRBE Profiling exceptions taken to EL1 are masked at EL1 when PSTATE.PM is 1 and unmasked when PSTATE.PM is 0. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EE, bits [9:8] when FEAT_TRBE_EXC is implemented

Exception Enable.

| EE | Meaning | Applies when |
| --- | --- | --- |
| 0b00 | Disabled. TRBE Profiling exceptions for EL1 are disabled. All of the following apply:<br>• Unless enabled by a higher Exception level, TRBE Profiling exceptions are not generated.<br>• [TRBSR_EL1](AArch64-trbsr_el1.md).IRQ drives the interrupt request signal `TRBIRQ`.<br>• Accesses to [TRBSR_EL1](AArch64-trbsr_el1.md) at EL1 ignore the value of [HCR_EL2](AArch64-hcr_el2.md).NV1. |  |
| 0b01 | Reserved for software use in nested virtualization. Behaves as `0b00` for the purpose of controlling the TRBE Profiling exception and interrupt request signal `TRBIRQ`, and as `0b11` for the purpose of accesses to [TRBSR_EL1](AArch64-trbsr_el1.md). | When FEAT_NV is implemented |
| 0b10 | Reserved for software use in nested virtualization. Behaves as `0b11` for the purposes of controlling the TRBE Profiling exception and interrupt request signal `TRBIRQ`, and accesses to [TRBSR_EL1](AArch64-trbsr_el1.md). | When FEAT_NV is implemented |
| 0b11 | Enabled. TRBE Profiling exceptions for EL1 are enabled, as follows:<br>• All trace buffer management events are recorded in [TRBSR_EL1](AArch64-trbsr_el1.md), unless they are configured to be recorded in [TRBSR_EL3](AArch64-trbsr_el3.md) by [MDCR_EL3](AArch64-mdcr_el3.md).TRBEE or [TRBSR_EL2](AArch64-trbsr_el2.md) by [TRFCR_EL2](AArch64-trfcr_el2.md).EE.<br>• TRBE Profiling exceptions are generated and taken to EL1 when unmasked and [TRBSR_EL1](AArch64-trbsr_el1.md).IRQ is 1, unless the Effective value of [HCR_EL2](AArch64-hcr_el2.md).TGE is 1, in which case the exception is taken to EL2.<br>• The interrupt request signal `TRBIRQ` is not asserted. |  |

For more information on the values reserved for software use in nested virtualization, see [TRFCR_EL2](AArch64-trfcr_el2.md).EE.

If the Effective value of [TRFCR_EL2](AArch64-trfcr_el2.md).EE is `0b00`, then the Effective value of [TRFCR_EL1](AArch64-trfcr_el1.md).EE is `0b00`.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'00'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bit [7]

Reserved, **RES0**.

#### TS, bits [6:5]

Timestamp Control. Controls which timebase is used for trace timestamps.

| TS | Meaning | Applies when |
| --- | --- | --- |
| 0b00 | Reserved for software use in nested virtualization. Behaves as `0b01`. See also [TRFCR_EL2](AArch64-trfcr_el2.md).TS, | When FEAT_NV2p1 is implemented |
| 0b01 | Virtual timestamp. The traced timestamp is the physical counter value minus the value of [CNTVOFF_EL2](AArch64-cntvoff_el2.md). |  |
| 0b10 | Guest physical timestamp. The traced timestamp is the physical counter value minus a physical offset. If any of the following are true, then the physical offset is zero, otherwise the physical offset is the value of [CNTPOFF_EL2](AArch64-cntpoff_el2.md):<br>• [SCR_EL3](AArch64-scr_el3.md).ECVEn == 0.<br>• [CNTHCTL_EL2](AArch64-cnthctl_el2.md).ECV == 0.<br>• FEAT_ECV_POFF is not implemented. | When FEAT_ECV is implemented |
| 0b11 | Physical timestamp. The traced timestamp is the physical counter value. |  |

All other values are reserved.

If any of the following are true, then this field is ignored by the PE:

- EL2 is implemented and [TRFCR_EL2](AArch64-trfcr_el2.md).TS is not `0b00`.
- `SelfHostedTraceEnabled()` == FALSE.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bit [4]

Reserved, **RES0**.

#### CX, bit [3] when FEAT_NV2p1 is implemented

Reserved for software use in nested virtualization. See also [TRFCR_EL2](AArch64-trfcr_el2.md).CX.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bit [2]

Reserved, **RES0**.

#### E1TRE, bit [1]

EL1 Trace Enable.

| E1TRE | Meaning |
| --- | --- |
| 0b0 | Trace is prohibited at EL1. |
| 0b1 | Trace is allowed at EL1. |

If any of the following are true, then this field is ignored by the PE:

- `SelfHostedTraceEnabled`() == FALSE.
- The Effective value of [HCR_EL2](AArch64-hcr_el2.md).TGE is 1.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### E0TRE, bit [0]

EL0 Trace Enable.

| E0TRE | Meaning |
| --- | --- |
| 0b0 | Trace is prohibited at EL0. |
| 0b1 | Trace is allowed at EL0. |

If any of the following are true, then this field is ignored by the PE:

- `SelfHostedTraceEnabled`() == FALSE.
- The Effective value of [HCR_EL2](AArch64-hcr_el2.md).TGE is 1.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, TRFCR_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0001, CRm = 0b0010, op2 = 0b001)`

```asl
if !(IsFeatureImplemented(FEAT_TRF) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().TTRF == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && MDCR_EL2().TTRF == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && MDCR_EL3().TTRF == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif EffectiveHCR_EL2_NVx() IN {'111'} then
        X{64}(t) = NVMem(0x880);
    else
        X{64}(t) = TRFCR_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && MDCR_EL3().TTRF == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif ELIsInHost(EL2) then
        X{64}(t) = TRFCR_EL2();
    else
        X{64}(t) = TRFCR_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = TRFCR_EL1();
end;
```

```asm
MSR TRFCR_EL1, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0001, CRm = 0b0010, op2 = 0b001)`

```asl
if !(IsFeatureImplemented(FEAT_TRF) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().TTRF == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGWTR_EL2().TRFCR_EL1 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && MDCR_EL2().TTRF == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && MDCR_EL3().TTRF == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif EffectiveHCR_EL2_NVx() IN {'111'} then
        NVMem(0x880) = X{64}(t);
    else
        TRFCR_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && MDCR_EL3().TTRF == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif ELIsInHost(EL2) then
        TRFCR_EL2() = X{64}(t);
    else
        TRFCR_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    TRFCR_EL1() = X{64}(t);
end;
```

#### When FEAT_VHE is implemented

```asm
MRS <Xt>, TRFCR_EL12
```

Encoding: `(op0 = 0b11, op1 = 0b101, CRn = 0b0001, CRm = 0b0010, op2 = 0b001)`

```asl
if !(IsFeatureImplemented(FEAT_TRF) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && MDCR_EL3().TTRF == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() == '101' then
        X{64}(t) = NVMem(0x880);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if ELIsInHost(EL2) then
        if HaveEL(EL3) && MDCR_EL3().TTRF == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = TRFCR_EL1();
        end;
    else
        Undefined();
    end;
elsif PSTATE.EL == EL3 then
    if ELIsInHost(EL2) then
        X{64}(t) = TRFCR_EL1();
    else
        Undefined();
    end;
end;
```

#### When FEAT_VHE is implemented

```asm
MSR TRFCR_EL12, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b101, CRn = 0b0001, CRm = 0b0010, op2 = 0b001)`

```asl
if !(IsFeatureImplemented(FEAT_TRF) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && MDCR_EL3().TTRF == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() == '101' then
        NVMem(0x880) = X{64}(t);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if ELIsInHost(EL2) then
        if HaveEL(EL3) && MDCR_EL3().TTRF == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            TRFCR_EL1() = X{64}(t);
        end;
    else
        Undefined();
    end;
elsif PSTATE.EL == EL3 then
    if ELIsInHost(EL2) then
        TRFCR_EL1() = X{64}(t);
    else
        Undefined();
    end;
end;
```
