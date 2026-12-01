# HDFGWTR2_EL2 — Hypervisor Debug Fine-Grained Write Trap Register 2

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-hdfgwtr2_el2.html)

Provides controls for traps of `MSR` and `MCR` writes of debug, trace, PMU, and Statistical Profiling System registers.

### Configuration

This register is present only when FEAT_FGT2 is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to HDFGWTR2_EL2 are **UNDEFINED**.

If EL2 is not implemented, this register is **RES0** from EL3.

### Attributes

HDFGWTR2_EL2 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:25]` | RES0 |
| `[24]` | nPMBMAR_EL1 |
| `[23]` | nMDSTEPOP_EL1 |
| `[22]` | nTRBMPAM_EL1 |
| `[21]` | nPMZR_EL0 |
| `[20]` | nTRCITECR_EL1 |
| `[19]` | nPMSDSFR_EL1 |
| `[18:17]` | RES0 |
| `[16]` | nSPMSCR_EL1 |
| `[15]` | nSPMACCESSR_EL1 |
| `[14]` | nSPMCR_EL0 |
| `[13]` | nSPMOVS |
| `[12]` | nSPMINTEN |
| `[11]` | nSPMCNTEN |
| `[10]` | nSPMSELR_EL0 |
| `[9]` | nSPMEVTYPERn_EL0 |
| `[8]` | nSPMEVCNTRn_EL0 |
| `[7]` | nPMSSCR_EL1 |
| `[6]` | RES0 |
| `[5]` | nMDSELR_EL1 |
| `[4]` | nPMUACR_EL1 |
| `[3]` | nPMICFILTR_EL0 |
| `[2]` | nPMICNTR_EL0 |
| `[1]` | RES0 |
| `[0]` | nPMECR_EL1 |

#### Bits [63:25]

Reserved, **RES0**.

#### nPMBMAR_EL1, bit [24] when FEAT_SPE_nVM is implemented

Trap `MSR` writes of [PMBMAR_EL1](AArch64-pmbmar_el1.md) at EL1 using AArch64 to EL2.

| nPMBMAR_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, then `MSR` writes of [PMBMAR_EL1](AArch64-pmbmar_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |
| 0b1 | `MSR` writes of [PMBMAR_EL1](AArch64-pmbmar_el1.md) are not trapped by this mechanism. |

This field is ignored by the PE and treated as zero when all of the following are true:

- EL3 is implemented.
- [SCR_EL3](AArch64-scr_el3.md).FGTEn2 == 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### nMDSTEPOP_EL1, bit [23] when FEAT_STEP2 is implemented

Trap `MSR` writes of [MDSTEPOP_EL1](AArch64-mdstepop_el1.md) at EL1 using AArch64 to EL2.

| nMDSTEPOP_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, then `MSR` writes of [MDSTEPOP_EL1](AArch64-mdstepop_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |
| 0b1 | `MSR` writes of [MDSTEPOP_EL1](AArch64-mdstepop_el1.md) are not trapped by this mechanism. |

This field is ignored by the PE and treated as zero when all of the following are true:

- EL3 is implemented.
- [SCR_EL3](AArch64-scr_el3.md).FGTEn2 == 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### nTRBMPAM_EL1, bit [22] when FEAT_TRBE_MPAM is implemented

Trap `MSR` writes of [TRBMPAM_EL1](AArch64-trbmpam_el1.md) at EL1 using AArch64 to EL2.

| nTRBMPAM_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, then `MSR` writes of [TRBMPAM_EL1](AArch64-trbmpam_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |
| 0b1 | `MSR` writes of [TRBMPAM_EL1](AArch64-trbmpam_el1.md) are not trapped by this mechanism. |

This field is ignored by the PE and treated as zero when all of the following are true:

- EL3 is implemented.
- [SCR_EL3](AArch64-scr_el3.md).FGTEn2 == 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### nPMZR_EL0, bit [21] when FEAT_PMUv3p9 is implemented

Trap `MSR` writes of [PMZR_EL0](AArch64-pmzr_el0.md) at EL1 and EL0 using AArch64 to EL2.

| nPMZR_EL0 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, and the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}, then `MSR` writes of [PMZR_EL0](AArch64-pmzr_el0.md) at EL1 and EL0 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |
| 0b1 | `MSR` writes of [PMZR_EL0](AArch64-pmzr_el0.md) are not trapped by this mechanism. |

This field is ignored by the PE and treated as zero when all of the following are true:

- EL3 is implemented.
- [SCR_EL3](AArch64-scr_el3.md).FGTEn2 == 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### nTRCITECR_EL1, bit [20] when FEAT_ITE is implemented

Trap `MSR` writes of [TRCITECR_EL1](AArch64-trcitecr_el1.md) at EL1 using AArch64 to EL2.

| nTRCITECR_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, then `MSR` writes of [TRCITECR_EL1](AArch64-trcitecr_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |
| 0b1 | `MSR` writes of [TRCITECR_EL1](AArch64-trcitecr_el1.md) are not trapped by this mechanism. |

This field is ignored by the PE and treated as zero when all of the following are true:

- EL3 is implemented.
- [SCR_EL3](AArch64-scr_el3.md).FGTEn2 == 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### nPMSDSFR_EL1, bit [19] when FEAT_SPE_FDS is implemented

Trap `MSR` writes of [PMSDSFR_EL1](AArch64-pmsdsfr_el1.md) at EL1 using AArch64 to EL2.

| nPMSDSFR_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, then `MSR` writes of [PMSDSFR_EL1](AArch64-pmsdsfr_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |
| 0b1 | `MSR` writes of [PMSDSFR_EL1](AArch64-pmsdsfr_el1.md) are not trapped by this mechanism. |

This field is ignored by the PE and treated as zero when all of the following are true:

- EL3 is implemented.
- [SCR_EL3](AArch64-scr_el3.md).FGTEn2 == 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [18:17]

Reserved, **RES0**.

#### nSPMSCR_EL1, bit [16] when FEAT_SPMU is implemented

Trap `MSR` writes of [SPMSCR_EL1](AArch64-spmscr_el1.md) at EL1 using AArch64 to EL2.

| nSPMSCR_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, then `MSR` writes of [SPMSCR_EL1](AArch64-spmscr_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |
| 0b1 | `MSR` writes of [SPMSCR_EL1](AArch64-spmscr_el1.md) are not trapped by this mechanism. |

This field is ignored by the PE and treated as zero when all of the following are true:

- EL3 is implemented.
- [SCR_EL3](AArch64-scr_el3.md).FGTEn2 == 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### nSPMACCESSR_EL1, bit [15] when FEAT_SPMU is implemented

Trap `MSR` writes of [SPMACCESSR_EL1](AArch64-spmaccessr_el1.md) at EL1 using AArch64 to EL2.

| nSPMACCESSR_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, then `MSR` writes of [SPMACCESSR_EL1](AArch64-spmaccessr_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |
| 0b1 | `MSR` writes of [SPMACCESSR_EL1](AArch64-spmaccessr_el1.md) are not trapped by this mechanism. |

This field is ignored by the PE and treated as zero when all of the following are true:

- EL3 is implemented.
- [SCR_EL3](AArch64-scr_el3.md).FGTEn2 == 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### nSPMCR_EL0, bit [14] when FEAT_SPMU is implemented

Trap `MSR` writes of [SPMCR_EL0](AArch64-spmcr_el0.md) at EL1 and EL0 using AArch64 to EL2.

| nSPMCR_EL0 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, and the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}, then `MSR` writes of [SPMCR_EL0](AArch64-spmcr_el0.md) at EL1 and EL0 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |
| 0b1 | `MSR` writes of [SPMCR_EL0](AArch64-spmcr_el0.md) are not trapped by this mechanism. |

This field is ignored by the PE and treated as zero when all of the following are true:

- EL3 is implemented.
- [SCR_EL3](AArch64-scr_el3.md).FGTEn2 == 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### nSPMOVS, bit [13] when FEAT_SPMU is implemented

Trap `MSR` writes at EL1 and EL0 using AArch64 of any of the following AArch64 System registers to EL2:

- [SPMOVSCLR_EL0](AArch64-spmovsclr_el0.md).
- [SPMOVSSET_EL0](AArch64-spmovsset_el0.md).

| nSPMOVS | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, and the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}, then `MSR` writes at EL1 and EL0 using AArch64 of any of the specified System registers are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |
| 0b1 | `MSR` writes of the specified System registers are not trapped by this mechanism. |

This field is ignored by the PE and treated as zero when all of the following are true:

- EL3 is implemented.
- [SCR_EL3](AArch64-scr_el3.md).FGTEn2 == 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### nSPMINTEN, bit [12] when FEAT_SPMU is implemented

Trap `MSR` writes at EL1 using AArch64 of any of the following AArch64 System registers to EL2:

- [SPMINTENCLR_EL1](AArch64-spmintenclr_el1.md).
- [SPMINTENSET_EL1](AArch64-spmintenset_el1.md).

| nSPMINTEN | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, then `MSR` writes at EL1 using AArch64 of any of the specified System registers are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |
| 0b1 | `MSR` writes of the specified System registers are not trapped by this mechanism. |

This field is ignored by the PE and treated as zero when all of the following are true:

- EL3 is implemented.
- [SCR_EL3](AArch64-scr_el3.md).FGTEn2 == 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### nSPMCNTEN, bit [11] when FEAT_SPMU is implemented

Trap `MSR` writes at EL1 and EL0 using AArch64 of any of the following AArch64 System registers to EL2:

- [SPMCNTENCLR_EL0](AArch64-spmcntenclr_el0.md).
- [SPMCNTENSET_EL0](AArch64-spmcntenset_el0.md).

| nSPMCNTEN | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, and the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}, then `MSR` writes at EL1 and EL0 using AArch64 of any of the specified System registers are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |
| 0b1 | `MSR` writes of the specified System registers are not trapped by this mechanism. |

This field is ignored by the PE and treated as zero when all of the following are true:

- EL3 is implemented.
- [SCR_EL3](AArch64-scr_el3.md).FGTEn2 == 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### nSPMSELR_EL0, bit [10] when FEAT_SPMU is implemented

Trap `MSR` writes of [SPMSELR_EL0](AArch64-spmselr_el0.md) at EL1 and EL0 using AArch64 to EL2.

| nSPMSELR_EL0 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, and the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}, then `MSR` writes of [SPMSELR_EL0](AArch64-spmselr_el0.md) at EL1 and EL0 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |
| 0b1 | `MSR` writes of [SPMSELR_EL0](AArch64-spmselr_el0.md) are not trapped by this mechanism. |

This field is ignored by the PE and treated as zero when all of the following are true:

- EL3 is implemented.
- [SCR_EL3](AArch64-scr_el3.md).FGTEn2 == 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### nSPMEVTYPERn_EL0, bit [9] when FEAT_SPMU is implemented

Trap `MSR` writes at EL1 and EL0 using AArch64 of any of the following AArch64 System registers to EL2:

- [SPMEVTYPER\<n\>_EL0](AArch64-spmevtypern_el0.md).
- [SPMEVFILTR\<n\>_EL0](AArch64-spmevfiltrn_el0.md).
- [SPMEVFILT2R\<n\>_EL0](AArch64-spmevfilt2rn_el0.md).

| nSPMEVTYPERn_EL0 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, and the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}, then `MSR` writes at EL1 and EL0 using AArch64 of any of the specified System registers are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |
| 0b1 | `MSR` writes of the specified System registers are not trapped by this mechanism. |

This field is ignored by the PE and treated as zero when all of the following are true:

- EL3 is implemented.
- [SCR_EL3](AArch64-scr_el3.md).FGTEn2 == 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### nSPMEVCNTRn_EL0, bit [8] when FEAT_SPMU is implemented

Trap `MSR` writes at EL1 and EL0 using AArch64 of any of the following AArch64 System registers to EL2:

- [SPMEVCNTR\<n\>_EL0](AArch64-spmevcntrn_el0.md).
- [SPMZR_EL0](AArch64-spmzr_el0.md).

| nSPMEVCNTRn_EL0 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, and the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}, then `MSR` writes at EL1 and EL0 using AArch64 of any of the specified System registers are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |
| 0b1 | `MSR` writes of the specified System registers are not trapped by this mechanism. |

This field is ignored by the PE and treated as zero when all of the following are true:

- EL3 is implemented.
- [SCR_EL3](AArch64-scr_el3.md).FGTEn2 == 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### nPMSSCR_EL1, bit [7] when FEAT_PMUv3_SS is implemented

Trap `MSR` writes of [PMSSCR_EL1](AArch64-pmsscr_el1.md) at EL1 using AArch64 to EL2.

| nPMSSCR_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, then `MSR` writes of [PMSSCR_EL1](AArch64-pmsscr_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |
| 0b1 | `MSR` writes of [PMSSCR_EL1](AArch64-pmsscr_el1.md) are not trapped by this mechanism. |

This field is ignored by the PE and treated as zero when all of the following are true:

- EL3 is implemented.
- [SCR_EL3](AArch64-scr_el3.md).FGTEn2 == 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bit [6]

Reserved, **RES0**.

#### nMDSELR_EL1, bit [5] when FEAT_Debugv8p9 is implemented

Trap `MSR` writes of [MDSELR_EL1](AArch64-mdselr_el1.md) at EL1 using AArch64 to EL2.

| nMDSELR_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, then `MSR` writes of [MDSELR_EL1](AArch64-mdselr_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |
| 0b1 | `MSR` writes of [MDSELR_EL1](AArch64-mdselr_el1.md) are not trapped by this mechanism. |

This field is ignored by the PE and treated as zero when all of the following are true:

- EL3 is implemented.
- [SCR_EL3](AArch64-scr_el3.md).FGTEn2 == 0.

It is **IMPLEMENTATION DEFINED** whether this field is implemented or is **RES0** when 16 or fewer breakpoints are implemented, 16 or fewer watchpoints are implemented, and [MDSELR_EL1](AArch64-mdselr_el1.md) is implemented as RAZ/WI.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### nPMUACR_EL1, bit [4] when FEAT_PMUv3p9 is implemented

Trap `MSR` writes of [PMUACR_EL1](AArch64-pmuacr_el1.md) at EL1 using AArch64 to EL2.

| nPMUACR_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, then `MSR` writes of [PMUACR_EL1](AArch64-pmuacr_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |
| 0b1 | `MSR` writes of [PMUACR_EL1](AArch64-pmuacr_el1.md) are not trapped by this mechanism. |

This field is ignored by the PE and treated as zero when all of the following are true:

- EL3 is implemented.
- [SCR_EL3](AArch64-scr_el3.md).FGTEn2 == 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### nPMICFILTR_EL0, bit [3] when FEAT_PMUv3_ICNTR is implemented

Trap `MSR` writes of [PMICFILTR_EL0](AArch64-pmicfiltr_el0.md) at EL1 and EL0 using AArch64 to EL2.

| nPMICFILTR_EL0 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, and the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}, then:<br>• `MSR` writes of [PMICFILTR_EL0](AArch64-pmicfiltr_el0.md) at EL1 and EL0 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception.<br>• [PMCNTENCLR_EL0](AArch64-pmcntenclr_el0.md).F0, [PMCNTENSET_EL0](AArch64-pmcntenset_el0.md).F0, [PMOVSCLR_EL0](AArch64-pmovsclr_el0.md).F0, and [PMOVSSET_EL0](AArch64-pmovsset_el0.md).F0 ignore writes at EL1 and EL0.<br>• [PMINTENCLR_EL1](AArch64-pmintenclr_el1.md).F0 and [PMINTENSET_EL1](AArch64-pmintenset_el1.md).F0 ignore writes at EL1. |
| 0b1 | `MSR` writes of [PMICFILTR_EL0](AArch64-pmicfiltr_el0.md) are not trapped by this mechanism. |

This field is ignored by the PE and treated as zero when all of the following are true:

- EL3 is implemented.
- [SCR_EL3](AArch64-scr_el3.md).FGTEn2 == 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### nPMICNTR_EL0, bit [2] when FEAT_PMUv3_ICNTR is implemented

Trap `MSR` writes of [PMICNTR_EL0](AArch64-pmicntr_el0.md) at EL1 and EL0 using AArch64 to EL2.

| nPMICNTR_EL0 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, and the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}, then:<br>• `MSR` writes of [PMICNTR_EL0](AArch64-pmicntr_el0.md) at EL1 and EL0 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception.<br>• [PMZR_EL0](AArch64-pmzr_el0.md).F0 ignores writes at EL1 and EL0. |
| 0b1 | `MSR` writes of [PMICNTR_EL0](AArch64-pmicntr_el0.md) are not trapped by this mechanism. |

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

#### nPMECR_EL1, bit [0] when FEAT_EBEP is implemented or FEAT_PMUv3_SS is implemented

Trap `MSR` writes of [PMECR_EL1](AArch64-pmecr_el1.md) at EL1 using AArch64 to EL2.

| nPMECR_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, then `MSR` writes of [PMECR_EL1](AArch64-pmecr_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |
| 0b1 | `MSR` writes of [PMECR_EL1](AArch64-pmecr_el1.md) are not trapped by this mechanism. |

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
MRS <Xt>, HDFGWTR2_EL2
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0011, CRm = 0b0001, op2 = 0b001)`

```asl
if !(IsFeatureImplemented(FEAT_FGT2) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().FGTEn2 == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} then
        X{64}(t) = NVMem(0x1B0);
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
        X{64}(t) = HDFGWTR2_EL2();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = HDFGWTR2_EL2();
end;
```

```asm
MSR HDFGWTR2_EL2, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0011, CRm = 0b0001, op2 = 0b001)`

```asl
if !(IsFeatureImplemented(FEAT_FGT2) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().FGTEn2 == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} then
        NVMem(0x1B0) = X{64}(t);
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
        HDFGWTR2_EL2() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    HDFGWTR2_EL2() = X{64}(t);
end;
```
