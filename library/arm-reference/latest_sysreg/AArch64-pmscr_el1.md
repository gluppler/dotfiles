# PMSCR_EL1 — Statistical Profiling Control Register (EL1)

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-pmscr_el1.html)

Provides EL1 controls for Statistical Profiling.

### Configuration

This register is present only when FEAT_SPE is implemented. Otherwise, direct accesses to PMSCR_EL1 are **UNDEFINED**.

### Attributes

PMSCR_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:12]` | RES0 |
| `[11]` | EnVM |
| `[10]` | KE |
| `[9:8]` | EE |
| `[7:6]` | PCT |
| `[5]` | TS |
| `[4]` | PA |
| `[3]` | CX |
| `[2]` | RES0 |
| `[1]` | E1SPE |
| `[0]` | E0SPE |

#### Bits [63:12]

Reserved, **RES0**.

#### EnVM, bit [11] when FEAT_SPE_nVM is implemented and FEAT_NV is implemented

Reserved for software use in nested virtualization. See also [PMSCR_EL2](AArch64-pmscr_el2.md).EnVM.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### KE, bit [10] when FEAT_SPE_EXC is implemented

Kernel exception enable for SPE Profiling exceptions taken to EL1.

| KE | Meaning |
| --- | --- |
| 0b0 | SPE Profiling exceptions taken to EL1 are always masked at EL1. |
| 0b1 | Enabled SPE Profiling exceptions taken to EL1 are masked at EL1 when PSTATE.PM is 1 and unmasked when PSTATE.PM is 0. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EE, bits [9:8] when FEAT_SPE_EXC is implemented

Exception Enable.

| EE | Meaning | Applies when |
| --- | --- | --- |
| 0b00 | Disabled. SPE Profiling exceptions for EL1 are disabled. All of the following apply:<br>• Unless enabled by a higher Exception level, SPE Profiling exceptions are not generated.<br>• [PMBSR_EL1](AArch64-pmbsr_el1.md).S drives the interrupt request signal `PMBIRQ`.<br>• Accesses to [PMBSR_EL1](AArch64-pmbsr_el1.md) at EL1 ignore the value of [HCR_EL2](AArch64-hcr_el2.md).NV1. |  |
| 0b01 | Reserved for software use in nested virtualization. Behaves as `0b00` for the purpose of controlling the SPE Profiling exception and interrupt request signal `PMBIRQ`, and as `0b11` for the purpose of accesses to [PMBSR_EL1](AArch64-pmbsr_el1.md). | When FEAT_NV is implemented |
| 0b10 | Reserved for software use in nested virtualization. Behaves as `0b11` for the purposes of controlling the SPE Profiling exception and interrupt request signal `PMBIRQ`, and accesses to [PMBSR_EL1](AArch64-pmbsr_el1.md). | When FEAT_NV is implemented |
| 0b11 | Enabled. SPE Profiling exceptions for EL1 are enabled, as follows:<br>• All Profiling Buffer management events are recorded in [PMBSR_EL1](AArch64-pmbsr_el1.md), unless they are configured to be recorded in [PMBSR_EL3](AArch64-pmbsr_el3.md) by [MDCR_EL3](AArch64-mdcr_el3.md).PMSEE or [PMBSR_EL2](AArch64-pmbsr_el2.md) by [PMSCR_EL2](AArch64-pmscr_el2.md).EE.<br>• SPE Profiling exceptions are generated and taken to EL1 when unmasked and [PMBSR_EL1](AArch64-pmbsr_el1.md).S is 1, unless the Effective value of [HCR_EL2](AArch64-hcr_el2.md).TGE is 1, in which case the exception is taken to EL2.<br>• The interrupt request signal `PMBIRQ` is not asserted. |  |

For more information on the values reserved for software use in nested virtualization, see [PMSCR_EL2](AArch64-pmscr_el2.md).EE.

If the Effective value of [PMSCR_EL2](AArch64-pmscr_el2.md).EE is `0b00`, then the Effective value of [PMSCR_EL1](AArch64-pmscr_el1.md).EE is `0b00`.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'00'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### PCT, bits [7:6] when EL2 is implemented

Physical Timestamp. If timestamp sampling is enabled and the Profiling Buffer owning Exception level is EL1, requests which timestamp counter value is collected.

If FEAT_ECV is implemented, this is a two-bit field as shown. Otherwise, bit[7] is **RES0**.

| PCT | Meaning | Applies when |
| --- | --- | --- |
| 0b00 | Virtual timestamp. The collected timestamp is the physical counter minus the value of [CNTVOFF_EL2](AArch64-cntvoff_el2.md). |  |
| 0b01 | Physical timestamp. The collected timestamp is the physical counter. |  |
| 0b11 | Guest physical timestamp. The collected timestamp is the physical counter minus a physical offset. If any of the following are true, the physical offset is zero, otherwise the physical offset is the value of [CNTPOFF_EL2](AArch64-cntpoff_el2.md):<br>• [SCR_EL3](AArch64-scr_el3.md).ECVEn == 0.<br>• [CNTHCTL_EL2](AArch64-cnthctl_el2.md).ECV == 0.<br>• FEAT_ECV_POFF is not implemented. | When FEAT_ECV is implemented |

When EL2 is implemented, all of the following apply:

- If the Profiling Buffer owning Exception level is EL1 and EL2 is enabled in the owning Security state, then the value of [PMSCR_EL2](AArch64-pmscr_el2.md).PCT might override or modify the meaning of this field.
- If the Profiling Buffer owning Exception level is EL2, then this field is ignored by the PE.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Physical Timestamp. Reserved. This field reads as `0b01` and ignores writes. Software should treat this field as UNK/SBZP.

When EL2 is not implemented, the Effective values of [CNTVOFF_EL2](AArch64-cntvoff_el2.md) and [CNTPOFF_EL2](AArch64-cntpoff_el2.md) are zero, meaning the virtual counter and physical counter have the same value.

#### TS, bit [5]

Timestamp packet sample enable. Enables recording of Timestamp packets when the Profiling Buffer owning Exception level is EL1.

| TS | Meaning |
| --- | --- |
| 0b0 | Timestamp packet recording disabled. |
| 0b1 | Timestamp packet recording enabled. |

If the Profiling Buffer owning Exception level is EL2, then this field is ignored by the PE. For more information, see Controlling the data that is collected.

When Timestamp packet recording is enabled, recording of End packets is disabled.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### PA, bit [4]

Physical Address packet sample enable. Enables recording of Physical Address packets when the Profiling Buffer owning Exception level is EL1.

| PA | Meaning |
| --- | --- |
| 0b0 | Physical Address packet recording disabled. |
| 0b1 | Physical Address packet recording is not disabled by this control. |

When EL2 is implemented, all of the following apply:

- If the Profiling Buffer owning Exception level is EL1, then this field is combined with the Effective value of [PMSCR_EL2](AArch64-pmscr_el2.md).PA to determine whether Physical Address packets are recorded. The Effective value of this field is 0 when the Effective value of [PMSCR_EL2](AArch64-pmscr_el2.md).PA is 0.
- If the Profiling Buffer owning Exception level is EL2, then this field is ignored by the PE.

For more information, see Controlling the data that is collected.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### CX, bit [3]

[CONTEXTIDR_EL1](AArch64-contextidr_el1.md) Context packet sample enable. Enables recording of Context packets containing the value of [CONTEXTIDR_EL1](AArch64-contextidr_el1.md).

| CX | Meaning |
| --- | --- |
| 0b0 | [CONTEXTIDR_EL1](AArch64-contextidr_el1.md) Context packet recording disabled. |
| 0b1 | [CONTEXTIDR_EL1](AArch64-contextidr_el1.md) Context packet recording enabled. |

The PE ignores the value of this field and [CONTEXTIDR_EL1](AArch64-contextidr_el1.md) Context packets are not recorded when any of the following apply:

- The sampled operation executes at EL2.
- The sampled operation executes at EL0 and the Effective value of [HCR_EL2](AArch64-hcr_el2.md).TGE is 1.

For more information, see Controlling the data that is collected.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bit [2]

Reserved, **RES0**.

#### E1SPE, bit [1]

EL1 Statistical Profiling Enable.

| E1SPE | Meaning |
| --- | --- |
| 0b0 | Sampling disabled at EL1. |
| 0b1 | Sampling enabled at EL1. |

If the Effective value of [HCR_EL2](AArch64-hcr_el2.md).TGE is 1, then this field is ignored by the PE.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### E0SPE, bit [0]

EL0 Statistical Profiling Enable. Controls sampling at EL0 when the Effective value of [HCR_EL2](AArch64-hcr_el2.md).TGE is 0 or if EL2 is disabled or not implemented.

| E0SPE | Meaning |
| --- | --- |
| 0b0 | Sampling disabled at EL0. |
| 0b1 | Sampling enabled at EL0. |

If the Effective value of [HCR_EL2](AArch64-hcr_el2.md).TGE is 1, then this field is ignored by the PE.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, PMSCR_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b1001, CRm = 0b1001, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_SPE) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && CheckMDCR_EL3_NSPBTrap() then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGRTR_EL2().PMSCR_EL1 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && MDCR_EL2().TPMS == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && CheckMDCR_EL3_NSPBTrap() then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif EffectiveHCR_EL2_NVx() IN {'111'} then
        X{64}(t) = NVMem(0x828);
    else
        X{64}(t) = PMSCR_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && CheckMDCR_EL3_NSPBTrap() then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif ELIsInHost(EL2) then
        X{64}(t) = PMSCR_EL2();
    else
        X{64}(t) = PMSCR_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = PMSCR_EL1();
end;
```

```asm
MSR PMSCR_EL1, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b1001, CRm = 0b1001, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_SPE) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && CheckMDCR_EL3_NSPBTrap() then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGWTR_EL2().PMSCR_EL1 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && MDCR_EL2().TPMS == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && CheckMDCR_EL3_NSPBTrap() then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif EffectiveHCR_EL2_NVx() IN {'111'} then
        NVMem(0x828) = X{64}(t);
    else
        PMSCR_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && CheckMDCR_EL3_NSPBTrap() then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif ELIsInHost(EL2) then
        PMSCR_EL2() = X{64}(t);
    else
        PMSCR_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    PMSCR_EL1() = X{64}(t);
end;
```

#### When FEAT_VHE is implemented

```asm
MRS <Xt>, PMSCR_EL12
```

Encoding: `(op0 = 0b11, op1 = 0b101, CRn = 0b1001, CRm = 0b1001, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_SPE) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && CheckMDCR_EL3_NSPBTrap() then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() == '101' then
        X{64}(t) = NVMem(0x828);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if ELIsInHost(EL2) then
        if HaveEL(EL3) && CheckMDCR_EL3_NSPBTrap() then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = PMSCR_EL1();
        end;
    else
        Undefined();
    end;
elsif PSTATE.EL == EL3 then
    if ELIsInHost(EL2) then
        X{64}(t) = PMSCR_EL1();
    else
        Undefined();
    end;
end;
```

#### When FEAT_VHE is implemented

```asm
MSR PMSCR_EL12, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b101, CRn = 0b1001, CRm = 0b1001, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_SPE) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && CheckMDCR_EL3_NSPBTrap() then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() == '101' then
        NVMem(0x828) = X{64}(t);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if ELIsInHost(EL2) then
        if HaveEL(EL3) && CheckMDCR_EL3_NSPBTrap() then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            PMSCR_EL1() = X{64}(t);
        end;
    else
        Undefined();
    end;
elsif PSTATE.EL == EL3 then
    if ELIsInHost(EL2) then
        PMSCR_EL1() = X{64}(t);
    else
        Undefined();
    end;
end;
```
