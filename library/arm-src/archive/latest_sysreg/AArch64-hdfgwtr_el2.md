# HDFGWTR_EL2 — Hypervisor Debug Fine-Grained Write Trap Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-hdfgwtr_el2.html)

Provides controls for traps of `MSR` and `MCR` writes of debug, trace, PMU, and Statistical Profiling System registers.

### Configuration

This register is present only when FEAT_FGT is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to HDFGWTR_EL2 are **UNDEFINED**.

If EL2 is not implemented, this register is **RES0** from EL3.

### Attributes

HDFGWTR_EL2 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63]` | RES0 |
| `[62]` | nPMSNEVFR_EL1 |
| `[61]` | nBRBDATA |
| `[60]` | nBRBCTL |
| `[59:58]` | RES0 |
| `[57]` | PMUSERENR_EL0 |
| `[56]` | TRBTRG_EL1 |
| `[55]` | TRBSR_EL1 |
| `[54]` | TRBPTR_EL1 |
| `[53]` | TRBMAR_EL1 |
| `[52]` | TRBLIMITR_EL1 |
| `[51]` | RES0 |
| `[50]` | TRBBASER_EL1 |
| `[49]` | TRFCR_EL1 |
| `[48]` | TRCVICTLR |
| `[47]` | RES0 |
| `[46]` | TRCSSCSRn |
| `[45]` | TRCSEQSTR |
| `[44]` | TRCPRGCTLR |
| `[43]` | RES0 |
| `[42]` | TRCOSLAR |
| `[41]` | TRCIMSPECn |
| `[40:38]` | RES0 |
| `[37]` | TRCCNTVRn |
| `[36]` | TRCCLAIM |
| `[35]` | TRCAUXCTLR |
| `[34]` | RES0 |
| `[33]` | TRC |
| `[32]` | PMSLATFR_EL1 |
| `[31]` | PMSIRR_EL1 |
| `[30]` | RES0 |
| `[29]` | PMSICR_EL1 |
| `[28]` | PMSFCR_EL1 |
| `[27]` | PMSEVFR_EL1 |
| `[26]` | PMSCR_EL1 |
| `[25]` | PMBSR_EL1 |
| `[24]` | PMBPTR_EL1 |
| `[23]` | PMBLIMITR_EL1 |
| `[22]` | RES0 |
| `[21]` | PMCR_EL0 |
| `[20]` | PMSWINC_EL0 |
| `[19]` | PMSELR_EL0 |
| `[18]` | PMOVS |
| `[17]` | PMINTEN |
| `[16]` | PMCNTEN |
| `[15]` | PMCCNTR_EL0 |
| `[14]` | PMCCFILTR_EL0 |
| `[13]` | PMEVTYPERn_EL0 |
| `[12]` | PMEVCNTRn_EL0 |
| `[11]` | OSDLR_EL1 |
| `[10]` | OSECCR_EL1 |
| `[9]` | RES0 |
| `[8]` | OSLAR_EL1 |
| `[7]` | DBGPRCR_EL1 |
| `[6]` | RES0 |
| `[5]` | DBGCLAIM |
| `[4]` | MDSCR_EL1 |
| `[3]` | DBGWVRn_EL1 |
| `[2]` | DBGWCRn_EL1 |
| `[1]` | DBGBVRn_EL1 |
| `[0]` | DBGBCRn_EL1 |

#### Bit [63]

Reserved, **RES0**.

#### nPMSNEVFR_EL1, bit [62] when FEAT_SPE_FnE is implemented

Trap `MSR` writes of [PMSNEVFR_EL1](AArch64-pmsnevfr_el1.md) at EL1 using AArch64 to EL2.

| nPMSNEVFR_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MSR` writes of [PMSNEVFR_EL1](AArch64-pmsnevfr_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |
| 0b1 | `MSR` writes of [PMSNEVFR_EL1](AArch64-pmsnevfr_el1.md) are not trapped by this mechanism. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### nBRBDATA, bit [61] when FEAT_BRBE is implemented

Trap `MSR` writes at EL1 using AArch64 of any of the following AArch64 System registers to EL2:

- [BRBINFINJ_EL1](AArch64-brbinfinj_el1.md).
- [BRBSRCINJ_EL1](AArch64-brbsrcinj_el1.md).
- [BRBTGTINJ_EL1](AArch64-brbtgtinj_el1.md).
- [BRBTS_EL1](AArch64-brbts_el1.md).

| nBRBDATA | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MSR` writes at EL1 using AArch64 of any of the specified System registers are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |
| 0b1 | `MSR` writes of the specified System registers are not trapped by this mechanism. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### nBRBCTL, bit [60] when FEAT_BRBE is implemented

Trap `MSR` writes at EL1 using AArch64 of any of the following AArch64 System registers to EL2:

- [BRBCR_EL1](AArch64-brbcr_el1.md).
- [BRBFCR_EL1](AArch64-brbfcr_el1.md).

| nBRBCTL | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MSR` writes at EL1 using AArch64 of any of the specified System registers are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |
| 0b1 | `MSR` writes of the specified System registers are not trapped by this mechanism. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [59:58]

Reserved, **RES0**.

#### PMUSERENR_EL0, bit [57] when FEAT_PMUv3 is implemented

Trap `MSR` writes of [PMUSERENR_EL0](AArch64-pmuserenr_el0.md) at EL1 using AArch64 to EL2.

| PMUSERENR_EL0 | Meaning |
| --- | --- |
| 0b0 | `MSR` writes of [PMUSERENR_EL0](AArch64-pmuserenr_el0.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MSR` writes of [PMUSERENR_EL0](AArch64-pmuserenr_el0.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TRBTRG_EL1, bit [56] when FEAT_TRBE is implemented

Trap `MSR` writes of [TRBTRG_EL1](AArch64-trbtrg_el1.md) at EL1 using AArch64 to EL2.

| TRBTRG_EL1 | Meaning |
| --- | --- |
| 0b0 | `MSR` writes of [TRBTRG_EL1](AArch64-trbtrg_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MSR` writes of [TRBTRG_EL1](AArch64-trbtrg_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TRBSR_EL1, bit [55] when FEAT_TRBE is implemented

Trap `MSR` writes of [TRBSR_EL1](AArch64-trbsr_el1.md) at EL1 using AArch64 to EL2.

| TRBSR_EL1 | Meaning |
| --- | --- |
| 0b0 | `MSR` writes of [TRBSR_EL1](AArch64-trbsr_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MSR` writes of [TRBSR_EL1](AArch64-trbsr_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TRBPTR_EL1, bit [54] when FEAT_TRBE is implemented

Trap `MSR` writes of [TRBPTR_EL1](AArch64-trbptr_el1.md) at EL1 using AArch64 to EL2.

| TRBPTR_EL1 | Meaning |
| --- | --- |
| 0b0 | `MSR` writes of [TRBPTR_EL1](AArch64-trbptr_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MSR` writes of [TRBPTR_EL1](AArch64-trbptr_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TRBMAR_EL1, bit [53] when FEAT_TRBE is implemented

Trap `MSR` writes of [TRBMAR_EL1](AArch64-trbmar_el1.md) at EL1 using AArch64 to EL2.

| TRBMAR_EL1 | Meaning |
| --- | --- |
| 0b0 | `MSR` writes of [TRBMAR_EL1](AArch64-trbmar_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MSR` writes of [TRBMAR_EL1](AArch64-trbmar_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TRBLIMITR_EL1, bit [52] when FEAT_TRBE is implemented

Trap `MSR` writes of [TRBLIMITR_EL1](AArch64-trblimitr_el1.md) at EL1 using AArch64 to EL2.

| TRBLIMITR_EL1 | Meaning |
| --- | --- |
| 0b0 | `MSR` writes of [TRBLIMITR_EL1](AArch64-trblimitr_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MSR` writes of [TRBLIMITR_EL1](AArch64-trblimitr_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bit [51]

Reserved, **RES0**.

#### TRBBASER_EL1, bit [50] when FEAT_TRBE is implemented

Trap `MSR` writes of [TRBBASER_EL1](AArch64-trbbaser_el1.md) at EL1 using AArch64 to EL2.

| TRBBASER_EL1 | Meaning |
| --- | --- |
| 0b0 | `MSR` writes of [TRBBASER_EL1](AArch64-trbbaser_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MSR` writes of [TRBBASER_EL1](AArch64-trbbaser_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TRFCR_EL1, bit [49] when FEAT_TRF is implemented

Trap `MSR` writes of [TRFCR_EL1](AArch64-trfcr_el1.md) at EL1 using AArch64 to EL2.

| TRFCR_EL1 | Meaning |
| --- | --- |
| 0b0 | `MSR` writes of [TRFCR_EL1](AArch64-trfcr_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MSR` writes of [TRFCR_EL1](AArch64-trfcr_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TRCVICTLR, bit [48] when (FEAT_ETE is implemented or FEAT_ETMv4 is implemented) and System register access to the trace unit registers is implemented

In an Armv9 implementation, trap `MSR` writes of [TRCVICTLR](AArch64-trcvictlr.md) at EL1 using AArch64 to EL2.

In an Armv8 implementation, trap `MSR` writes of ETM TRCVICTLR at EL1 using AArch64 to EL2.

| TRCVICTLR | Meaning |
| --- | --- |
| 0b0 | `MSR` writes of [TRCVICTLR](AArch64-trcvictlr.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MSR` writes of [TRCVICTLR](AArch64-trcvictlr.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bit [47]

Reserved, **RES0**.

#### TRCSSCSRn, bit [46] when (FEAT_ETE is implemented or FEAT_ETMv4 is implemented), NUM_TRACE_SINGLE_SHOT_COMPARATOR_CONTROLS > 0, and System register access to the trace unit registers is implemented

In an Armv9 implementation, trap `MSR` writes of [TRCSSCSR\<n\>](AArch64-trcsscsrn.md) at EL1 using AArch64 to EL2.

In an Armv8 implementation, trap `MSR` writes of ETM TRCSSCSR\<n\> at EL1 using AArch64 to EL2.

| TRCSSCSRn | Meaning |
| --- | --- |
| 0b0 | `MSR` writes of [TRCSSCSR\<n\>](AArch64-trcsscsrn.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MSR` writes of [TRCSSCSR\<n\>](AArch64-trcsscsrn.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |

If Single-shot Comparator n is not implemented, a write of [TRCSSCSR\<n\>](AArch64-trcsscsrn.md) is **UNDEFINED**.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TRCSEQSTR, bit [45] when (FEAT_ETE is implemented or FEAT_ETMv4 is implemented), NUM_TRACE_SEQUENCER_STATES != 0, and System register access to the trace unit registers is implemented

In an Armv9 implementation, trap `MSR` writes of [TRCSEQSTR](AArch64-trcseqstr.md) at EL1 using AArch64 to EL2.

In an Armv8 implementation, trap `MSR` writes of ETM TRCSEQSTR at EL1 using AArch64 to EL2.

| TRCSEQSTR | Meaning |
| --- | --- |
| 0b0 | `MSR` writes of [TRCSEQSTR](AArch64-trcseqstr.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MSR` writes of [TRCSEQSTR](AArch64-trcseqstr.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TRCPRGCTLR, bit [44] when (FEAT_ETE is implemented or FEAT_ETMv4 is implemented) and System register access to the trace unit registers is implemented

In an Armv9 implementation, trap `MSR` writes of [TRCPRGCTLR](AArch64-trcprgctlr.md) at EL1 using AArch64 to EL2.

In an Armv8 implementation, trap `MSR` writes of ETM TRCPRGCTLR at EL1 using AArch64 to EL2.

| TRCPRGCTLR | Meaning |
| --- | --- |
| 0b0 | `MSR` writes of [TRCPRGCTLR](AArch64-trcprgctlr.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MSR` writes of [TRCPRGCTLR](AArch64-trcprgctlr.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bit [43]

Reserved, **RES0**.

#### TRCOSLAR, bit [42] when FEAT_ETMv4 is implemented and System register access to the trace unit registers is implemented

In an Armv8 implementation, trap `MSR` writes of ETM TRCOSLAR at EL1 using AArch64 to EL2.

| TRCOSLAR | Meaning |
| --- | --- |
| 0b0 | `MSR` writes of ETM TRCOSLAR are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MSR` writes of ETM TRCOSLAR at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TRCIMSPECn, bit [41] when (FEAT_ETE is implemented or FEAT_ETMv4 is implemented) and System register access to the trace unit registers is implemented

In an Armv9 implementation, trap `MSR` writes of [TRCIMSPEC\<n\>](AArch64-trcimspecn.md) at EL1 using AArch64 to EL2.

In an Armv8 implementation, trap `MSR` writes of ETM TRCIMSPEC\<n\> at EL1 using AArch64 to EL2.

| TRCIMSPECn | Meaning |
| --- | --- |
| 0b0 | `MSR` writes of [TRCIMSPEC\<n\>](AArch64-trcimspecn.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MSR` writes of [TRCIMSPEC\<n\>](AArch64-trcimspecn.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |

TRCIMSPEC\<1-7\> are optional. If [TRCIMSPEC\<n\>](AArch64-trcimspecn.md) is not implemented, a write of [TRCIMSPEC\<n\>](AArch64-trcimspecn.md) is **UNDEFINED**.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [40:38]

Reserved, **RES0**.

#### TRCCNTVRn, bit [37] when (FEAT_ETE is implemented or FEAT_ETMv4 is implemented), NUM_TRACE_COUNTERS > 0, and System register access to the trace unit registers is implemented

In an Armv9 implementation, trap `MSR` writes of [TRCCNTVR\<n\>](AArch64-trccntvrn.md) at EL1 using AArch64 to EL2.

In an Armv8 implementation, trap `MSR` writes of ETM TRCCNTVR\<n\> at EL1 using AArch64 to EL2.

| TRCCNTVRn | Meaning |
| --- | --- |
| 0b0 | `MSR` writes of [TRCCNTVR\<n\>](AArch64-trccntvrn.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MSR` writes of [TRCCNTVR\<n\>](AArch64-trccntvrn.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |

If Counter n is not implemented, a write of [TRCCNTVR\<n\>](AArch64-trccntvrn.md) is **UNDEFINED**.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TRCCLAIM, bit [36] when (FEAT_ETE is implemented or FEAT_ETMv4 is implemented) and System register access to the trace unit registers is implemented

Trap `MSR` writes at EL1 using AArch64 of any of the following AArch64 System registers to EL2:

- In an Armv9 implementation: [TRCCLAIMCLR](AArch64-trcclaimclr.md) and [TRCCLAIMSET](AArch64-trcclaimset.md).
- In an Armv8 implementation: ETM TRCCLAIMCLR and ETM TRCCLAIMSET.

| TRCCLAIM | Meaning |
| --- | --- |
| 0b0 | `MSR` writes of the specified System registers are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MSR` writes at EL1 using AArch64 of any of the specified System registers are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TRCAUXCTLR, bit [35] when (FEAT_ETE is implemented or FEAT_ETMv4 is implemented) and System register access to the trace unit registers is implemented

In an Armv9 implementation, trap `MSR` writes of [TRCAUXCTLR](AArch64-trcauxctlr.md) at EL1 using AArch64 to EL2.

In an Armv8 implementation, trap `MSR` writes of ETM TRCAUXCTLR at EL1 using AArch64 to EL2.

| TRCAUXCTLR | Meaning |
| --- | --- |
| 0b0 | `MSR` writes of [TRCAUXCTLR](AArch64-trcauxctlr.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MSR` writes of [TRCAUXCTLR](AArch64-trcauxctlr.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bit [34]

Reserved, **RES0**.

#### TRC, bit [33] when (FEAT_ETE is implemented or FEAT_ETMv4 is implemented) and System register access to the trace unit registers is implemented

Trap `MSR` writes at EL1 using AArch64 of any of the following AArch64 System registers to EL2:

- In an Armv9 implementation:
  - [TRCACATR\<n\>](AArch64-trcacatrn.md).
  - [TRCACVR\<n\>](AArch64-trcacvrn.md).
  - [TRCBBCTLR](AArch64-trcbbctlr.md).
  - [TRCCCCTLR](AArch64-trcccctlr.md).
  - [TRCCIDCCTLR0](AArch64-trccidcctlr0.md).
  - [TRCCIDCCTLR1](AArch64-trccidcctlr1.md).
  - [TRCCIDCVR\<n\>](AArch64-trccidcvrn.md).
  - [TRCCNTCTLR\<n\>](AArch64-trccntctlrn.md).
  - [TRCCNTRLDVR\<n\>](AArch64-trccntrldvrn.md).
  - [TRCCONFIGR](AArch64-trcconfigr.md).
  - [TRCEVENTCTL0R](AArch64-trceventctl0r.md).
  - [TRCEVENTCTL1R](AArch64-trceventctl1r.md).
  - [TRCEXTINSELR\<n\>](AArch64-trcextinselrn.md).
  - [TRCQCTLR](AArch64-trcqctlr.md).
  - [TRCRSCTLR\<n\>](AArch64-trcrsctlrn.md).
  - [TRCRSR](AArch64-trcrsr.md).
  - [TRCSEQEVR\<n\>](AArch64-trcseqevrn.md).
  - [TRCSEQRSTEVR](AArch64-trcseqrstevr.md).
  - [TRCSSCCR\<n\>](AArch64-trcssccrn.md).
  - [TRCSSPCICR\<n\>](AArch64-trcsspcicrn.md).
  - [TRCSTALLCTLR](AArch64-trcstallctlr.md).
  - [TRCSYNCPR](AArch64-trcsyncpr.md).
  - [TRCTRACEIDR](AArch64-trctraceidr.md).
  - [TRCTSCTLR](AArch64-trctsctlr.md).
  - [TRCVIIECTLR](AArch64-trcviiectlr.md).
  - [TRCVIPCSSCTLR](AArch64-trcvipcssctlr.md).
  - [TRCVISSCTLR](AArch64-trcvissctlr.md).
  - [TRCVMIDCCTLR0](AArch64-trcvmidcctlr0.md).
  - [TRCVMIDCCTLR1](AArch64-trcvmidcctlr1.md).
  - [TRCVMIDCVR\<n\>](AArch64-trcvmidcvrn.md).
- In an Armv8 implementation:
  - ETM TRCACATR\<n\>.
  - ETM TRCACVR\<n\>.
  - ETM TRCBBCTLR.
  - ETM TRCCCCTLR.
  - ETM TRCCIDCCTLR0.
  - ETM TRCCIDCCTLR1.
  - ETM TRCCIDCVR\<n\>.
  - ETM TRCCNTCTLR\<n\>.
  - ETM TRCCNTRLDVR\<n\>.
  - ETM TRCCONFIGR.
  - ETM TRCEVENTCTL0R.
  - ETM TRCEVENTCTL1R.
  - ETM TRCEXTINSELR.
  - ETM TRCQCTLR.
  - ETM TRCRSCTLR\<n\>.
  - ETM TRCSEQEVR\<n\>.
  - ETM TRCSEQRSTEVR.
  - ETM TRCSSCCR\<n\>.
  - ETM TRCSSPCICR\<n\>.
  - ETM TRCSTALLCTLR.
  - ETM TRCSYNCPR.
  - ETM TRCTRACEIDR.
  - ETM TRCTSCTLR.
  - ETM TRCVIIECTLR.
  - ETM TRCVIPCSSCTLR.
  - ETM TRCVISSCTLR.
  - ETM TRCVMIDCCTLR0.
  - ETM TRCVMIDCCTLR1.
  - ETM TRCVMIDCVR\<n\>.

| TRC | Meaning |
| --- | --- |
| 0b0 | `MSR` writes of the specified System registers are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MSR` writes at EL1 using AArch64 of any of the specified System registers are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |

A write of an unimplemented register is **UNDEFINED**.

[TRCEXTINSELR\<n\>](AArch64-trcextinselrn.md) and [TRCRSR](AArch64-trcrsr.md) are implemented only if FEAT_ETE is implemented.

TRCEXTINSELR is implemented only if FEAT_ETE is not implemented and FEAT_ETMv4 is implemented.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### PMSLATFR_EL1, bit [32] when FEAT_SPE is implemented

Trap `MSR` writes of [PMSLATFR_EL1](AArch64-pmslatfr_el1.md) at EL1 using AArch64 to EL2.

| PMSLATFR_EL1 | Meaning |
| --- | --- |
| 0b0 | `MSR` writes of [PMSLATFR_EL1](AArch64-pmslatfr_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MSR` writes of [PMSLATFR_EL1](AArch64-pmslatfr_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### PMSIRR_EL1, bit [31] when FEAT_SPE is implemented

Trap `MSR` writes of [PMSIRR_EL1](AArch64-pmsirr_el1.md) at EL1 using AArch64 to EL2.

| PMSIRR_EL1 | Meaning |
| --- | --- |
| 0b0 | `MSR` writes of [PMSIRR_EL1](AArch64-pmsirr_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MSR` writes of [PMSIRR_EL1](AArch64-pmsirr_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bit [30]

Reserved, **RES0**.

#### PMSICR_EL1, bit [29] when FEAT_SPE is implemented

Trap `MSR` writes of [PMSICR_EL1](AArch64-pmsicr_el1.md) at EL1 using AArch64 to EL2.

| PMSICR_EL1 | Meaning |
| --- | --- |
| 0b0 | `MSR` writes of [PMSICR_EL1](AArch64-pmsicr_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MSR` writes of [PMSICR_EL1](AArch64-pmsicr_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### PMSFCR_EL1, bit [28] when FEAT_SPE is implemented

Trap `MSR` writes of [PMSFCR_EL1](AArch64-pmsfcr_el1.md) at EL1 using AArch64 to EL2.

| PMSFCR_EL1 | Meaning |
| --- | --- |
| 0b0 | `MSR` writes of [PMSFCR_EL1](AArch64-pmsfcr_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MSR` writes of [PMSFCR_EL1](AArch64-pmsfcr_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### PMSEVFR_EL1, bit [27] when FEAT_SPE is implemented

Trap `MSR` writes of [PMSEVFR_EL1](AArch64-pmsevfr_el1.md) at EL1 using AArch64 to EL2.

| PMSEVFR_EL1 | Meaning |
| --- | --- |
| 0b0 | `MSR` writes of [PMSEVFR_EL1](AArch64-pmsevfr_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MSR` writes of [PMSEVFR_EL1](AArch64-pmsevfr_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### PMSCR_EL1, bit [26] when FEAT_SPE is implemented

Trap `MSR` writes of [PMSCR_EL1](AArch64-pmscr_el1.md) at EL1 using AArch64 to EL2.

| PMSCR_EL1 | Meaning |
| --- | --- |
| 0b0 | `MSR` writes of [PMSCR_EL1](AArch64-pmscr_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MSR` writes of [PMSCR_EL1](AArch64-pmscr_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### PMBSR_EL1, bit [25] when FEAT_SPE is implemented

Trap `MSR` writes of [PMBSR_EL1](AArch64-pmbsr_el1.md) at EL1 using AArch64 to EL2.

| PMBSR_EL1 | Meaning |
| --- | --- |
| 0b0 | `MSR` writes of [PMBSR_EL1](AArch64-pmbsr_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MSR` writes of [PMBSR_EL1](AArch64-pmbsr_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### PMBPTR_EL1, bit [24] when FEAT_SPE is implemented

Trap `MSR` writes of [PMBPTR_EL1](AArch64-pmbptr_el1.md) at EL1 using AArch64 to EL2.

| PMBPTR_EL1 | Meaning |
| --- | --- |
| 0b0 | `MSR` writes of [PMBPTR_EL1](AArch64-pmbptr_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MSR` writes of [PMBPTR_EL1](AArch64-pmbptr_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### PMBLIMITR_EL1, bit [23] when FEAT_SPE is implemented

Trap `MSR` writes of [PMBLIMITR_EL1](AArch64-pmblimitr_el1.md) at EL1 using AArch64 to EL2.

| PMBLIMITR_EL1 | Meaning |
| --- | --- |
| 0b0 | `MSR` writes of [PMBLIMITR_EL1](AArch64-pmblimitr_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MSR` writes of [PMBLIMITR_EL1](AArch64-pmblimitr_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bit [22]

Reserved, **RES0**.

#### PMCR_EL0, bit [21] when FEAT_PMUv3 is implemented

Trap `MSR` writes of [PMCR_EL0](AArch64-pmcr_el0.md) at EL1 and EL0 using AArch64 and `MCR` writes of [PMCR](AArch32-pmcr.md) at EL0 using AArch32 when EL1 is using AArch64 to EL2.

| PMCR_EL0 | Meaning |
| --- | --- |
| 0b0 | `MSR` writes of [PMCR_EL0](AArch64-pmcr_el0.md) at EL1 and EL0 using AArch64 and `MCR` writes of [PMCR](AArch32-pmcr.md) at EL0 using AArch32 are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then unless the write generates a higher priority exception:<br>• `MSR` writes of [PMCR_EL0](AArch64-pmcr_el0.md) at EL1 and EL0 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`.<br>• `MCR` writes of [PMCR](AArch32-pmcr.md) at EL0 using AArch32 when EL1 is using AArch64 are trapped to EL2 and reported with EC syndrome value `0x03`. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### PMSWINC_EL0, bit [20] when FEAT_PMUv3 is implemented

Trap `MSR` writes of [PMSWINC_EL0](AArch64-pmswinc_el0.md) at EL1 and EL0 using AArch64 and `MCR` writes of [PMSWINC](AArch32-pmswinc.md) at EL0 using AArch32 when EL1 is using AArch64 to EL2.

| PMSWINC_EL0 | Meaning |
| --- | --- |
| 0b0 | `MSR` writes of [PMSWINC_EL0](AArch64-pmswinc_el0.md) at EL1 and EL0 using AArch64 and `MCR` writes of [PMSWINC](AArch32-pmswinc.md) at EL0 using AArch32 are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then unless the write generates a higher priority exception:<br>• `MSR` writes of [PMSWINC_EL0](AArch64-pmswinc_el0.md) at EL1 and EL0 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`.<br>• `MCR` writes of [PMSWINC](AArch32-pmswinc.md) at EL0 using AArch32 when EL1 is using AArch64 are trapped to EL2 and reported with EC syndrome value `0x03`. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### PMSELR_EL0, bit [19] when FEAT_PMUv3 is implemented

Trap `MSR` writes of [PMSELR_EL0](AArch64-pmselr_el0.md) at EL1 and EL0 using AArch64 and `MCR` writes of [PMSELR](AArch32-pmselr.md) at EL0 using AArch32 when EL1 is using AArch64 to EL2.

| PMSELR_EL0 | Meaning |
| --- | --- |
| 0b0 | `MSR` writes of [PMSELR_EL0](AArch64-pmselr_el0.md) at EL1 and EL0 using AArch64 and `MCR` writes of [PMSELR](AArch32-pmselr.md) at EL0 using AArch32 are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then unless the write generates a higher priority exception:<br>• `MSR` writes of [PMSELR_EL0](AArch64-pmselr_el0.md) at EL1 and EL0 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`.<br>• `MCR` writes of [PMSELR](AArch32-pmselr.md) at EL0 using AArch32 when EL1 is using AArch64 are trapped to EL2 and reported with EC syndrome value `0x03`. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### PMOVS, bit [18] when FEAT_PMUv3 is implemented

Trap `MSR` writes and `MCR` writes of any of the following System registers to EL2:

- At EL1 and EL0 using AArch64: [PMOVSCLR_EL0](AArch64-pmovsclr_el0.md) and [PMOVSSET_EL0](AArch64-pmovsset_el0.md).
- At EL0 using AArch32 when EL1 is using AArch64: [PMOVSR](AArch32-pmovsr.md) and [PMOVSSET](AArch32-pmovsset.md).

| PMOVS | Meaning |
| --- | --- |
| 0b0 | `MSR` writes at EL1 and EL0 using AArch64 and `MCR` writes at EL0 using AArch32 of the specified System registers are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then unless the write generates a higher priority exception:<br>• `MSR` writes at EL1 and EL0 using AArch64 of any of the specified AArch64 System registers are trapped to EL2 and reported with EC syndrome value `0x18`.<br>• `MCR` writes at EL0 using AArch32 when EL1 is using AArch64 of any of the specified AArch32 System registers are trapped to EL2 and reported with EC syndrome value `0x03`. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### PMINTEN, bit [17] when FEAT_PMUv3 is implemented

Trap `MSR` writes at EL1 using AArch64 of any of the following AArch64 System registers to EL2:

- [PMINTENCLR_EL1](AArch64-pmintenclr_el1.md).
- [PMINTENSET_EL1](AArch64-pmintenset_el1.md).

| PMINTEN | Meaning |
| --- | --- |
| 0b0 | `MSR` writes of the specified System registers are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MSR` writes at EL1 using AArch64 of any of the specified System registers are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### PMCNTEN, bit [16] when FEAT_PMUv3 is implemented

Trap `MSR` writes and `MCR` writes of any of the following System registers to EL2:

- At EL1 and EL0 using AArch64: [PMCNTENCLR_EL0](AArch64-pmcntenclr_el0.md) and [PMCNTENSET_EL0](AArch64-pmcntenset_el0.md).
- At EL0 using AArch32 when EL1 is using AArch64: [PMCNTENCLR](AArch32-pmcntenclr.md) and [PMCNTENSET](AArch32-pmcntenset.md).

| PMCNTEN | Meaning |
| --- | --- |
| 0b0 | `MSR` writes at EL1 and EL0 using AArch64 and `MCR` writes at EL0 using AArch32 of the specified System registers are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then unless the write generates a higher priority exception:<br>• `MSR` writes at EL1 and EL0 using AArch64 of any of the specified AArch64 System registers are trapped to EL2 and reported with EC syndrome value `0x18`.<br>• `MCR` writes at EL0 using AArch32 when EL1 is using AArch64 of any of the specified AArch32 System registers are trapped to EL2 and reported with EC syndrome value `0x03`. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### PMCCNTR_EL0, bit [15] when FEAT_PMUv3 is implemented

Trap `MSR` writes of [PMCCNTR_EL0](AArch64-pmccntr_el0.md) at EL1 and EL0 using AArch64 and `MCR` and `MCRR` writes of [PMCCNTR](AArch32-pmccntr.md) at EL0 using AArch32 when EL1 is using AArch64 to EL2.

| PMCCNTR_EL0 | Meaning |
| --- | --- |
| 0b0 | `MSR` writes of [PMCCNTR_EL0](AArch64-pmccntr_el0.md) at EL1 and EL0 using AArch64 and `MCR` and `MCRR` writes of [PMCCNTR](AArch32-pmccntr.md) at EL0 using AArch32 are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then unless the write generates a higher priority exception:<br>• `MSR` writes of [PMCCNTR_EL0](AArch64-pmccntr_el0.md) at EL1 and EL0 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`.<br>• `MCR` writes of [PMCCNTR](AArch32-pmccntr.md) at EL0 using AArch32 when EL1 is using AArch64 are trapped to EL2 and reported with EC syndrome value `0x03`.<br>• `MCRR` writes of [PMCCNTR](AArch32-pmccntr.md) at EL0 using AArch32 when EL1 is using AArch64 are trapped to EL2 and reported with EC syndrome value `0x04`. |

[PMCCNTR_EL0](AArch64-pmccntr_el0.md) can also be indirectly set to zero by a write of 1 to [PMCR_EL0](AArch64-pmcr_el0.md).C or [PMZR_EL0](AArch64-pmzr_el0.md).C in AArch64 state, or a write of 1 to [PMCR](AArch32-pmcr.md).C in AArch32 state. Setting this field to 1 has no effect on indirect writes to [PMCCNTR_EL0](AArch64-pmccntr_el0.md) using [PMCR_EL0](AArch64-pmcr_el0.md), [PMZR_EL0](AArch64-pmzr_el0.md), or [PMCR](AArch32-pmcr.md).

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### PMCCFILTR_EL0, bit [14] when FEAT_PMUv3 is implemented

Trap `MSR` writes of [PMCCFILTR_EL0](AArch64-pmccfiltr_el0.md) at EL1 and EL0 using AArch64 and `MCR` writes of [PMCCFILTR](AArch32-pmccfiltr.md) at EL0 using AArch32 when EL1 is using AArch64 to EL2.

| PMCCFILTR_EL0 | Meaning |
| --- | --- |
| 0b0 | `MSR` writes of [PMCCFILTR_EL0](AArch64-pmccfiltr_el0.md) at EL1 and EL0 using AArch64 and `MCR` writes of [PMCCFILTR](AArch32-pmccfiltr.md) at EL0 using AArch32 are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then unless the write generates a higher priority exception:<br>• `MSR` writes of [PMCCFILTR_EL0](AArch64-pmccfiltr_el0.md) at EL1 and EL0 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`.<br>• `MCR` writes of [PMCCFILTR](AArch32-pmccfiltr.md) at EL0 using AArch32 when EL1 is using AArch64 are trapped to EL2 and reported with EC syndrome value `0x03`. |

[PMCCFILTR_EL0](AArch64-pmccfiltr_el0.md) can also be accessed in AArch64 state using [PMXEVTYPER_EL0](AArch64-pmxevtyper_el0.md) when [PMSELR_EL0](AArch64-pmselr_el0.md).SEL == 31, and [PMCCFILTR](AArch32-pmccfiltr.md) can also be accessed in AArch32 state using [PMXEVTYPER](AArch32-pmxevtyper.md) when [PMSELR](AArch32-pmselr.md).SEL == 31.

Setting this field to 1 has no effect on accesses to [PMXEVTYPER_EL0](AArch64-pmxevtyper_el0.md) and [PMXEVTYPER](AArch32-pmxevtyper.md), regardless of the value of [PMSELR_EL0](AArch64-pmselr_el0.md).SEL or [PMSELR](AArch32-pmselr.md).SEL.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### PMEVTYPERn_EL0, bit [13] when FEAT_PMUv3 is implemented

Trap `MSR` writes and `MCR` writes of any of the following System registers to EL2:

- At EL1 and EL0 using AArch64: [PMEVTYPER\<n\>_EL0](AArch64-pmevtypern_el0.md) and [PMXEVTYPER_EL0](AArch64-pmxevtyper_el0.md).
- At EL0 using AArch32 when EL1 is using AArch64: [PMEVTYPER\<n\>](AArch32-pmevtypern.md) and [PMXEVTYPER](AArch32-pmxevtyper.md).

| PMEVTYPERn_EL0 | Meaning |
| --- | --- |
| 0b0 | `MSR` writes at EL1 and EL0 using AArch64 and `MCR` writes at EL0 using AArch32 of the specified System registers are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then unless the write generates a higher priority exception:<br>• `MSR` writes at EL1 and EL0 using AArch64 of any of the specified AArch64 System registers are trapped to EL2 and reported with EC syndrome value `0x18`.<br>• `MCR` writes at EL0 using AArch32 when EL1 is using AArch64 of any of the specified AArch32 System registers are trapped to EL2 and reported with EC syndrome value `0x03`. |

Regardless of the value of this field, for each value n:

- If event counter n is not implemented, the following accesses are **UNDEFINED**:
  - In AArch64 state, a write of [PMEVTYPER\<n\>_EL0](AArch64-pmevtypern_el0.md), or, if n is not 31, a write of [PMXEVTYPER_EL0](AArch64-pmxevtyper_el0.md) when [PMSELR_EL0](AArch64-pmselr_el0.md).SEL == n.
  - In AArch32 state, a write of [PMEVTYPER\<n\>](AArch32-pmevtypern.md), or, if n is not 31, a write of [PMXEVTYPER](AArch32-pmxevtyper.md) when [PMSELR](AArch32-pmselr.md).SEL == n.
- If event counter n is implemented, n is greater-than-or-equal-to [MDCR_EL2](AArch64-mdcr_el2.md).HPMN, and EL2 is implemented and enabled in the current Security state, the following generate a Trap exception to EL2 from EL0 or EL1:
  - In AArch64 state, a write of [PMEVTYPER\<n\>_EL0](AArch64-pmevtypern_el0.md), or a write of [PMXEVTYPER_EL0](AArch64-pmxevtyper_el0.md) when [PMSELR_EL0](AArch64-pmselr_el0.md).SEL == n, reported with EC syndrome value `0x18`.
  - In AArch32 state, a write of [PMEVTYPER\<n\>](AArch32-pmevtypern.md), or a write of [PMXEVTYPER](AArch32-pmxevtyper.md) when [PMSELR](AArch32-pmselr.md).SEL == n, reported with EC syndrome value `0x03`.

See also HDFGWTR_EL2.PMCCFILTR_EL0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### PMEVCNTRn_EL0, bit [12] when FEAT_PMUv3 is implemented

Trap `MSR` writes and `MCR` writes of any of the following System registers to EL2:

- At EL1 and EL0 using AArch64: [PMEVCNTR\<n\>_EL0](AArch64-pmevcntrn_el0.md) and [PMXEVCNTR_EL0](AArch64-pmxevcntr_el0.md).
- At EL0 using AArch32 when EL1 is using AArch64: [PMEVCNTR\<n\>](AArch32-pmevcntrn.md) and [PMXEVCNTR](AArch32-pmxevcntr.md).

| PMEVCNTRn_EL0 | Meaning |
| --- | --- |
| 0b0 | `MSR` writes at EL1 and EL0 using AArch64 and `MCR` writes at EL0 using AArch32 of the specified System registers are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then unless the write generates a higher priority exception:<br>• `MSR` writes at EL1 and EL0 using AArch64 of any of the specified AArch64 System registers are trapped to EL2 and reported with EC syndrome value `0x18`.<br>• `MCR` writes at EL0 using AArch32 when EL1 is using AArch64 of any of the specified AArch32 System registers are trapped to EL2 and reported with EC syndrome value `0x03`. |

Regardless of the value of this field, for each value n:

- If event counter n is not implemented, the following accesses are **UNDEFINED**:
  - In AArch64 state, a write of [PMEVCNTR\<n\>_EL0](AArch64-pmevcntrn_el0.md), or a write of [PMXEVCNTR_EL0](AArch64-pmxevcntr_el0.md) when [PMSELR_EL0](AArch64-pmselr_el0.md).SEL is n.
  - In AArch32 state, a write of [PMEVCNTR\<n\>](AArch32-pmevcntrn.md), or a write of [PMXEVCNTR](AArch32-pmxevcntr.md) when [PMSELR](AArch32-pmselr.md).SEL is n.
- If event counter n is implemented, n is greater than or equal to [MDCR_EL2](AArch64-mdcr_el2.md).HPMN, and EL2 is implemented and enabled in the current Security state, the following generate a Trap exception to EL2 from EL0 or EL1:
  - In AArch64 state, a write of [PMEVCNTR\<n\>_EL0](AArch64-pmevcntrn_el0.md), or a write of [PMXEVCNTR_EL0](AArch64-pmxevcntr_el0.md) when [PMSELR_EL0](AArch64-pmselr_el0.md).SEL is n, reported with EC syndrome value `0x18`.
  - In AArch32 state, a write of [PMEVCNTR\<n\>](AArch32-pmevcntrn.md), or a write of [PMXEVCNTR](AArch32-pmxevcntr.md) when [PMSELR](AArch32-pmselr.md).SEL is n, reported with EC syndrome value `0x03`.

For values of n less than [MDCR_EL2](AArch64-mdcr_el2.md).HPMN, [PMEVCNTR\<n\>_EL0](AArch64-pmevcntrn_el0.md) can also be indirectly set to zero by a write of 1 to [PMCR_EL0](AArch64-pmcr_el0.md).P or [PMZR_EL0](AArch64-pmzr_el0.md).P\<n\> in AArch64 state, or a write of 1 to [PMCR](AArch32-pmcr.md).P in AArch32 state. Setting this field to 1 has no effect on indirect writes to [PMEVCNTR\<n\>_EL0](AArch64-pmevcntrn_el0.md) using [PMCR_EL0](AArch64-pmcr_el0.md), [PMZR_EL0](AArch64-pmzr_el0.md), or [PMCR](AArch32-pmcr.md).

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### OSDLR_EL1, bit [11] when FEAT_DoubleLock is implemented

Trap `MSR` writes of [OSDLR_EL1](AArch64-osdlr_el1.md) at EL1 using AArch64 to EL2.

| OSDLR_EL1 | Meaning |
| --- | --- |
| 0b0 | `MSR` writes of [OSDLR_EL1](AArch64-osdlr_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MSR` writes of [OSDLR_EL1](AArch64-osdlr_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### OSECCR_EL1, bit [10]

Trap `MSR` writes of [OSECCR_EL1](AArch64-oseccr_el1.md) at EL1 using AArch64 to EL2.

| OSECCR_EL1 | Meaning |
| --- | --- |
| 0b0 | `MSR` writes of [OSECCR_EL1](AArch64-oseccr_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MSR` writes of [OSECCR_EL1](AArch64-oseccr_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Bit [9]

Reserved, **RES0**.

#### OSLAR_EL1, bit [8]

Trap `MSR` writes of [OSLAR_EL1](AArch64-oslar_el1.md) at EL1 using AArch64 to EL2.

| OSLAR_EL1 | Meaning |
| --- | --- |
| 0b0 | `MSR` writes of [OSLAR_EL1](AArch64-oslar_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MSR` writes of [OSLAR_EL1](AArch64-oslar_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### DBGPRCR_EL1, bit [7]

Trap `MSR` writes of [DBGPRCR_EL1](AArch64-dbgprcr_el1.md) at EL1 using AArch64 to EL2.

| DBGPRCR_EL1 | Meaning |
| --- | --- |
| 0b0 | `MSR` writes of [DBGPRCR_EL1](AArch64-dbgprcr_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MSR` writes of [DBGPRCR_EL1](AArch64-dbgprcr_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Bit [6]

Reserved, **RES0**.

#### DBGCLAIM, bit [5]

Trap `MSR` writes at EL1 using AArch64 of any of the following AArch64 System registers to EL2:

- [DBGCLAIMCLR_EL1](AArch64-dbgclaimclr_el1.md).
- [DBGCLAIMSET_EL1](AArch64-dbgclaimset_el1.md).

| DBGCLAIM | Meaning |
| --- | --- |
| 0b0 | `MSR` writes of the specified System registers are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MSR` writes at EL1 using AArch64 of any of the specified System registers are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### MDSCR_EL1, bit [4]

Trap `MSR` writes of [MDSCR_EL1](AArch64-mdscr_el1.md) at EL1 using AArch64 to EL2.

| MDSCR_EL1 | Meaning |
| --- | --- |
| 0b0 | `MSR` writes of [MDSCR_EL1](AArch64-mdscr_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MSR` writes of [MDSCR_EL1](AArch64-mdscr_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### DBGWVRn_EL1, bit [3]

Trap `MSR` writes of [DBGWVR\<n\>_EL1](AArch64-dbgwvrn_el1.md) at EL1 using AArch64 to EL2.

| DBGWVRn_EL1 | Meaning |
| --- | --- |
| 0b0 | `MSR` writes of [DBGWVR\<n\>_EL1](AArch64-dbgwvrn_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MSR` writes of [DBGWVR\<n\>_EL1](AArch64-dbgwvrn_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |

If watchpoint n is not implemented, a write of [DBGWVR\<n\>_EL1](AArch64-dbgwvrn_el1.md) is **UNDEFINED**.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### DBGWCRn_EL1, bit [2]

Trap `MSR` writes of [DBGWCR\<n\>_EL1](AArch64-dbgwcrn_el1.md) at EL1 using AArch64 to EL2.

| DBGWCRn_EL1 | Meaning |
| --- | --- |
| 0b0 | `MSR` writes of [DBGWCR\<n\>_EL1](AArch64-dbgwcrn_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MSR` writes of [DBGWCR\<n\>_EL1](AArch64-dbgwcrn_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |

If watchpoint n is not implemented, a write of [DBGWCR\<n\>_EL1](AArch64-dbgwcrn_el1.md) is **UNDEFINED**.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### DBGBVRn_EL1, bit [1]

Trap `MSR` writes of [DBGBVR\<n\>_EL1](AArch64-dbgbvrn_el1.md) at EL1 using AArch64 to EL2.

| DBGBVRn_EL1 | Meaning |
| --- | --- |
| 0b0 | `MSR` writes of [DBGBVR\<n\>_EL1](AArch64-dbgbvrn_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MSR` writes of [DBGBVR\<n\>_EL1](AArch64-dbgbvrn_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |

If breakpoint n is not implemented, a write of [DBGBVR\<n\>_EL1](AArch64-dbgbvrn_el1.md) is **UNDEFINED**.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### DBGBCRn_EL1, bit [0]

Trap `MSR` writes of [DBGBCR\<n\>_EL1](AArch64-dbgbcrn_el1.md) at EL1 using AArch64 to EL2.

| DBGBCRn_EL1 | Meaning |
| --- | --- |
| 0b0 | `MSR` writes of [DBGBCR\<n\>_EL1](AArch64-dbgbcrn_el1.md) are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then `MSR` writes of [DBGBCR\<n\>_EL1](AArch64-dbgbcrn_el1.md) at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the write generates a higher priority exception. |

If breakpoint n is not implemented, a write of [DBGBCR\<n\>_EL1](AArch64-dbgbcrn_el1.md) is **UNDEFINED**.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, HDFGWTR_EL2
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0011, CRm = 0b0001, op2 = 0b101)`

```asl
if !(IsFeatureImplemented(FEAT_FGT) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().FGTEn == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} then
        X{64}(t) = NVMem(0x1D8);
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
        X{64}(t) = HDFGWTR_EL2();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = HDFGWTR_EL2();
end;
```

```asm
MSR HDFGWTR_EL2, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0011, CRm = 0b0001, op2 = 0b101)`

```asl
if !(IsFeatureImplemented(FEAT_FGT) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().FGTEn == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} then
        NVMem(0x1D8) = X{64}(t);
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
        HDFGWTR_EL2() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    HDFGWTR_EL2() = X{64}(t);
end;
```
