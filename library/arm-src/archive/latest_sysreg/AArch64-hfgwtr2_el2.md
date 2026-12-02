# HFGWTR2_EL2 — Hypervisor Fine-Grained Write Trap Register 2

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-hfgwtr2_el2.html)

Provides controls for traps of `MSRR`, `MSR` and `MCR` writes of System registers.

### Configuration

This register is present only when FEAT_FGT2 is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to HFGWTR2_EL2 are **UNDEFINED**.

If EL2 is not implemented, this register is **RES0** from EL3.

### Attributes

HFGWTR2_EL2 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:40]` | RES0 |
| `[39]` | ACTLR_EL1 |
| `[38:32]` | RES0 |
| `[31:15]` | RES0 |
| `[14]` | nACTLRALIAS_EL1 |
| `[13]` | nACTLRMASK_EL1 |
| `[12]` | nTCR2ALIAS_EL1 |
| `[11]` | nTCRALIAS_EL1 |
| `[10]` | nSCTLR2ALIAS_EL1 |
| `[9]` | nSCTLRALIAS_EL1 |
| `[8]` | nCPACRALIAS_EL1 |
| `[7]` | nTCR2MASK_EL1 |
| `[6]` | nTCRMASK_EL1 |
| `[5]` | nSCTLR2MASK_EL1 |
| `[4]` | nSCTLRMASK_EL1 |
| `[3]` | nCPACRMASK_EL1 |
| `[2]` | nRCWSMASK_EL1 |
| `[1]` | RES0 |
| `[0]` | nPFAR_EL1 |

#### Bits [63:40]

Reserved, **RES0**.

#### ACTLR_EL1, bit [39] when FEAT_SRMASK is implemented

Trap `MSR` writes of [ACTLR_EL1](AArch64-actlr_el1.md) at EL1 using AArch64 to EL2.

| ACTLR_EL1 | Meaning |
| --- | --- |
| 0b0 | `MSR` writes of [ACTLR_EL1](AArch64-actlr_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, then `MSR` writes of [ACTLR_EL1](AArch64-actlr_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |

This field is ignored by the PE and treated as zero when all of the following are true:

- EL3 is implemented.
- [SCR_EL3](AArch64-scr_el3.md).FGTEn2 == 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [38:15]

Reserved, **RES0**.

#### nACTLRALIAS_EL1, bit [14] when FEAT_SRMASK is implemented

Trap `MSR` writes of ACTLRALIAS_EL1 at EL1 using AArch64 to EL2.

| nACTLRALIAS_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, then `MSR` writes of ACTLRALIAS_EL1 at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |
| 0b1 | `MSR` writes of ACTLRALIAS_EL1 are not trapped by this mechanism. |

This field is ignored by the PE and treated as zero when all of the following are true:

- EL3 is implemented.
- [SCR_EL3](AArch64-scr_el3.md).FGTEn2 == 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### nACTLRMASK_EL1, bit [13] when FEAT_SRMASK is implemented

Trap `MSR` writes of [ACTLRMASK_EL1](AArch64-actlrmask_el1.md) at EL1 using AArch64 to EL2.

| nACTLRMASK_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, then `MSR` writes of [ACTLRMASK_EL1](AArch64-actlrmask_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |
| 0b1 | `MSR` writes of [ACTLRMASK_EL1](AArch64-actlrmask_el1.md) are not trapped by this mechanism. |

This field is ignored by the PE and treated as zero when all of the following are true:

- EL3 is implemented.
- [SCR_EL3](AArch64-scr_el3.md).FGTEn2 == 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### nTCR2ALIAS_EL1, bit [12] when FEAT_SRMASK is implemented

Trap `MSR` writes of TCR2ALIAS_EL1 at EL1 using AArch64 to EL2.

| nTCR2ALIAS_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, then `MSR` writes of TCR2ALIAS_EL1 at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |
| 0b1 | `MSR` writes of TCR2ALIAS_EL1 are not trapped by this mechanism. |

This field is ignored by the PE and treated as zero when all of the following are true:

- EL3 is implemented.
- [SCR_EL3](AArch64-scr_el3.md).FGTEn2 == 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### nTCRALIAS_EL1, bit [11] when FEAT_SRMASK is implemented

Trap `MSR` writes of TCRALIAS_EL1 at EL1 using AArch64 to EL2.

| nTCRALIAS_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, then `MSR` writes of TCRALIAS_EL1 at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |
| 0b1 | `MSR` writes of TCRALIAS_EL1 are not trapped by this mechanism. |

This field is ignored by the PE and treated as zero when all of the following are true:

- EL3 is implemented.
- [SCR_EL3](AArch64-scr_el3.md).FGTEn2 == 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### nSCTLR2ALIAS_EL1, bit [10] when FEAT_SRMASK is implemented

Trap `MSR` writes of SCTLR2ALIAS_EL1 at EL1 using AArch64 to EL2.

| nSCTLR2ALIAS_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, then `MSR` writes of SCTLR2ALIAS_EL1 at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |
| 0b1 | `MSR` writes of SCTLR2ALIAS_EL1 are not trapped by this mechanism. |

This field is ignored by the PE and treated as zero when all of the following are true:

- EL3 is implemented.
- [SCR_EL3](AArch64-scr_el3.md).FGTEn2 == 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### nSCTLRALIAS_EL1, bit [9] when FEAT_SRMASK is implemented

Trap `MSR` writes of SCTLRALIAS_EL1 at EL1 using AArch64 to EL2.

| nSCTLRALIAS_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, then `MSR` writes of SCTLRALIAS_EL1 at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |
| 0b1 | `MSR` writes of SCTLRALIAS_EL1 are not trapped by this mechanism. |

This field is ignored by the PE and treated as zero when all of the following are true:

- EL3 is implemented.
- [SCR_EL3](AArch64-scr_el3.md).FGTEn2 == 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### nCPACRALIAS_EL1, bit [8] when FEAT_SRMASK is implemented

Trap `MSR` writes of CPACRALIAS_EL1 at EL1 using AArch64 to EL2.

| nCPACRALIAS_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, then `MSR` writes of CPACRALIAS_EL1 at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |
| 0b1 | `MSR` writes of CPACRALIAS_EL1 are not trapped by this mechanism. |

This field is ignored by the PE and treated as zero when all of the following are true:

- EL3 is implemented.
- [SCR_EL3](AArch64-scr_el3.md).FGTEn2 == 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### nTCR2MASK_EL1, bit [7] when FEAT_SRMASK is implemented

Trap `MSR` writes of [TCR2MASK_EL1](AArch64-tcr2mask_el1.md) at EL1 using AArch64 to EL2.

| nTCR2MASK_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, then `MSR` writes of [TCR2MASK_EL1](AArch64-tcr2mask_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |
| 0b1 | `MSR` writes of [TCR2MASK_EL1](AArch64-tcr2mask_el1.md) are not trapped by this mechanism. |

This field is ignored by the PE and treated as zero when all of the following are true:

- EL3 is implemented.
- [SCR_EL3](AArch64-scr_el3.md).FGTEn2 == 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### nTCRMASK_EL1, bit [6] when FEAT_SRMASK is implemented

Trap `MSR` writes of [TCRMASK_EL1](AArch64-tcrmask_el1.md) at EL1 using AArch64 to EL2.

| nTCRMASK_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, then `MSR` writes of [TCRMASK_EL1](AArch64-tcrmask_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |
| 0b1 | `MSR` writes of [TCRMASK_EL1](AArch64-tcrmask_el1.md) are not trapped by this mechanism. |

This field is ignored by the PE and treated as zero when all of the following are true:

- EL3 is implemented.
- [SCR_EL3](AArch64-scr_el3.md).FGTEn2 == 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### nSCTLR2MASK_EL1, bit [5] when FEAT_SRMASK is implemented

Trap `MSR` writes of [SCTLR2MASK_EL1](AArch64-sctlr2mask_el1.md) at EL1 using AArch64 to EL2.

| nSCTLR2MASK_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, then `MSR` writes of [SCTLR2MASK_EL1](AArch64-sctlr2mask_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |
| 0b1 | `MSR` writes of [SCTLR2MASK_EL1](AArch64-sctlr2mask_el1.md) are not trapped by this mechanism. |

This field is ignored by the PE and treated as zero when all of the following are true:

- EL3 is implemented.
- [SCR_EL3](AArch64-scr_el3.md).FGTEn2 == 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### nSCTLRMASK_EL1, bit [4] when FEAT_SRMASK is implemented

Trap `MSR` writes of [SCTLRMASK_EL1](AArch64-sctlrmask_el1.md) at EL1 using AArch64 to EL2.

| nSCTLRMASK_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, then `MSR` writes of [SCTLRMASK_EL1](AArch64-sctlrmask_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |
| 0b1 | `MSR` writes of [SCTLRMASK_EL1](AArch64-sctlrmask_el1.md) are not trapped by this mechanism. |

This field is ignored by the PE and treated as zero when all of the following are true:

- EL3 is implemented.
- [SCR_EL3](AArch64-scr_el3.md).FGTEn2 == 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### nCPACRMASK_EL1, bit [3] when FEAT_SRMASK is implemented

Trap `MSR` writes of [CPACRMASK_EL1](AArch64-cpacrmask_el1.md) at EL1 using AArch64 to EL2.

| nCPACRMASK_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, then `MSR` writes of [CPACRMASK_EL1](AArch64-cpacrmask_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |
| 0b1 | `MSR` writes of [CPACRMASK_EL1](AArch64-cpacrmask_el1.md) are not trapped by this mechanism. |

This field is ignored by the PE and treated as zero when all of the following are true:

- EL3 is implemented.
- [SCR_EL3](AArch64-scr_el3.md).FGTEn2 == 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### nRCWSMASK_EL1, bit [2] when FEAT_THE is implemented

Trap `MSR` or `MSRR` writes of [RCWSMASK_EL1](AArch64-rcwsmask_el1.md) at EL1 using AArch64 to EL2.

| nRCWSMASK_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, then unless the write generates a higher priority exception:<br>• `MSR` writes of [RCWSMASK_EL1](AArch64-rcwsmask_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`.<br>• `MSRR` writes of [RCWSMASK_EL1](AArch64-rcwsmask_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x14`. |
| 0b1 | `MSR` and `MSRR` writes of [RCWSMASK_EL1](AArch64-rcwsmask_el1.md) are not trapped by this mechanism. |

This field is ignored by the PE and treated as zero when all of the following are true:

- EL3 is implemented.
- [SCR_EL3](AArch64-scr_el3.md).FGTEn2 == 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bit [1]

Reserved, **RES0**.

#### nPFAR_EL1, bit [0] when FEAT_PFAR is implemented

Trap `MSR` writes of [PFAR_EL1](AArch64-pfar_el1.md) at EL1 using AArch64 to EL2.

| nPFAR_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, then `MSR` writes of [PFAR_EL1](AArch64-pfar_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |
| 0b1 | `MSR` writes of [PFAR_EL1](AArch64-pfar_el1.md) are not trapped by this mechanism. |

This field is ignored by the PE and treated as zero when all of the following are true:

- EL3 is implemented.
- [SCR_EL3](AArch64-scr_el3.md).FGTEn2 == 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, HFGWTR2_EL2
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0011, CRm = 0b0001, op2 = 0b011)`

```asl
if !(IsFeatureImplemented(FEAT_FGT2) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().FGTEn2 == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} then
        X{64}(t) = NVMem(0x2C8);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && SCR_EL3().FGTEn2 == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = HFGWTR2_EL2();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = HFGWTR2_EL2();
end;
```

```asm
MSR HFGWTR2_EL2, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0011, CRm = 0b0001, op2 = 0b011)`

```asl
if !(IsFeatureImplemented(FEAT_FGT2) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().FGTEn2 == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} then
        NVMem(0x2C8) = X{64}(t);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && SCR_EL3().FGTEn2 == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        HFGWTR2_EL2() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    HFGWTR2_EL2() = X{64}(t);
end;
```
