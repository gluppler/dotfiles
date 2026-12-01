# MPAMBWIDR_EL1 — MPAM PE-side Bandwidth Controls ID Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-mpambwidr_el1.html)

Indicates the supported PE-side memory bandwidth parameter values.

### Configuration

This register is present only when FEAT_MPAM_PE_BW_CTRL is implemented. Otherwise, direct accesses to MPAMBWIDR_EL1 are **UNDEFINED**.

### Attributes

MPAMBWIDR_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63]` | HAS_HW_SCALE |
| `[62:32]` | RES0 |
| `[31:30]` | MAX_LIM |
| `[29:6]` | RES0 |
| `[5:0]` | BWA_WD |

#### HAS_HW_SCALE, bit [63]

Indicates whether hardware support for auto-scaling of MPAMBWn_ELx.MAX, [MPAMBWSM_EL1](AArch64-mpambwsm_el1.md).MAX and [MPAMBWCAP_EL2](AArch64-mpambwcap_el2.md).CAP limits is available.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_HW_SCALE | Meaning |
| --- | --- |
| 0b0 | Hardware support for auto-scaling is not implemented. |
| 0b1 | Hardware support for auto-scaling is implemented. |

Access to this field is **RO**.

#### Bits [62:32]

Reserved, **RES0**.

#### MAX_LIM, bits [31:30]

Indicates the implemented maximum bandwidth limit partitioning behaviors.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| MAX_LIM | Meaning |
| --- | --- |
| 0b00 | Both soft limit and hard limit behaviors are implemented. |
| 0b01 | Soft limit behavior is implemented. |
| 0b10 | Hard limit behavior is implemented. |
| 0b11 | Reserved. |

Access to this field is **RO**.

#### Bits [29:6]

Reserved, **RES0**.

#### BWA_WD, bits [5:0]

Indicates the number of implemented bits in the bandwidth allocation fields MPAMBWn_ELx.MAX, [MPAMBWSM_EL1](AArch64-mpambwsm_el1.md).MAX and [MPAMBWCAP_EL2](AArch64-mpambwcap_el2.md).CAP.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| BWA_WD | Meaning |
| --- | --- |
| 0b000001..0b010000 | Number of implemented bits in the bandwidth allocation fields. |

Access to this field is **RO**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, MPAMBWIDR_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b1010, CRm = 0b0100, op2 = 0b101)`

```asl
if !IsFeatureImplemented(FEAT_MPAM_PE_BW_CTRL) then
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
    elsif EL2Enabled() && MPAMBW2_EL2().nTRAP_MPAMBWIDR_EL1 == '0' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        X{64}(t) = MPAMBWIDR_EL1();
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
        X{64}(t) = MPAMBWIDR_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = MPAMBWIDR_EL1();
end;
```
