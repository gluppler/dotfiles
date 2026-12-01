# HFGRTR2_EL2 — Hypervisor Fine-Grained Read Trap Register 2

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-hfgrtr2_el2.html)

Provides controls for traps of `MRRS`, `MRS` and `MRC` reads of System registers.

### Configuration

This register is present only when FEAT_FGT2 is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to HFGRTR2_EL2 are **UNDEFINED**.

If EL2 is not implemented, this register is **RES0** from EL3.

### Attributes

HFGRTR2_EL2 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:40]` | RES0 |
| `[39]` | ACTLR_EL1 |
| `[38:32]` | RES0 |
| `[31]` | RES0 |
| `[30]` | nTLBIDIDR_EL1 |
| `[29:15]` | RES0 |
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
| `[1]` | nERXGSR_EL1 |
| `[0]` | nPFAR_EL1 |

#### Bits [63:40]

Reserved, **RES0**.

#### ACTLR_EL1, bit [39] when FEAT_SRMASK is implemented

Trap `MRS` reads of [ACTLR_EL1](AArch64-actlr_el1.md) at EL1 using AArch64 to EL2.

| ACTLR_EL1 | Meaning |
| --- | --- |
| 0b0 | `MRS` reads of [ACTLR_EL1](AArch64-actlr_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, then `MRS` reads of [ACTLR_EL1](AArch64-actlr_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |

This field is ignored by the PE and treated as zero when all of the following are true:

- EL3 is implemented.
- [SCR_EL3](AArch64-scr_el3.md).FGTEn2 == 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [38:31]

Reserved, **RES0**.

#### nTLBIDIDR_EL1, bit [30] when FEAT_TLBID is implemented

Trap `MRS` reads of [TLBIDIDR_EL1](AArch64-tlbididr_el1.md) at EL1 using AArch64 to EL2.

| nTLBIDIDR_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, then `MRS` reads of [TLBIDIDR_EL1](AArch64-tlbididr_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |
| 0b1 | `MRS` reads of [TLBIDIDR_EL1](AArch64-tlbididr_el1.md) are not trapped by this mechanism. |

This field is ignored by the PE and treated as zero when all of the following are true:

- EL3 is implemented.
- [SCR_EL3](AArch64-scr_el3.md).FGTEn2 == 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [29:15]

Reserved, **RES0**.

#### nACTLRALIAS_EL1, bit [14] when FEAT_SRMASK is implemented

Trap `MRS` reads of ACTLRALIAS_EL1 at EL1 using AArch64 to EL2.

| nACTLRALIAS_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, then `MRS` reads of ACTLRALIAS_EL1 at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |
| 0b1 | `MRS` reads of ACTLRALIAS_EL1 are not trapped by this mechanism. |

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

Trap `MRS` reads of [ACTLRMASK_EL1](AArch64-actlrmask_el1.md) at EL1 using AArch64 to EL2.

| nACTLRMASK_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, then `MRS` reads of [ACTLRMASK_EL1](AArch64-actlrmask_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |
| 0b1 | `MRS` reads of [ACTLRMASK_EL1](AArch64-actlrmask_el1.md) are not trapped by this mechanism. |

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

Trap `MRS` reads of TCR2ALIAS_EL1 at EL1 using AArch64 to EL2.

| nTCR2ALIAS_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, then `MRS` reads of TCR2ALIAS_EL1 at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |
| 0b1 | `MRS` reads of TCR2ALIAS_EL1 are not trapped by this mechanism. |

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

Trap `MRS` reads of TCRALIAS_EL1 at EL1 using AArch64 to EL2.

| nTCRALIAS_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, then `MRS` reads of TCRALIAS_EL1 at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |
| 0b1 | `MRS` reads of TCRALIAS_EL1 are not trapped by this mechanism. |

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

Trap `MRS` reads of SCTLR2ALIAS_EL1 at EL1 using AArch64 to EL2.

| nSCTLR2ALIAS_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, then `MRS` reads of SCTLR2ALIAS_EL1 at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |
| 0b1 | `MRS` reads of SCTLR2ALIAS_EL1 are not trapped by this mechanism. |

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

Trap `MRS` reads of SCTLRALIAS_EL1 at EL1 using AArch64 to EL2.

| nSCTLRALIAS_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, then `MRS` reads of SCTLRALIAS_EL1 at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |
| 0b1 | `MRS` reads of SCTLRALIAS_EL1 are not trapped by this mechanism. |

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

Trap `MRS` reads of CPACRALIAS_EL1 at EL1 using AArch64 to EL2.

| nCPACRALIAS_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, then `MRS` reads of CPACRALIAS_EL1 at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |
| 0b1 | `MRS` reads of CPACRALIAS_EL1 are not trapped by this mechanism. |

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

Trap `MRS` reads of [TCR2MASK_EL1](AArch64-tcr2mask_el1.md) at EL1 using AArch64 to EL2.

| nTCR2MASK_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, then `MRS` reads of [TCR2MASK_EL1](AArch64-tcr2mask_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |
| 0b1 | `MRS` reads of [TCR2MASK_EL1](AArch64-tcr2mask_el1.md) are not trapped by this mechanism. |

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

Trap `MRS` reads of [TCRMASK_EL1](AArch64-tcrmask_el1.md) at EL1 using AArch64 to EL2.

| nTCRMASK_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, then `MRS` reads of [TCRMASK_EL1](AArch64-tcrmask_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |
| 0b1 | `MRS` reads of [TCRMASK_EL1](AArch64-tcrmask_el1.md) are not trapped by this mechanism. |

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

Trap `MRS` reads of [SCTLR2MASK_EL1](AArch64-sctlr2mask_el1.md) at EL1 using AArch64 to EL2.

| nSCTLR2MASK_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, then `MRS` reads of [SCTLR2MASK_EL1](AArch64-sctlr2mask_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |
| 0b1 | `MRS` reads of [SCTLR2MASK_EL1](AArch64-sctlr2mask_el1.md) are not trapped by this mechanism. |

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

Trap `MRS` reads of [SCTLRMASK_EL1](AArch64-sctlrmask_el1.md) at EL1 using AArch64 to EL2.

| nSCTLRMASK_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, then `MRS` reads of [SCTLRMASK_EL1](AArch64-sctlrmask_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |
| 0b1 | `MRS` reads of [SCTLRMASK_EL1](AArch64-sctlrmask_el1.md) are not trapped by this mechanism. |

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

Trap `MRS` reads of [CPACRMASK_EL1](AArch64-cpacrmask_el1.md) at EL1 using AArch64 to EL2.

| nCPACRMASK_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, then `MRS` reads of [CPACRMASK_EL1](AArch64-cpacrmask_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |
| 0b1 | `MRS` reads of [CPACRMASK_EL1](AArch64-cpacrmask_el1.md) are not trapped by this mechanism. |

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

Trap `MRS` or `MRRS` reads of [RCWSMASK_EL1](AArch64-rcwsmask_el1.md) at EL1 using AArch64 to EL2.

| nRCWSMASK_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, then unless the read generates a higher priority exception:<br>• `MRS` reads of [RCWSMASK_EL1](AArch64-rcwsmask_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`.<br>• `MRRS` reads of [RCWSMASK_EL1](AArch64-rcwsmask_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x14`. |
| 0b1 | `MRS` and `MRRS` reads of [RCWSMASK_EL1](AArch64-rcwsmask_el1.md) are not trapped by this mechanism. |

This field is ignored by the PE and treated as zero when all of the following are true:

- EL3 is implemented.
- [SCR_EL3](AArch64-scr_el3.md).FGTEn2 == 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### nERXGSR_EL1, bit [1] when FEAT_RASv2 is implemented

Trap `MRS` reads of [ERXGSR_EL1](AArch64-erxgsr_el1.md) at EL1 using AArch64 to EL2.

| nERXGSR_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, then `MRS` reads of [ERXGSR_EL1](AArch64-erxgsr_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |
| 0b1 | `MRS` reads of [ERXGSR_EL1](AArch64-erxgsr_el1.md) are not trapped by this mechanism. |

This field is ignored by the PE and treated as zero when all of the following are true:

- EL3 is implemented.
- [SCR_EL3](AArch64-scr_el3.md).FGTEn2 == 0.

Accessing this field has the following behavior:

- This field is permitted to be **RES0** if all of the following are true:
  - [ERRSELR_EL1](AArch64-errselr_el1.md) and all ERX* registers are implemented as **UNDEFINED** or RAZ/WI.
  - [ERRIDR_EL1](AArch64-erridr_el1.md).NUM is zero.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### nPFAR_EL1, bit [0] when FEAT_PFAR is implemented

Trap `MRS` reads of [PFAR_EL1](AArch64-pfar_el1.md) at EL1 using AArch64 to EL2.

| nPFAR_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, then `MRS` reads of [PFAR_EL1](AArch64-pfar_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |
| 0b1 | `MRS` reads of [PFAR_EL1](AArch64-pfar_el1.md) are not trapped by this mechanism. |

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
MRS <Xt>, HFGRTR2_EL2
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0011, CRm = 0b0001, op2 = 0b010)`

```asl
if !(IsFeatureImplemented(FEAT_FGT2) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().FGTEn2 == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} then
        X{64}(t) = NVMem(0x2C0);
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
        X{64}(t) = HFGRTR2_EL2();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = HFGRTR2_EL2();
end;
```

```asm
MSR HFGRTR2_EL2, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0011, CRm = 0b0001, op2 = 0b010)`

```asl
if !(IsFeatureImplemented(FEAT_FGT2) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().FGTEn2 == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} then
        NVMem(0x2C0) = X{64}(t);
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
        HFGRTR2_EL2() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    HFGRTR2_EL2() = X{64}(t);
end;
```
