# MPAMHCR_EL2 — MPAM Hypervisor Control Register (EL2)

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-mpamhcr_el2.html)

Controls the PARTID virtualization features of MPAM.

### Configuration

This register is present only when (FEAT_AA64EL2 is implemented and ((FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented) and MPAMIDR_EL1.HAS_HCR == '1')) or FEAT_MPAMv2 is implemented. Otherwise, direct accesses to MPAMHCR_EL2 are **UNDEFINED**.

This register has no effect if EL2 is not enabled in the current Security state.

### Attributes

MPAMHCR_EL2 is a 64-bit register.

## Field descriptions

### When FEAT_MPAMv2 is implemented:

| Bits | Field |
| --- | --- |
| `[63:59]` | RES0 |
| `[58]` | nTIDR |
| `[57:51]` | RES0 |
| `[50]` | nTRAPMPAMSM |
| `[49]` | nTRAPMPAM0EL1 |
| `[48]` | nTRAPMPAM1EL1 |
| `[47:32]` | RES0 |
| `[31:0]` | RES0 |

#### Bits [63:59]

Reserved, **RES0**.

#### nTIDR, bit [58]

Traps accesses to [MPAMIDR_EL1](AArch64-mpamidr_el1.md) from EL1 to EL2.

| nTIDR | Meaning |
| --- | --- |
| 0b0 | Accesses to [MPAMIDR_EL1](AArch64-mpamidr_el1.md) from EL1 are trapped to EL2. |
| 0b1 | Accesses to [MPAMIDR_EL1](AArch64-mpamidr_el1.md) from EL1 are not trapped by this mechanism. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [57:51]

Reserved, **RES0**.

#### nTRAPMPAMSM, bit [50] when FEAT_SME is implemented

Traps accesses to [MPAMSM_EL1](AArch64-mpamsm_el1.md) from EL1 to EL2.

| nTRAPMPAMSM | Meaning |
| --- | --- |
| 0b0 | Accesses to [MPAMSM_EL1](AArch64-mpamsm_el1.md) from EL1 are trapped to EL2. |
| 0b1 | Accesses to [MPAMSM_EL1](AArch64-mpamsm_el1.md) from EL1 are not trapped by this mechanism. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### nTRAPMPAM0EL1, bit [49]

Traps accesses to [MPAM0_EL1](AArch64-mpam0_el1.md) from EL1 to EL2.

| nTRAPMPAM0EL1 | Meaning |
| --- | --- |
| 0b0 | Accesses to [MPAM0_EL1](AArch64-mpam0_el1.md) from EL1 are trapped to EL2. |
| 0b1 | Accesses to [MPAM0_EL1](AArch64-mpam0_el1.md) from EL1 are not trapped by this mechanism. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### nTRAPMPAM1EL1, bit [48]

Traps accesses to [MPAM1_EL1](AArch64-mpam1_el1.md) and [MPAMCTL_EL1](AArch64-mpamctl_el1.md) from EL1 to EL2.

| nTRAPMPAM1EL1 | Meaning |
| --- | --- |
| 0b0 | Accesses to [MPAM1_EL1](AArch64-mpam1_el1.md) and [MPAMCTL_EL1](AArch64-mpamctl_el1.md) from EL1 are trapped to EL2. |
| 0b1 | Accesses to [MPAM1_EL1](AArch64-mpam1_el1.md) and [MPAMCTL_EL1](AArch64-mpamctl_el1.md) from EL1 are not trapped by this mechanism. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Bits [47:0]

Reserved, **RES0**.

### When FEAT_MPAMv0p1 is implemented or FEAT_MPAMv1p0 is implemented:

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31]` | TRAP_MPAMIDR_EL1 |
| `[30:9]` | RES0 |
| `[8]` | GSTAPP_PLK |
| `[7:2]` | RES0 |
| `[1]` | EL1_VPMEN |
| `[0]` | EL0_VPMEN |

#### Bits [63:32]

Reserved, **RES0**.

#### TRAP_MPAMIDR_EL1, bit [31]

Trap accesses from EL1 to [MPAMIDR_EL1](AArch64-mpamidr_el1.md) to EL2.

| TRAP_MPAMIDR_EL1 | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | Direct accesses to [MPAMIDR_EL1](AArch64-mpamidr_el1.md) from EL1 are trapped to EL2. |

The reset behavior of this field is:

- On a Warm reset:
  - When EL3 is not implemented, this field resets to `'1'`.
  - When EL3 is implemented, this field resets to an architecturally **UNKNOWN** value.

#### Bits [30:9]

Reserved, **RES0**.

#### GSTAPP_PLK, bit [8]

Make the PARTIDs at EL0 the same as the PARTIDs at EL1. When executing at EL0, EL2 is enabled, [HCR_EL2](AArch64-hcr_el2.md).TGE == 0 and GSTAPP_PLK = 1, [MPAM1_EL1](AArch64-mpam1_el1.md) is used instead of [MPAM0_EL1](AArch64-mpam0_el1.md) to generate MPAM labels for memory requests.

| GSTAPP_PLK | Meaning |
| --- | --- |
| 0b0 | [MPAM0_EL1](AArch64-mpam0_el1.md) is used to generate MPAM labels when executing at EL0. |
| 0b1 | [MPAM1_EL1](AArch64-mpam1_el1.md) is used to generate MPAM labels when executing at EL0 with EL2 enabled and [HCR_EL2](AArch64-hcr_el2.md).TGE == 0. Otherwise [MPAM0_EL1](AArch64-mpam0_el1.md) is used. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [7:2]

Reserved, **RES0**.

#### EL1_VPMEN, bit [1]

Enable virtualized identifiers in [MPAM1_EL1](AArch64-mpam1_el1.md) when executing at EL1. This bit also enables virtualized identifiers when [MPAM1_EL1](AArch64-mpam1_el1.md) is used to generate MPAM identifiers for memory requests at EL0 due to GSTAPP_PLK == 1.

| EL1_VPMEN | Meaning |
| --- | --- |
| 0b0 | [MPAM1_EL1](AArch64-mpam1_el1.md).PARTID_I and [MPAM1_EL1](AArch64-mpam1_el1.md).PARTID_D are physical PARTIDs used to label memory system requests. |
| 0b1 | [MPAM1_EL1](AArch64-mpam1_el1.md).PARTID_I and [MPAM1_EL1](AArch64-mpam1_el1.md).PARTID_D are virtual PARTIDs used to index the MPAMVPMn_EL2.PhyPARTID fields to map the virtual PARTID into a physical PARTID to label memory system requests. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### EL0_VPMEN, bit [0]

Enable virtualized identifiers in [MPAM0_EL1](AArch64-mpam0_el1.md) unless the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is {1, 1}.

When the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is {1, 1}, EL0_VPMEN is ignored and [MPAM0_EL1](AArch64-mpam0_el1.md) identifiers are not virtualized.

When [MPAMHCR_EL2](AArch64-mpamhcr_el2.md).GSTAPP_PLK == 1 and [HCR_EL2](AArch64-hcr_el2.md).TGE == 0, [MPAM1_EL1](AArch64-mpam1_el1.md) is used as the source of identifiers and the virtualization of identifiers in [MPAM1_EL1](AArch64-mpam1_el1.md) is controlled by [MPAMHCR_EL2](AArch64-mpamhcr_el2.md).EL1_VPMEN.

| EL0_VPMEN | Meaning |
| --- | --- |
| 0b0 | [MPAM0_EL1](AArch64-mpam0_el1.md).PARTID_I and [MPAM0_EL1](AArch64-mpam0_el1.md).PARTID_D are physical PARTIDs used to label memory system requests. |
| 0b1 | [MPAM0_EL1](AArch64-mpam0_el1.md).PARTID_I and [MPAM0_EL1](AArch64-mpam0_el1.md).PARTID_D are virtual PARTIDs used to index the MPAMVPMn_EL2.PhyPARTID fields to map the virtual PARTID into a physical PARTID to label memory system requests. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, MPAMHCR_EL2
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b1010, CRm = 0b0100, op2 = 0b000)`

```asl
if !((IsFeatureImplemented(FEAT_AA64EL2) && ((IsFeatureImplemented(FEAT_MPAMv1p0) || IsFeatureImplemented(FEAT_MPAMv0p1)) && MPAMIDR_EL1().HAS_HCR == '1')) || IsFeatureImplemented(FEAT_MPAMv2)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && (IsFeatureImplemented(FEAT_MPAMv0p1) || IsFeatureImplemented(FEAT_MPAMv1p0)) && MPAM3_EL3().TRAPLOWER == '1' then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_MPAMv2) && MPAMCTL_EL3().nTRAPLOWER == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} then
        X{64}(t) = NVMem(0x930);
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
    else
        X{64}(t) = MPAMHCR_EL2();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = MPAMHCR_EL2();
end;
```

```asm
MSR MPAMHCR_EL2, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b1010, CRm = 0b0100, op2 = 0b000)`

```asl
if !((IsFeatureImplemented(FEAT_AA64EL2) && ((IsFeatureImplemented(FEAT_MPAMv1p0) || IsFeatureImplemented(FEAT_MPAMv0p1)) && MPAMIDR_EL1().HAS_HCR == '1')) || IsFeatureImplemented(FEAT_MPAMv2)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && (IsFeatureImplemented(FEAT_MPAMv0p1) || IsFeatureImplemented(FEAT_MPAMv1p0)) && MPAM3_EL3().TRAPLOWER == '1' then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_MPAMv2) && MPAMCTL_EL3().nTRAPLOWER == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} then
        NVMem(0x930) = X{64}(t);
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
    else
        MPAMHCR_EL2() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    MPAMHCR_EL2() = X{64}(t);
end;
```
