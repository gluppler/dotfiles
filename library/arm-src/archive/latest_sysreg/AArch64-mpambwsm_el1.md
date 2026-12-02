# MPAMBWSM_EL1 — MPAM Streaming Mode Bandwidth Control Register (EL1)

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-mpambwsm_el1.html)

Enables software to configure a maximum fraction of memory bandwidth that the PE is permitted for SME memory accesses labeled with values from [MPAMSM_EL1](AArch64-mpamsm_el1.md).

### Configuration

This register is present only when FEAT_MPAM_PE_BW_CTRL is implemented and FEAT_SME is implemented. Otherwise, direct accesses to MPAMBWSM_EL1 are **UNDEFINED**.

### Attributes

MPAMBWSM_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63]` | HW_SCALE_ENABLE |
| `[62]` | ENABLED |
| `[61]` | HARDLIM |
| `[60:32]` | RES0 |
| `[31:0]` | MAX |

#### HW_SCALE_ENABLE, bit [63] when MPAMBWIDR_EL1.HAS_HW_SCALE == '1'

Enables hardware bandwidth scaling of the [MPAMBWSM_EL1](AArch64-mpambwsm_el1.md).MAX value.

| HW_SCALE_ENABLE | Meaning |
| --- | --- |
| 0b0 | PE-side memory bandwidth control hardware scaling for streaming PARTIDs is disabled. |
| 0b1 | PE-side memory bandwidth control hardware scaling for streaming PARTIDs is enabled. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### ENABLED, bit [62]

Enables the PE-side memory bandwidth control for streaming PARTIDs.

| ENABLED | Meaning |
| --- | --- |
| 0b0 | PE-side memory bandwidth control for streaming PARTIDs is disabled. |
| 0b1 | PE-side memory bandwidth control for streaming PARTIDs is enabled. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### HARDLIM, bit [61]

PE-side maximum bandwidth limit behavior selection.

| HARDLIM | Meaning |
| --- | --- |
| 0b0 | Soft limit: when [MPAMBWSM_EL1](AArch64-mpambwsm_el1.md).MAX bandwidth is exceeded, the PE is unregulated unless the downstream memory path is saturated. It is **IMPLEMENTATION DEFINED** how hardware determines when the downstream memory path is saturated. |
| 0b1 | Hard limit: when [MPAMBWSM_EL1](AArch64-mpambwsm_el1.md).MAX bandwidth is exceeded, the PE does not use any more bandwidth until the memory bandwidth for the PE falls below [MPAMBWSM_EL1](AArch64-mpambwsm_el1.md).MAX. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- When MPAMBWIDR_EL1.MAX_LIM == '00', access to this field is **RW**.
- When MPAMBWIDR_EL1.MAX_LIM == '01', access to this field is **RAZ/WI**.
- When MPAMBWIDR_EL1.MAX_LIM == '10', access to this field is **RAO/WI**.

#### Bits [60:32]

Reserved, **RES0**.

#### MAX, bits [31:0]

### MAX encoding when MPAMBWIDR_EL1.HAS_HW_SCALE == '1' and MPAMBWSM_EL1.HW_SCALE_ENABLE == '1'

| Bits | Field |
| --- | --- |
| `[31:0]` | MAX |

#### MAX, bits [31:0]

Maximum memory bandwidth allocated to the partition selected by [MPAMSM_EL1](AArch64-mpamsm_el1.md).PARTID_D.

The value is represented as a multiplier of the available bandwidth for the PE. The value is represented in base-2 fixed-point format.

Bits [31:16] represent the integer part of the value.

Bits [15:(16 - [MPAMBWIDR_EL1](AArch64-mpambwidr_el1.md).BWA_WD)] represent the fractional part of the value. When [MPAMBWIDR_EL1](AArch64-mpambwidr_el1.md).BWA_WD indicates a width less than 16 bits, bits [(15 - [MPAMBWIDR_EL1](AArch64-mpambwidr_el1.md).BWA_WD):0] are **RES0**.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

### MAX encoding when MPAMBWIDR_EL1.HAS_HW_SCALE == '0' or MPAMBWSM_EL1.HW_SCALE_ENABLE == '0'

| Bits | Field |
| --- | --- |
| `[31:16]` | RES0 |
| `[15:0]` | MAX |

#### Bits [31:16]

Reserved, **RES0**.

#### MAX, bits [15:0]

Maximum memory bandwidth allocated to the partition selected by [MPAMSM_EL1](AArch64-mpamsm_el1.md).PARTID_D.

The value is represented as a fraction of the available bandwidth for the PE. The value is represented in base-2 fixed-point format.

Bits [15:(16 - [MPAMBWIDR_EL1](AArch64-mpambwidr_el1.md).BWA_WD)] represent the fractional part of the value. When [MPAMBWIDR_EL1](AArch64-mpambwidr_el1.md).BWA_WD indicates a width less than 16 bits, bits [(15 - [MPAMBWIDR_EL1](AArch64-mpambwidr_el1.md).BWA_WD):0] are **RES0**.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, MPAMBWSM_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b1010, CRm = 0b0101, op2 = 0b111)`

```asl
if !(IsFeatureImplemented(FEAT_MPAM_PE_BW_CTRL) && IsFeatureImplemented(FEAT_SME)) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && (IsFeatureImplemented(FEAT_MPAMv0p1) || IsFeatureImplemented(FEAT_MPAMv1p0)) && MPAM3_EL3().TRAPLOWER == '1' then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_MPAMv2) && MPAMCTL_EL3().nTRAPLOWER == '0' then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MPAMBW3_EL3().nTRAPLOWER == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if HaveEL(EL3) && (IsFeatureImplemented(FEAT_MPAMv0p1) || IsFeatureImplemented(FEAT_MPAMv1p0)) && MPAM3_EL3().TRAPLOWER == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_MPAMv2) && MPAMCTL_EL3().nTRAPLOWER == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif HaveEL(EL3) && MPAMBW3_EL3().nTRAPLOWER == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif EL2Enabled() && MPAMBW2_EL2().nTRAP_MPAMBWSM_EL1 == '0' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        X{64}(t) = MPAMBWSM_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && (IsFeatureImplemented(FEAT_MPAMv0p1) || IsFeatureImplemented(FEAT_MPAMv1p0)) && MPAM3_EL3().TRAPLOWER == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_MPAMv2) && MPAMCTL_EL3().nTRAPLOWER == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif HaveEL(EL3) && MPAMBW3_EL3().nTRAPLOWER == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = MPAMBWSM_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = MPAMBWSM_EL1();
end;
```

```asm
MSR MPAMBWSM_EL1, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b1010, CRm = 0b0101, op2 = 0b111)`

```asl
if !(IsFeatureImplemented(FEAT_MPAM_PE_BW_CTRL) && IsFeatureImplemented(FEAT_SME)) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && (IsFeatureImplemented(FEAT_MPAMv0p1) || IsFeatureImplemented(FEAT_MPAMv1p0)) && MPAM3_EL3().TRAPLOWER == '1' then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_MPAMv2) && MPAMCTL_EL3().nTRAPLOWER == '0' then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MPAMBW3_EL3().nTRAPLOWER == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if HaveEL(EL3) && (IsFeatureImplemented(FEAT_MPAMv0p1) || IsFeatureImplemented(FEAT_MPAMv1p0)) && MPAM3_EL3().TRAPLOWER == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_MPAMv2) && MPAMCTL_EL3().nTRAPLOWER == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif HaveEL(EL3) && MPAMBW3_EL3().nTRAPLOWER == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif EL2Enabled() && MPAMBW2_EL2().nTRAP_MPAMBWSM_EL1 == '0' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        MPAMBWSM_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && (IsFeatureImplemented(FEAT_MPAMv0p1) || IsFeatureImplemented(FEAT_MPAMv1p0)) && MPAM3_EL3().TRAPLOWER == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_MPAMv2) && MPAMCTL_EL3().nTRAPLOWER == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif HaveEL(EL3) && MPAMBW3_EL3().nTRAPLOWER == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        MPAMBWSM_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    MPAMBWSM_EL1() = X{64}(t);
end;
```
