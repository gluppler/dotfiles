# HFGRTR_EL2 — Hypervisor Fine-Grained Read Trap Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-hfgrtr_el2.html)

Provides controls for traps of `MRRS`, `MRS` and `MRC` reads of System registers.

### Configuration

This register is present only when FEAT_FGT is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to HFGRTR_EL2 are **UNDEFINED**.

If EL2 is not implemented, this register is **RES0** from EL3.

### Attributes

HFGRTR_EL2 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63]` | nAMAIR2_EL1 |
| `[62]` | nMAIR2_EL1 |
| `[61]` | nS2POR_EL1 |
| `[60]` | nPOR_EL1 |
| `[59]` | nPOR_EL0 |
| `[58]` | nPIR_EL1 |
| `[57]` | nPIRE0_EL1 |
| `[56]` | nRCWMASK_EL1 |
| `[55]` | nTPIDR2_EL0 |
| `[54]` | nSMPRI_EL1 |
| `[53]` | nGCS_EL1 |
| `[52]` | nGCS_EL0 |
| `[51]` | RES0 |
| `[50]` | nACCDATA_EL1 |
| `[49]` | ERXADDR_EL1 |
| `[48]` | ERXPFGCDN_EL1 |
| `[47]` | ERXPFGCTL_EL1 |
| `[46]` | ERXPFGF_EL1 |
| `[45]` | ERXMISCn_EL1 |
| `[44]` | ERXSTATUS_EL1 |
| `[43]` | ERXCTLR_EL1 |
| `[42]` | ERXFR_EL1 |
| `[41]` | ERRSELR_EL1 |
| `[40]` | ERRIDR_EL1 |
| `[39]` | ICC_IGRPENn_EL1 |
| `[38]` | VBAR_EL1 |
| `[37]` | TTBR1_EL1 |
| `[36]` | TTBR0_EL1 |
| `[35]` | TPIDR_EL0 |
| `[34]` | TPIDRRO_EL0 |
| `[33]` | TPIDR_EL1 |
| `[32]` | TCR_EL1 |
| `[31]` | SCXTNUM_EL0 |
| `[30]` | SCXTNUM_EL1 |
| `[29]` | SCTLR_EL1 |
| `[28]` | REVIDR_EL1 |
| `[27]` | PAR_EL1 |
| `[26]` | MPIDR_EL1 |
| `[25]` | MIDR_EL1 |
| `[24]` | MAIR_EL1 |
| `[23]` | LORSA_EL1 |
| `[22]` | LORN_EL1 |
| `[21]` | LORID_EL1 |
| `[20]` | LOREA_EL1 |
| `[19]` | LORC_EL1 |
| `[18]` | ISR_EL1 |
| `[17]` | FAR_EL1 |
| `[16]` | ESR_EL1 |
| `[15]` | DCZID_EL0 |
| `[14]` | CTR_EL0 |
| `[13]` | CSSELR_EL1 |
| `[12]` | CPACR_EL1 |
| `[11]` | CONTEXTIDR_EL1 |
| `[10]` | CLIDR_EL1 |
| `[9]` | CCSIDR_EL1 |
| `[8]` | APIBKey |
| `[7]` | APIAKey |
| `[6]` | APGAKey |
| `[5]` | APDBKey |
| `[4]` | APDAKey |
| `[3]` | AMAIR_EL1 |
| `[2]` | AIDR_EL1 |
| `[1]` | AFSR1_EL1 |
| `[0]` | AFSR0_EL1 |

#### nAMAIR2_EL1, bit [63] when FEAT_AIE is implemented

Trap `MRS` reads of [AMAIR2_EL1](AArch64-amair2_el1.md) at EL1 using AArch64 to EL2.

| nAMAIR2_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MRS` reads of [AMAIR2_EL1](AArch64-amair2_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |
| 0b1 | `MRS` reads of [AMAIR2_EL1](AArch64-amair2_el1.md) are not trapped by this mechanism. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### nMAIR2_EL1, bit [62] when FEAT_AIE is implemented

Trap `MRS` reads of [MAIR2_EL1](AArch64-mair2_el1.md) at EL1 using AArch64 to EL2.

| nMAIR2_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MRS` reads of [MAIR2_EL1](AArch64-mair2_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |
| 0b1 | `MRS` reads of [MAIR2_EL1](AArch64-mair2_el1.md) are not trapped by this mechanism. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### nS2POR_EL1, bit [61] when FEAT_S2POE is implemented

Trap `MRS` reads of [S2POR_EL1](AArch64-s2por_el1.md) at EL1 using AArch64 to EL2.

| nS2POR_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MRS` reads of [S2POR_EL1](AArch64-s2por_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |
| 0b1 | `MRS` reads of [S2POR_EL1](AArch64-s2por_el1.md) are not trapped by this mechanism. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### nPOR_EL1, bit [60] when FEAT_S1POE is implemented

Trap `MRS` reads of [POR_EL1](AArch64-por_el1.md) at EL1 using AArch64 to EL2.

| nPOR_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MRS` reads of [POR_EL1](AArch64-por_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |
| 0b1 | `MRS` reads of [POR_EL1](AArch64-por_el1.md) are not trapped by this mechanism. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### nPOR_EL0, bit [59] when FEAT_S1POE is implemented

Trap `MRS` reads of [POR_EL0](AArch64-por_el0.md) at EL1 and EL0 using AArch64 to EL2.

| nPOR_EL0 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MRS` reads of [POR_EL0](AArch64-por_el0.md) at EL1 and EL0 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |
| 0b1 | `MRS` reads of [POR_EL0](AArch64-por_el0.md) are not trapped by this mechanism. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### nPIR_EL1, bit [58] when FEAT_S1PIE is implemented

Trap `MRS` reads of [PIR_EL1](AArch64-pir_el1.md) at EL1 using AArch64 to EL2.

| nPIR_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MRS` reads of [PIR_EL1](AArch64-pir_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |
| 0b1 | `MRS` reads of [PIR_EL1](AArch64-pir_el1.md) are not trapped by this mechanism. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### nPIRE0_EL1, bit [57] when FEAT_S1PIE is implemented

Trap `MRS` reads of [PIRE0_EL1](AArch64-pire0_el1.md) at EL1 using AArch64 to EL2.

| nPIRE0_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MRS` reads of [PIRE0_EL1](AArch64-pire0_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |
| 0b1 | `MRS` reads of [PIRE0_EL1](AArch64-pire0_el1.md) are not trapped by this mechanism. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### nRCWMASK_EL1, bit [56] when FEAT_THE is implemented

Trap `MRS` or `MRRS` reads of [RCWMASK_EL1](AArch64-rcwmask_el1.md) at EL1 using AArch64 to EL2.

| nRCWMASK_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then unless the read generates a higher priority exception:<br>• `MRS` reads of [RCWMASK_EL1](AArch64-rcwmask_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`.<br>• `MRRS` reads of [RCWMASK_EL1](AArch64-rcwmask_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x14`. |
| 0b1 | `MRS` and `MRRS` reads of [RCWMASK_EL1](AArch64-rcwmask_el1.md) are not trapped by this mechanism. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### nTPIDR2_EL0, bit [55] when FEAT_SME is implemented

Trap `MRS` reads of [TPIDR2_EL0](AArch64-tpidr2_el0.md) at EL1 and EL0 using AArch64 to EL2.

| nTPIDR2_EL0 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MRS` reads of [TPIDR2_EL0](AArch64-tpidr2_el0.md) at EL1 and EL0 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |
| 0b1 | `MRS` reads of [TPIDR2_EL0](AArch64-tpidr2_el0.md) are not trapped by this mechanism. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### nSMPRI_EL1, bit [54] when FEAT_SME is implemented

Trap `MRS` reads of [SMPRI_EL1](AArch64-smpri_el1.md) at EL1 using AArch64 to EL2.

| nSMPRI_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MRS` reads of [SMPRI_EL1](AArch64-smpri_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |
| 0b1 | `MRS` reads of [SMPRI_EL1](AArch64-smpri_el1.md) are not trapped by this mechanism. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### nGCS_EL1, bit [53] when FEAT_GCS is implemented

Trap `MRS` reads at EL1 using AArch64 of any of the following AArch64 System registers to EL2:

- [GCSCR_EL1](AArch64-gcscr_el1.md).
- [GCSPR_EL1](AArch64-gcspr_el1.md).

| nGCS_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MRS` reads at EL1 using AArch64 of any of the specified System registers are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |
| 0b1 | `MRS` reads of the specified System registers are not trapped by this mechanism. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### nGCS_EL0, bit [52] when FEAT_GCS is implemented

Trap `MRS` reads at EL1 and EL0 using AArch64 of any of the following AArch64 System registers to EL2:

- [GCSCRE0_EL1](AArch64-gcscre0_el1.md), at EL1 only.
- [GCSPR_EL0](AArch64-gcspr_el0.md).

| nGCS_EL0 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MRS` reads at EL1 and EL0 using AArch64 of any of the specified System registers are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |
| 0b1 | `MRS` reads of the specified System registers are not trapped by this mechanism. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bit [51]

Reserved, **RES0**.

#### nACCDATA_EL1, bit [50] when FEAT_LS64_ACCDATA is implemented

Trap `MRS` reads of [ACCDATA_EL1](AArch64-accdata_el1.md) at EL1 using AArch64 to EL2.

| nACCDATA_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MRS` reads of [ACCDATA_EL1](AArch64-accdata_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |
| 0b1 | `MRS` reads of [ACCDATA_EL1](AArch64-accdata_el1.md) are not trapped by this mechanism. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### ERXADDR_EL1, bit [49] when FEAT_RAS is implemented

Trap `MRS` reads of [ERXADDR_EL1](AArch64-erxaddr_el1.md) at EL1 using AArch64 to EL2.

| ERXADDR_EL1 | Meaning |
| --- | --- |
| 0b0 | `MRS` reads of [ERXADDR_EL1](AArch64-erxaddr_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MRS` reads of [ERXADDR_EL1](AArch64-erxaddr_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |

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

#### ERXPFGCDN_EL1, bit [48] when FEAT_RASv1p1 is implemented

Trap `MRS` reads of [ERXPFGCDN_EL1](AArch64-erxpfgcdn_el1.md) at EL1 using AArch64 to EL2.

| ERXPFGCDN_EL1 | Meaning |
| --- | --- |
| 0b0 | `MRS` reads of [ERXPFGCDN_EL1](AArch64-erxpfgcdn_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MRS` reads of [ERXPFGCDN_EL1](AArch64-erxpfgcdn_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |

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

#### ERXPFGCTL_EL1, bit [47] when FEAT_RASv1p1 is implemented

Trap `MRS` reads of [ERXPFGCTL_EL1](AArch64-erxpfgctl_el1.md) at EL1 using AArch64 to EL2.

| ERXPFGCTL_EL1 | Meaning |
| --- | --- |
| 0b0 | `MRS` reads of [ERXPFGCTL_EL1](AArch64-erxpfgctl_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MRS` reads of [ERXPFGCTL_EL1](AArch64-erxpfgctl_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |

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

#### ERXPFGF_EL1, bit [46] when FEAT_RASv1p1 is implemented

Trap `MRS` reads of [ERXPFGF_EL1](AArch64-erxpfgf_el1.md) at EL1 using AArch64 to EL2.

| ERXPFGF_EL1 | Meaning |
| --- | --- |
| 0b0 | `MRS` reads of [ERXPFGF_EL1](AArch64-erxpfgf_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MRS` reads of [ERXPFGF_EL1](AArch64-erxpfgf_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |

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

#### ERXMISCn_EL1, bit [45] when FEAT_RAS is implemented

Trap `MRS` reads at EL1 using AArch64 of any of the following AArch64 System registers to EL2:

- [ERXMISC0_EL1](AArch64-erxmisc0_el1.md).
- [ERXMISC1_EL1](AArch64-erxmisc1_el1.md).
- [ERXMISC2_EL1](AArch64-erxmisc2_el1.md).
- [ERXMISC3_EL1](AArch64-erxmisc3_el1.md).

| ERXMISCn_EL1 | Meaning |
| --- | --- |
| 0b0 | `MRS` reads of the specified System registers are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MRS` reads at EL1 using AArch64 of any of the specified System registers are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |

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

#### ERXSTATUS_EL1, bit [44] when FEAT_RAS is implemented

Trap `MRS` reads of [ERXSTATUS_EL1](AArch64-erxstatus_el1.md) at EL1 using AArch64 to EL2.

| ERXSTATUS_EL1 | Meaning |
| --- | --- |
| 0b0 | `MRS` reads of [ERXSTATUS_EL1](AArch64-erxstatus_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MRS` reads of [ERXSTATUS_EL1](AArch64-erxstatus_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |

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

#### ERXCTLR_EL1, bit [43] when FEAT_RAS is implemented

Trap `MRS` reads of [ERXCTLR_EL1](AArch64-erxctlr_el1.md) at EL1 using AArch64 to EL2.

| ERXCTLR_EL1 | Meaning |
| --- | --- |
| 0b0 | `MRS` reads of [ERXCTLR_EL1](AArch64-erxctlr_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MRS` reads of [ERXCTLR_EL1](AArch64-erxctlr_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |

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

#### ERXFR_EL1, bit [42] when FEAT_RAS is implemented

Trap `MRS` reads of [ERXFR_EL1](AArch64-erxfr_el1.md) at EL1 using AArch64 to EL2.

| ERXFR_EL1 | Meaning |
| --- | --- |
| 0b0 | `MRS` reads of [ERXFR_EL1](AArch64-erxfr_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MRS` reads of [ERXFR_EL1](AArch64-erxfr_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |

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

#### ERRSELR_EL1, bit [41] when FEAT_RAS is implemented

Trap `MRS` reads of [ERRSELR_EL1](AArch64-errselr_el1.md) at EL1 using AArch64 to EL2.

| ERRSELR_EL1 | Meaning |
| --- | --- |
| 0b0 | `MRS` reads of [ERRSELR_EL1](AArch64-errselr_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MRS` reads of [ERRSELR_EL1](AArch64-errselr_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |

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

#### ERRIDR_EL1, bit [40] when FEAT_RAS is implemented

Trap `MRS` reads of [ERRIDR_EL1](AArch64-erridr_el1.md) at EL1 using AArch64 to EL2.

| ERRIDR_EL1 | Meaning |
| --- | --- |
| 0b0 | `MRS` reads of [ERRIDR_EL1](AArch64-erridr_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MRS` reads of [ERRIDR_EL1](AArch64-erridr_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |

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

#### ICC_IGRPENn_EL1, bit [39] when GICv3 is implemented or FEAT_GCIE_LEGACY is implemented

Trap `MRS` reads of ICC_IGRPEN\<n\>_EL1 at EL1 using AArch64 to EL2.

| ICC_IGRPENn_EL1 | Meaning |
| --- | --- |
| 0b0 | `MRS` reads of ICC_IGRPEN\<n\>_EL1 are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MRS` reads of ICC_IGRPEN\<n\>_EL1 at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### VBAR_EL1, bit [38]

Trap `MRS` reads of [VBAR_EL1](AArch64-vbar_el1.md) at EL1 using AArch64 to EL2.

| VBAR_EL1 | Meaning |
| --- | --- |
| 0b0 | `MRS` reads of [VBAR_EL1](AArch64-vbar_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MRS` reads of [VBAR_EL1](AArch64-vbar_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### TTBR1_EL1, bit [37]

Trap `MRS` or `MRRS` reads of [TTBR1_EL1](AArch64-ttbr1_el1.md) at EL1 using AArch64 to EL2.

| TTBR1_EL1 | Meaning |
| --- | --- |
| 0b0 | `MRS` and `MRRS` reads of [TTBR1_EL1](AArch64-ttbr1_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then unless the read generates a higher priority exception:<br>• `MRS` reads of [TTBR1_EL1](AArch64-ttbr1_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`.<br>• `MRRS` reads of [TTBR1_EL1](AArch64-ttbr1_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x14`. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### TTBR0_EL1, bit [36]

Trap `MRS` or `MRRS` reads of [TTBR0_EL1](AArch64-ttbr0_el1.md) at EL1 using AArch64 to EL2.

| TTBR0_EL1 | Meaning |
| --- | --- |
| 0b0 | `MRS` and `MRRS` reads of [TTBR0_EL1](AArch64-ttbr0_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then unless the read generates a higher priority exception:<br>• `MRS` reads of [TTBR0_EL1](AArch64-ttbr0_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`.<br>• `MRRS` reads of [TTBR0_EL1](AArch64-ttbr0_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x14`. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### TPIDR_EL0, bit [35]

Trap `MRS` reads of [TPIDR_EL0](AArch64-tpidr_el0.md) at EL1 and EL0 using AArch64 and `MRC` reads of [TPIDRURW](AArch32-tpidrurw.md) at EL0 using AArch32 when EL1 is using AArch64 to EL2.

| TPIDR_EL0 | Meaning |
| --- | --- |
| 0b0 | `MRS` reads of [TPIDR_EL0](AArch64-tpidr_el0.md) at EL1 and EL0 using AArch64 and `MRC` reads of [TPIDRURW](AArch32-tpidrurw.md) at EL0 using AArch32 are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then unless the read generates a higher priority exception:<br>• `MRS` reads of [TPIDR_EL0](AArch64-tpidr_el0.md) at EL1 and EL0 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`.<br>• `MRC` reads of [TPIDRURW](AArch32-tpidrurw.md) at EL0 using AArch32 when EL1 is using AArch64 are trapped to EL2 and reported with EC syndrome value `0x03`. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### TPIDRRO_EL0, bit [34]

Trap `MRS` reads of [TPIDRRO_EL0](AArch64-tpidrro_el0.md) at EL1 and EL0 using AArch64 and `MRC` reads of [TPIDRURO](AArch32-tpidruro.md) at EL0 using AArch32 when EL1 is using AArch64 to EL2.

| TPIDRRO_EL0 | Meaning |
| --- | --- |
| 0b0 | `MRS` reads of [TPIDRRO_EL0](AArch64-tpidrro_el0.md) at EL1 and EL0 using AArch64 and `MRC` reads of [TPIDRURO](AArch32-tpidruro.md) at EL0 using AArch32 are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then unless the read generates a higher priority exception:<br>• `MRS` reads of [TPIDRRO_EL0](AArch64-tpidrro_el0.md) at EL1 and EL0 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`.<br>• `MRC` reads of [TPIDRURO](AArch32-tpidruro.md) at EL0 using AArch32 when EL1 is using AArch64 are trapped to EL2 and reported with EC syndrome value `0x03`. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### TPIDR_EL1, bit [33]

Trap `MRS` reads of [TPIDR_EL1](AArch64-tpidr_el1.md) at EL1 using AArch64 to EL2.

| TPIDR_EL1 | Meaning |
| --- | --- |
| 0b0 | `MRS` reads of [TPIDR_EL1](AArch64-tpidr_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MRS` reads of [TPIDR_EL1](AArch64-tpidr_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### TCR_EL1, bit [32]

Trap `MRS` reads at EL1 using AArch64 of any of the following AArch64 System registers to EL2:

- [TCR_EL1](AArch64-tcr_el1.md).
- [TCR2_EL1](AArch64-tcr2_el1.md), if FEAT_TCR2 is implemented.

| TCR_EL1 | Meaning |
| --- | --- |
| 0b0 | `MRS` reads of the specified System registers are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MRS` reads at EL1 using AArch64 of any of the specified System registers are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### SCXTNUM_EL0, bit [31] when FEAT_CSV2_2 is implemented or FEAT_CSV2_1p2 is implemented

Trap `MRS` reads of [SCXTNUM_EL0](AArch64-scxtnum_el0.md) at EL1 and EL0 using AArch64 to EL2.

| SCXTNUM_EL0 | Meaning |
| --- | --- |
| 0b0 | `MRS` reads of [SCXTNUM_EL0](AArch64-scxtnum_el0.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MRS` reads of [SCXTNUM_EL0](AArch64-scxtnum_el0.md) at EL1 and EL0 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### SCXTNUM_EL1, bit [30] when FEAT_CSV2_2 is implemented or FEAT_CSV2_1p2 is implemented

Trap `MRS` reads of [SCXTNUM_EL1](AArch64-scxtnum_el1.md) at EL1 using AArch64 to EL2.

| SCXTNUM_EL1 | Meaning |
| --- | --- |
| 0b0 | `MRS` reads of [SCXTNUM_EL1](AArch64-scxtnum_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MRS` reads of [SCXTNUM_EL1](AArch64-scxtnum_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### SCTLR_EL1, bit [29]

Trap `MRS` reads at EL1 using AArch64 of any of the following AArch64 System registers to EL2:

- [SCTLR_EL1](AArch64-sctlr_el1.md).
- [SCTLR2_EL1](AArch64-sctlr2_el1.md), if FEAT_SCTLR2 is implemented.

| SCTLR_EL1 | Meaning |
| --- | --- |
| 0b0 | `MRS` reads of the specified System registers are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MRS` reads at EL1 using AArch64 of any of the specified System registers are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### REVIDR_EL1, bit [28]

Trap `MRS` reads of [REVIDR_EL1](AArch64-revidr_el1.md) at EL1 using AArch64 to EL2.

| REVIDR_EL1 | Meaning |
| --- | --- |
| 0b0 | `MRS` reads of [REVIDR_EL1](AArch64-revidr_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MRS` reads of [REVIDR_EL1](AArch64-revidr_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### PAR_EL1, bit [27]

Trap `MRS` or `MRRS` reads of [PAR_EL1](AArch64-par_el1.md) at EL1 using AArch64 to EL2.

| PAR_EL1 | Meaning |
| --- | --- |
| 0b0 | `MRS` and `MRRS` reads of [PAR_EL1](AArch64-par_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then unless the read generates a higher priority exception:<br>• `MRS` reads of [PAR_EL1](AArch64-par_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`.<br>• `MRRS` reads of [PAR_EL1](AArch64-par_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x14`. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### MPIDR_EL1, bit [26]

Trap `MRS` reads of [MPIDR_EL1](AArch64-mpidr_el1.md) at EL1 using AArch64 to EL2.

| MPIDR_EL1 | Meaning |
| --- | --- |
| 0b0 | `MRS` reads of [MPIDR_EL1](AArch64-mpidr_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MRS` reads of [MPIDR_EL1](AArch64-mpidr_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### MIDR_EL1, bit [25]

Trap `MRS` reads of [MIDR_EL1](AArch64-midr_el1.md) at EL1 using AArch64 to EL2.

| MIDR_EL1 | Meaning |
| --- | --- |
| 0b0 | `MRS` reads of [MIDR_EL1](AArch64-midr_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MRS` reads of [MIDR_EL1](AArch64-midr_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### MAIR_EL1, bit [24]

Trap `MRS` reads of [MAIR_EL1](AArch64-mair_el1.md) at EL1 using AArch64 to EL2.

| MAIR_EL1 | Meaning |
| --- | --- |
| 0b0 | `MRS` reads of [MAIR_EL1](AArch64-mair_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MRS` reads of [MAIR_EL1](AArch64-mair_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### LORSA_EL1, bit [23] when FEAT_LOR is implemented

Trap `MRS` reads of [LORSA_EL1](AArch64-lorsa_el1.md) at EL1 using AArch64 to EL2.

| LORSA_EL1 | Meaning |
| --- | --- |
| 0b0 | `MRS` reads of [LORSA_EL1](AArch64-lorsa_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MRS` reads of [LORSA_EL1](AArch64-lorsa_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### LORN_EL1, bit [22] when FEAT_LOR is implemented

Trap `MRS` reads of [LORN_EL1](AArch64-lorn_el1.md) at EL1 using AArch64 to EL2.

| LORN_EL1 | Meaning |
| --- | --- |
| 0b0 | `MRS` reads of [LORN_EL1](AArch64-lorn_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MRS` reads of [LORN_EL1](AArch64-lorn_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### LORID_EL1, bit [21] when FEAT_LOR is implemented

Trap `MRS` reads of [LORID_EL1](AArch64-lorid_el1.md) at EL1 using AArch64 to EL2.

| LORID_EL1 | Meaning |
| --- | --- |
| 0b0 | `MRS` reads of [LORID_EL1](AArch64-lorid_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MRS` reads of [LORID_EL1](AArch64-lorid_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### LOREA_EL1, bit [20] when FEAT_LOR is implemented

Trap `MRS` reads of [LOREA_EL1](AArch64-lorea_el1.md) at EL1 using AArch64 to EL2.

| LOREA_EL1 | Meaning |
| --- | --- |
| 0b0 | `MRS` reads of [LOREA_EL1](AArch64-lorea_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MRS` reads of [LOREA_EL1](AArch64-lorea_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### LORC_EL1, bit [19] when FEAT_LOR is implemented

Trap `MRS` reads of [LORC_EL1](AArch64-lorc_el1.md) at EL1 using AArch64 to EL2.

| LORC_EL1 | Meaning |
| --- | --- |
| 0b0 | `MRS` reads of [LORC_EL1](AArch64-lorc_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MRS` reads of [LORC_EL1](AArch64-lorc_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### ISR_EL1, bit [18]

Trap `MRS` reads of [ISR_EL1](AArch64-isr_el1.md) at EL1 using AArch64 to EL2.

| ISR_EL1 | Meaning |
| --- | --- |
| 0b0 | `MRS` reads of [ISR_EL1](AArch64-isr_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MRS` reads of [ISR_EL1](AArch64-isr_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### FAR_EL1, bit [17]

Trap `MRS` reads of [FAR_EL1](AArch64-far_el1.md) at EL1 using AArch64 to EL2.

| FAR_EL1 | Meaning |
| --- | --- |
| 0b0 | `MRS` reads of [FAR_EL1](AArch64-far_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MRS` reads of [FAR_EL1](AArch64-far_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### ESR_EL1, bit [16]

Trap `MRS` reads of [ESR_EL1](AArch64-esr_el1.md) at EL1 using AArch64 to EL2.

| ESR_EL1 | Meaning |
| --- | --- |
| 0b0 | `MRS` reads of [ESR_EL1](AArch64-esr_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MRS` reads of [ESR_EL1](AArch64-esr_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### DCZID_EL0, bit [15]

Trap `MRS` reads of [DCZID_EL0](AArch64-dczid_el0.md) at EL1 and EL0 using AArch64 to EL2.

| DCZID_EL0 | Meaning |
| --- | --- |
| 0b0 | `MRS` reads of [DCZID_EL0](AArch64-dczid_el0.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MRS` reads of [DCZID_EL0](AArch64-dczid_el0.md) at EL1 and EL0 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### CTR_EL0, bit [14]

Trap `MRS` reads of [CTR_EL0](AArch64-ctr_el0.md) at EL1 and EL0 using AArch64 to EL2.

| CTR_EL0 | Meaning |
| --- | --- |
| 0b0 | `MRS` reads of [CTR_EL0](AArch64-ctr_el0.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MRS` reads of [CTR_EL0](AArch64-ctr_el0.md) at EL1 and EL0 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### CSSELR_EL1, bit [13]

Trap `MRS` reads of [CSSELR_EL1](AArch64-csselr_el1.md) at EL1 using AArch64 to EL2.

| CSSELR_EL1 | Meaning |
| --- | --- |
| 0b0 | `MRS` reads of [CSSELR_EL1](AArch64-csselr_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MRS` reads of [CSSELR_EL1](AArch64-csselr_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### CPACR_EL1, bit [12]

Trap `MRS` reads of [CPACR_EL1](AArch64-cpacr_el1.md) at EL1 using AArch64 to EL2.

| CPACR_EL1 | Meaning |
| --- | --- |
| 0b0 | `MRS` reads of [CPACR_EL1](AArch64-cpacr_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MRS` reads of [CPACR_EL1](AArch64-cpacr_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### CONTEXTIDR_EL1, bit [11]

Trap `MRS` reads of [CONTEXTIDR_EL1](AArch64-contextidr_el1.md) at EL1 using AArch64 to EL2.

| CONTEXTIDR_EL1 | Meaning |
| --- | --- |
| 0b0 | `MRS` reads of [CONTEXTIDR_EL1](AArch64-contextidr_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MRS` reads of [CONTEXTIDR_EL1](AArch64-contextidr_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### CLIDR_EL1, bit [10]

Trap `MRS` reads of [CLIDR_EL1](AArch64-clidr_el1.md) at EL1 using AArch64 to EL2.

| CLIDR_EL1 | Meaning |
| --- | --- |
| 0b0 | `MRS` reads of [CLIDR_EL1](AArch64-clidr_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MRS` reads of [CLIDR_EL1](AArch64-clidr_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### CCSIDR_EL1, bit [9]

Trap `MRS` reads of [CCSIDR_EL1](AArch64-ccsidr_el1.md) at EL1 using AArch64 to EL2.

| CCSIDR_EL1 | Meaning |
| --- | --- |
| 0b0 | `MRS` reads of [CCSIDR_EL1](AArch64-ccsidr_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MRS` reads of [CCSIDR_EL1](AArch64-ccsidr_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### APIBKey, bit [8] when FEAT_PAuth is implemented

Trap `MRS` reads at EL1 using AArch64 of any of the following AArch64 System registers to EL2:

- [APIBKeyHi_EL1](AArch64-apibkeyhi_el1.md).
- [APIBKeyLo_EL1](AArch64-apibkeylo_el1.md).

| APIBKey | Meaning |
| --- | --- |
| 0b0 | `MRS` reads of the specified System registers are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MRS` reads at EL1 using AArch64 of any of the specified System registers are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### APIAKey, bit [7] when FEAT_PAuth is implemented

Trap `MRS` reads at EL1 using AArch64 of any of the following AArch64 System registers to EL2:

- [APIAKeyHi_EL1](AArch64-apiakeyhi_el1.md).
- [APIAKeyLo_EL1](AArch64-apiakeylo_el1.md).

| APIAKey | Meaning |
| --- | --- |
| 0b0 | `MRS` reads of the specified System registers are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MRS` reads at EL1 using AArch64 of any of the specified System registers are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### APGAKey, bit [6] when FEAT_PAuth is implemented

Trap `MRS` reads at EL1 using AArch64 of any of the following AArch64 System registers to EL2:

- [APGAKeyHi_EL1](AArch64-apgakeyhi_el1.md).
- [APGAKeyLo_EL1](AArch64-apgakeylo_el1.md).

| APGAKey | Meaning |
| --- | --- |
| 0b0 | `MRS` reads of the specified System registers are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MRS` reads at EL1 using AArch64 of any of the specified System registers are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### APDBKey, bit [5] when FEAT_PAuth is implemented

Trap `MRS` reads at EL1 using AArch64 of any of the following AArch64 System registers to EL2:

- [APDBKeyHi_EL1](AArch64-apdbkeyhi_el1.md).
- [APDBKeyLo_EL1](AArch64-apdbkeylo_el1.md).

| APDBKey | Meaning |
| --- | --- |
| 0b0 | `MRS` reads of the specified System registers are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MRS` reads at EL1 using AArch64 of any of the specified System registers are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### APDAKey, bit [4] when FEAT_PAuth is implemented

Trap `MRS` reads at EL1 using AArch64 of any of the following AArch64 System registers to EL2:

- [APDAKeyHi_EL1](AArch64-apdakeyhi_el1.md).
- [APDAKeyLo_EL1](AArch64-apdakeylo_el1.md).

| APDAKey | Meaning |
| --- | --- |
| 0b0 | `MRS` reads of the specified System registers are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MRS` reads at EL1 using AArch64 of any of the specified System registers are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### AMAIR_EL1, bit [3]

Trap `MRS` reads of [AMAIR_EL1](AArch64-amair_el1.md) at EL1 using AArch64 to EL2.

| AMAIR_EL1 | Meaning |
| --- | --- |
| 0b0 | `MRS` reads of [AMAIR_EL1](AArch64-amair_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MRS` reads of [AMAIR_EL1](AArch64-amair_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### AIDR_EL1, bit [2]

Trap `MRS` reads of [AIDR_EL1](AArch64-aidr_el1.md) at EL1 using AArch64 to EL2.

| AIDR_EL1 | Meaning |
| --- | --- |
| 0b0 | `MRS` reads of [AIDR_EL1](AArch64-aidr_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MRS` reads of [AIDR_EL1](AArch64-aidr_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### AFSR1_EL1, bit [1]

Trap `MRS` reads of [AFSR1_EL1](AArch64-afsr1_el1.md) at EL1 using AArch64 to EL2.

| AFSR1_EL1 | Meaning |
| --- | --- |
| 0b0 | `MRS` reads of [AFSR1_EL1](AArch64-afsr1_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MRS` reads of [AFSR1_EL1](AArch64-afsr1_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### AFSR0_EL1, bit [0]

Trap `MRS` reads of [AFSR0_EL1](AArch64-afsr0_el1.md) at EL1 using AArch64 to EL2.

| AFSR0_EL1 | Meaning |
| --- | --- |
| 0b0 | `MRS` reads of [AFSR0_EL1](AArch64-afsr0_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MRS` reads of [AFSR0_EL1](AArch64-afsr0_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, HFGRTR_EL2
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0001, CRm = 0b0001, op2 = 0b100)`

```asl
if !(IsFeatureImplemented(FEAT_FGT) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().FGTEn == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} then
        X{64}(t) = NVMem(0x1B8);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && SCR_EL3().FGTEn == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = HFGRTR_EL2();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = HFGRTR_EL2();
end;
```

```asm
MSR HFGRTR_EL2, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0001, CRm = 0b0001, op2 = 0b100)`

```asl
if !(IsFeatureImplemented(FEAT_FGT) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().FGTEn == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} then
        NVMem(0x1B8) = X{64}(t);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && SCR_EL3().FGTEn == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        HFGRTR_EL2() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    HFGRTR_EL2() = X{64}(t);
end;
```
