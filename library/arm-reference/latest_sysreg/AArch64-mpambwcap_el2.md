# MPAMBWCAP_EL2 — MPAM PE-side Maximum Bandwidth Limit Virtualization Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-mpambwcap_el2.html)

Allows software executing at EL2 to provide [MPAMBWCAP_EL2](AArch64-mpambwcap_el2.md).CAP as an upper bound to [MPAMBW1_EL1](AArch64-mpambw1_el1.md).MAX.

If FEAT_SME is implemented, the upper bound also applies to [MPAMBWSM_EL1](AArch64-mpambwsm_el1.md).MAX when executing at EL1: the maximum bandwidth allowed for the PE is MIN([MPAMBWSM_EL1](AArch64-mpambwsm_el1.md).MAX, [MPAMBWCAP_EL2](AArch64-mpambwcap_el2.md).CAP).

If the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H,TGE} is not {1,1}:

- The upper bound also applies to [MPAMBW0_EL1](AArch64-mpambw0_el1.md).MAX: the maximum bandwidth allowed for the PE is MIN([MPAMBW0_EL1](AArch64-mpambw0_el1.md).MAX, [MPAMBWCAP_EL2](AArch64-mpambwcap_el2.md).CAP).
- If FEAT_SME is implemented, the upper bound also applies to [MPAMBWSM_EL1](AArch64-mpambwsm_el1.md).MAX when executing at EL0: the maximum bandwidth allowed for the PE is MIN([MPAMBWSM_EL1](AArch64-mpambwsm_el1.md).MAX, [MPAMBWCAP_EL2](AArch64-mpambwcap_el2.md).CAP).

If [MPAMBWCAP_EL2](AArch64-mpambwcap_el2.md).ENABLED is 1, a PARTID that has used more than min(CAP,MAX) is given no access to additional bandwidth.

### Configuration

This register is present only when FEAT_MPAM_PE_BW_CTRL is implemented, MPAMIDR_EL1.HAS_HCR == '1', and FEAT_AA64EL2 is implemented. Otherwise, direct accesses to MPAMBWCAP_EL2 are **UNDEFINED**.

This register has no effect if EL2 is not enabled in the current Security state.

### Attributes

MPAMBWCAP_EL2 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63]` | HW_SCALE_ENABLE |
| `[62]` | ENABLED |
| `[61:32]` | RES0 |
| `[31:0]` | CAP |

#### HW_SCALE_ENABLE, bit [63] when MPAMBWIDR_EL1.HAS_HW_SCALE == '1'

Enables hardware bandwidth scaling of the [MPAMBWCAP_EL2](AArch64-mpambwcap_el2.md).CAP value.

| HW_SCALE_ENABLE | Meaning |
| --- | --- |
| 0b0 | PE-side memory bandwidth control hardware scaling for EL2 capping is disabled. |
| 0b1 | PE-side memory bandwidth control hardware scaling for EL2 capping is enabled. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### ENABLED, bit [62]

Enables the PE-side memory bandwidth control capping by EL2.

| ENABLED | Meaning |
| --- | --- |
| 0b0 | The PE-side memory bandwidth control capping by EL2 is disabled. |
| 0b1 | The PE-side memory bandwidth control capping by EL2 is enabled. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Bits [61:32]

Reserved, **RES0**.

#### CAP, bits [31:0]

### CAP encoding when MPAMBWIDR_EL1.HAS_HW_SCALE == '1' and MPAMBWCAP_EL2.HW_SCALE_ENABLE == '1'

| Bits | Field |
| --- | --- |
| `[31:0]` | CAP |

#### CAP, bits [31:0]

Upper bound to the maximum memory bandwidth allocated to the current PARTID in [MPAMBW1_EL1](AArch64-mpambw1_el1.md).MAX, [MPAMBW0_EL1](AArch64-mpambw0_el1.md).MAX and [MPAMBWSM_EL1](AArch64-mpambwsm_el1.md).MAX.

The value is represented as a multiplier of the available bandwidth for the PE. The value is represented in base-2 fixed-point format.

Bits [31:16] represent the integer part of the value.

Bits [15:(16 - [MPAMBWIDR_EL1](AArch64-mpambwidr_el1.md).BWA_WD)] represent the fractional part of the value. When [MPAMBWIDR_EL1](AArch64-mpambwidr_el1.md).BWA_WD indicates a width less than 16 bits, bits [(15 - [MPAMBWIDR_EL1](AArch64-mpambwidr_el1.md).BWA_WD):0] are **RES0**.

The value set in the MAX field must be less than or equal to this upper bound.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

### CAP encoding when MPAMBWIDR_EL1.HAS_HW_SCALE == '0' or MPAMBWCAP_EL2.HW_SCALE_ENABLE == '0'

| Bits | Field |
| --- | --- |
| `[31:16]` | RES0 |
| `[15:0]` | CAP |

#### Bits [31:16]

Reserved, **RES0**.

#### CAP, bits [15:0]

Upper bound to the maximum memory bandwidth allocated to the current PARTID in [MPAMBW1_EL1](AArch64-mpambw1_el1.md).MAX, [MPAMBW0_EL1](AArch64-mpambw0_el1.md).MAX and [MPAMBWSM_EL1](AArch64-mpambwsm_el1.md).MAX.

The value is represented as a fraction of the available bandwidth for the PE. The value is represented in base-2 fixed-point format.

Bits [15:(16 - [MPAMBWIDR_EL1](AArch64-mpambwidr_el1.md).BWA_WD)] represent the fractional part of the value. When [MPAMBWIDR_EL1](AArch64-mpambwidr_el1.md).BWA_WD indicates a width less than 16 bits, bits [(15 - [MPAMBWIDR_EL1](AArch64-mpambwidr_el1.md).BWA_WD):0] are **RES0**.

The value set in the MAX field must be less than or equal to this upper bound.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, MPAMBWCAP_EL2
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b1010, CRm = 0b0101, op2 = 0b110)`

```asl
if !(IsFeatureImplemented(FEAT_MPAM_PE_BW_CTRL) && MPAMIDR_EL1().HAS_HCR == '1' && IsFeatureImplemented(FEAT_AA64EL2)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && (IsFeatureImplemented(FEAT_MPAMv0p1) || IsFeatureImplemented(FEAT_MPAMv1p0)) && MPAM3_EL3().TRAPLOWER == '1' then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_MPAMv2) && MPAMCTL_EL3().nTRAPLOWER == '0' then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && MPAMBW3_EL3().nTRAPLOWER == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} then
        X{64}(t) = NVMem(0x910);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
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
            AArch64_SystemAccessTrap(EL2, 0x18);
        end;
    else
        Undefined();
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
        X{64}(t) = MPAMBWCAP_EL2();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = MPAMBWCAP_EL2();
end;
```

```asm
MSR MPAMBWCAP_EL2, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b1010, CRm = 0b0101, op2 = 0b110)`

```asl
if !(IsFeatureImplemented(FEAT_MPAM_PE_BW_CTRL) && MPAMIDR_EL1().HAS_HCR == '1' && IsFeatureImplemented(FEAT_AA64EL2)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && (IsFeatureImplemented(FEAT_MPAMv0p1) || IsFeatureImplemented(FEAT_MPAMv1p0)) && MPAM3_EL3().TRAPLOWER == '1' then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_MPAMv2) && MPAMCTL_EL3().nTRAPLOWER == '0' then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && MPAMBW3_EL3().nTRAPLOWER == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} then
        NVMem(0x910) = X{64}(t);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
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
            AArch64_SystemAccessTrap(EL2, 0x18);
        end;
    else
        Undefined();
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
        MPAMBWCAP_EL2() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    MPAMBWCAP_EL2() = X{64}(t);
end;
```
