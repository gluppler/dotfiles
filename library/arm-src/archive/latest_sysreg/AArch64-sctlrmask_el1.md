# SCTLRMASK_EL1 — System Control Masking Register (EL1)

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-sctlrmask_el1.html)

Mask register to prevent updates of fields in [SCTLR_EL1](AArch64-sctlr_el1.md) on writes to [SCTLR_EL1](AArch64-sctlr_el1.md) or SCTLRALIAS_EL1.

### Configuration

This register is present only when FEAT_SRMASK is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to SCTLRMASK_EL1 are **UNDEFINED**.

### Attributes

SCTLRMASK_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63]` | TIDCP |
| `[62]` | SPINTMASK |
| `[61]` | NMI |
| `[60]` | EnTP2 |
| `[59]` | TCSO |
| `[58]` | TCSO0 |
| `[57]` | EPAN |
| `[56]` | EnALS |
| `[55]` | EnAS0 |
| `[54]` | EnASR |
| `[53:47]` | RES0 |
| `[46]` | TWEDEL |
| `[45]` | TWEDEn |
| `[44]` | DSSBS |
| `[43]` | ATA |
| `[42]` | ATA0 |
| `[41]` | RES0 |
| `[40]` | TCF |
| `[39]` | RES0 |
| `[38]` | TCF0 |
| `[37]` | ITFSB |
| `[36]` | BT1 |
| `[35]` | BT0 |
| `[34]` | EnFPM |
| `[33]` | MSCEn |
| `[32]` | CMOW |
| `[31]` | EnIA |
| `[30]` | EnIB |
| `[29]` | LSMAOE |
| `[28]` | nTLSMD |
| `[27]` | EnDA |
| `[26]` | UCI |
| `[25]` | EE |
| `[24]` | E0E |
| `[23]` | SPAN |
| `[22]` | EIS |
| `[21]` | IESB |
| `[20]` | TSCXT |
| `[19]` | WXN |
| `[18]` | nTWE |
| `[17]` | RES0 |
| `[16]` | nTWI |
| `[15]` | UCT |
| `[14]` | DZE |
| `[13]` | EnDB |
| `[12]` | I |
| `[11]` | EOS |
| `[10]` | EnRCTX |
| `[9]` | UMA |
| `[8]` | SED |
| `[7]` | ITD |
| `[6]` | nAA |
| `[5]` | CP15BEN |
| `[4]` | SA0 |
| `[3]` | SA |
| `[2]` | C |
| `[1]` | A |
| `[0]` | M |

#### TIDCP, bit [63] when FEAT_TIDCP1 is implemented

Mask bit for TIDCP.

| TIDCP | Meaning |
| --- | --- |
| 0b0 | [SCTLR_EL1](AArch64-sctlr_el1.md).TIDCP is writable. |
| 0b1 | [SCTLR_EL1](AArch64-sctlr_el1.md).TIDCP is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### SPINTMASK, bit [62] when FEAT_NMI is implemented

Mask bit for SPINTMASK.

| SPINTMASK | Meaning |
| --- | --- |
| 0b0 | [SCTLR_EL1](AArch64-sctlr_el1.md).SPINTMASK is writable. |
| 0b1 | [SCTLR_EL1](AArch64-sctlr_el1.md).SPINTMASK is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### NMI, bit [61] when FEAT_NMI is implemented

Mask bit for NMI.

| NMI | Meaning |
| --- | --- |
| 0b0 | [SCTLR_EL1](AArch64-sctlr_el1.md).NMI is writable. |
| 0b1 | [SCTLR_EL1](AArch64-sctlr_el1.md).NMI is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EnTP2, bit [60] when FEAT_SME is implemented

Mask bit for EnTP2.

| EnTP2 | Meaning |
| --- | --- |
| 0b0 | [SCTLR_EL1](AArch64-sctlr_el1.md).EnTP2 is writable. |
| 0b1 | [SCTLR_EL1](AArch64-sctlr_el1.md).EnTP2 is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TCSO, bit [59] when FEAT_MTE_STORE_ONLY is implemented

Mask bit for TCSO.

| TCSO | Meaning |
| --- | --- |
| 0b0 | [SCTLR_EL1](AArch64-sctlr_el1.md).TCSO is writable. |
| 0b1 | [SCTLR_EL1](AArch64-sctlr_el1.md).TCSO is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TCSO0, bit [58] when FEAT_MTE_STORE_ONLY is implemented

Mask bit for TCSO0.

| TCSO0 | Meaning |
| --- | --- |
| 0b0 | [SCTLR_EL1](AArch64-sctlr_el1.md).TCSO0 is writable. |
| 0b1 | [SCTLR_EL1](AArch64-sctlr_el1.md).TCSO0 is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EPAN, bit [57] when FEAT_PAN3 is implemented

Mask bit for EPAN.

| EPAN | Meaning |
| --- | --- |
| 0b0 | [SCTLR_EL1](AArch64-sctlr_el1.md).EPAN is writable. |
| 0b1 | [SCTLR_EL1](AArch64-sctlr_el1.md).EPAN is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EnALS, bit [56] when FEAT_LS64 is implemented

Mask bit for EnALS.

| EnALS | Meaning |
| --- | --- |
| 0b0 | [SCTLR_EL1](AArch64-sctlr_el1.md).EnALS is writable. |
| 0b1 | [SCTLR_EL1](AArch64-sctlr_el1.md).EnALS is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EnAS0, bit [55] when FEAT_LS64_ACCDATA is implemented

Mask bit for EnAS0.

| EnAS0 | Meaning |
| --- | --- |
| 0b0 | [SCTLR_EL1](AArch64-sctlr_el1.md).EnAS0 is writable. |
| 0b1 | [SCTLR_EL1](AArch64-sctlr_el1.md).EnAS0 is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EnASR, bit [54] when FEAT_LS64_V is implemented

Mask bit for EnASR.

| EnASR | Meaning |
| --- | --- |
| 0b0 | [SCTLR_EL1](AArch64-sctlr_el1.md).EnASR is writable. |
| 0b1 | [SCTLR_EL1](AArch64-sctlr_el1.md).EnASR is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [53:47]

Reserved, **RES0**.

#### TWEDEL, bit [46] when FEAT_TWED is implemented

Mask bit for TWEDEL.

| TWEDEL | Meaning |
| --- | --- |
| 0b0 | [SCTLR_EL1](AArch64-sctlr_el1.md).TWEDEL is writable. |
| 0b1 | [SCTLR_EL1](AArch64-sctlr_el1.md).TWEDEL is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TWEDEn, bit [45] when FEAT_TWED is implemented

Mask bit for TWEDEn.

| TWEDEn | Meaning |
| --- | --- |
| 0b0 | [SCTLR_EL1](AArch64-sctlr_el1.md).TWEDEn is writable. |
| 0b1 | [SCTLR_EL1](AArch64-sctlr_el1.md).TWEDEn is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### DSSBS, bit [44] when FEAT_SSBS is implemented

Mask bit for DSSBS.

| DSSBS | Meaning |
| --- | --- |
| 0b0 | [SCTLR_EL1](AArch64-sctlr_el1.md).DSSBS is writable. |
| 0b1 | [SCTLR_EL1](AArch64-sctlr_el1.md).DSSBS is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### ATA, bit [43] when FEAT_MTE2 is implemented

Mask bit for ATA.

| ATA | Meaning |
| --- | --- |
| 0b0 | [SCTLR_EL1](AArch64-sctlr_el1.md).ATA is writable. |
| 0b1 | [SCTLR_EL1](AArch64-sctlr_el1.md).ATA is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### ATA0, bit [42] when FEAT_MTE2 is implemented

Mask bit for ATA0.

| ATA0 | Meaning |
| --- | --- |
| 0b0 | [SCTLR_EL1](AArch64-sctlr_el1.md).ATA0 is writable. |
| 0b1 | [SCTLR_EL1](AArch64-sctlr_el1.md).ATA0 is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bit [41]

Reserved, **RES0**.

#### TCF, bit [40] when FEAT_MTE2 is implemented

Mask bit for TCF.

| TCF | Meaning |
| --- | --- |
| 0b0 | [SCTLR_EL1](AArch64-sctlr_el1.md).TCF is writable. |
| 0b1 | [SCTLR_EL1](AArch64-sctlr_el1.md).TCF is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bit [39]

Reserved, **RES0**.

#### TCF0, bit [38] when FEAT_MTE2 is implemented

Mask bit for TCF0.

| TCF0 | Meaning |
| --- | --- |
| 0b0 | [SCTLR_EL1](AArch64-sctlr_el1.md).TCF0 is writable. |
| 0b1 | [SCTLR_EL1](AArch64-sctlr_el1.md).TCF0 is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### ITFSB, bit [37] when FEAT_MTE_ASYNC is implemented

Mask bit for ITFSB.

| ITFSB | Meaning |
| --- | --- |
| 0b0 | [SCTLR_EL1](AArch64-sctlr_el1.md).ITFSB is writable. |
| 0b1 | [SCTLR_EL1](AArch64-sctlr_el1.md).ITFSB is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### BT1, bit [36] when FEAT_BTI is implemented

Mask bit for BT1.

| BT1 | Meaning |
| --- | --- |
| 0b0 | [SCTLR_EL1](AArch64-sctlr_el1.md).BT1 is writable. |
| 0b1 | [SCTLR_EL1](AArch64-sctlr_el1.md).BT1 is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### BT0, bit [35] when FEAT_BTI is implemented

Mask bit for BT0.

| BT0 | Meaning |
| --- | --- |
| 0b0 | [SCTLR_EL1](AArch64-sctlr_el1.md).BT0 is writable. |
| 0b1 | [SCTLR_EL1](AArch64-sctlr_el1.md).BT0 is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EnFPM, bit [34] when FEAT_FPMR is implemented

Mask bit for EnFPM.

| EnFPM | Meaning |
| --- | --- |
| 0b0 | [SCTLR_EL1](AArch64-sctlr_el1.md).EnFPM is writable. |
| 0b1 | [SCTLR_EL1](AArch64-sctlr_el1.md).EnFPM is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### MSCEn, bit [33] when FEAT_MOPS is implemented

Mask bit for MSCEn.

| MSCEn | Meaning |
| --- | --- |
| 0b0 | [SCTLR_EL1](AArch64-sctlr_el1.md).MSCEn is writable. |
| 0b1 | [SCTLR_EL1](AArch64-sctlr_el1.md).MSCEn is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### CMOW, bit [32] when FEAT_CMOW is implemented

Mask bit for CMOW.

| CMOW | Meaning |
| --- | --- |
| 0b0 | [SCTLR_EL1](AArch64-sctlr_el1.md).CMOW is writable. |
| 0b1 | [SCTLR_EL1](AArch64-sctlr_el1.md).CMOW is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EnIA, bit [31] when FEAT_PAuth is implemented

Mask bit for EnIA.

| EnIA | Meaning |
| --- | --- |
| 0b0 | [SCTLR_EL1](AArch64-sctlr_el1.md).EnIA is writable. |
| 0b1 | [SCTLR_EL1](AArch64-sctlr_el1.md).EnIA is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EnIB, bit [30] when FEAT_PAuth is implemented

Mask bit for EnIB.

| EnIB | Meaning |
| --- | --- |
| 0b0 | [SCTLR_EL1](AArch64-sctlr_el1.md).EnIB is writable. |
| 0b1 | [SCTLR_EL1](AArch64-sctlr_el1.md).EnIB is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### LSMAOE, bit [29] when FEAT_LSMAOC is implemented

Mask bit for LSMAOE.

| LSMAOE | Meaning |
| --- | --- |
| 0b0 | [SCTLR_EL1](AArch64-sctlr_el1.md).LSMAOE is writable. |
| 0b1 | [SCTLR_EL1](AArch64-sctlr_el1.md).LSMAOE is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### nTLSMD, bit [28] when FEAT_LSMAOC is implemented

Mask bit for nTLSMD.

| nTLSMD | Meaning |
| --- | --- |
| 0b0 | [SCTLR_EL1](AArch64-sctlr_el1.md).nTLSMD is writable. |
| 0b1 | [SCTLR_EL1](AArch64-sctlr_el1.md).nTLSMD is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EnDA, bit [27] when FEAT_PAuth is implemented

Mask bit for EnDA.

| EnDA | Meaning |
| --- | --- |
| 0b0 | [SCTLR_EL1](AArch64-sctlr_el1.md).EnDA is writable. |
| 0b1 | [SCTLR_EL1](AArch64-sctlr_el1.md).EnDA is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### UCI, bit [26]

Mask bit for UCI.

| UCI | Meaning |
| --- | --- |
| 0b0 | [SCTLR_EL1](AArch64-sctlr_el1.md).UCI is writable. |
| 0b1 | [SCTLR_EL1](AArch64-sctlr_el1.md).UCI is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### EE, bit [25] when FEAT_MixedEnd is implemented

Mask bit for EE.

| EE | Meaning |
| --- | --- |
| 0b0 | [SCTLR_EL1](AArch64-sctlr_el1.md).EE is writable. |
| 0b1 | [SCTLR_EL1](AArch64-sctlr_el1.md).EE is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### E0E, bit [24] when FEAT_MixedEndEL0 is implemented

Mask bit for E0E.

| E0E | Meaning |
| --- | --- |
| 0b0 | [SCTLR_EL1](AArch64-sctlr_el1.md).E0E is writable. |
| 0b1 | [SCTLR_EL1](AArch64-sctlr_el1.md).E0E is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### SPAN, bit [23] when FEAT_PAN is implemented

Mask bit for SPAN.

| SPAN | Meaning |
| --- | --- |
| 0b0 | [SCTLR_EL1](AArch64-sctlr_el1.md).SPAN is writable. |
| 0b1 | [SCTLR_EL1](AArch64-sctlr_el1.md).SPAN is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EIS, bit [22] when FEAT_ExS is implemented

Mask bit for EIS.

| EIS | Meaning |
| --- | --- |
| 0b0 | [SCTLR_EL1](AArch64-sctlr_el1.md).EIS is writable. |
| 0b1 | [SCTLR_EL1](AArch64-sctlr_el1.md).EIS is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### IESB, bit [21] when FEAT_IESB is implemented

Mask bit for IESB.

| IESB | Meaning |
| --- | --- |
| 0b0 | [SCTLR_EL1](AArch64-sctlr_el1.md).IESB is writable. |
| 0b1 | [SCTLR_EL1](AArch64-sctlr_el1.md).IESB is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TSCXT, bit [20] when FEAT_CSV2_2 is implemented or FEAT_CSV2_1p2 is implemented

Mask bit for TSCXT.

| TSCXT | Meaning |
| --- | --- |
| 0b0 | [SCTLR_EL1](AArch64-sctlr_el1.md).TSCXT is writable. |
| 0b1 | [SCTLR_EL1](AArch64-sctlr_el1.md).TSCXT is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### WXN, bit [19]

Mask bit for WXN.

| WXN | Meaning |
| --- | --- |
| 0b0 | [SCTLR_EL1](AArch64-sctlr_el1.md).WXN is writable. |
| 0b1 | [SCTLR_EL1](AArch64-sctlr_el1.md).WXN is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### nTWE, bit [18]

Mask bit for nTWE.

| nTWE | Meaning |
| --- | --- |
| 0b0 | [SCTLR_EL1](AArch64-sctlr_el1.md).nTWE is writable. |
| 0b1 | [SCTLR_EL1](AArch64-sctlr_el1.md).nTWE is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Bit [17]

Reserved, **RES0**.

#### nTWI, bit [16]

Mask bit for nTWI.

| nTWI | Meaning |
| --- | --- |
| 0b0 | [SCTLR_EL1](AArch64-sctlr_el1.md).nTWI is writable. |
| 0b1 | [SCTLR_EL1](AArch64-sctlr_el1.md).nTWI is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### UCT, bit [15]

Mask bit for UCT.

| UCT | Meaning |
| --- | --- |
| 0b0 | [SCTLR_EL1](AArch64-sctlr_el1.md).UCT is writable. |
| 0b1 | [SCTLR_EL1](AArch64-sctlr_el1.md).UCT is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### DZE, bit [14]

Mask bit for DZE.

| DZE | Meaning |
| --- | --- |
| 0b0 | [SCTLR_EL1](AArch64-sctlr_el1.md).DZE is writable. |
| 0b1 | [SCTLR_EL1](AArch64-sctlr_el1.md).DZE is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### EnDB, bit [13] when FEAT_PAuth is implemented

Mask bit for EnDB.

| EnDB | Meaning |
| --- | --- |
| 0b0 | [SCTLR_EL1](AArch64-sctlr_el1.md).EnDB is writable. |
| 0b1 | [SCTLR_EL1](AArch64-sctlr_el1.md).EnDB is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### I, bit [12]

Mask bit for I.

| I | Meaning |
| --- | --- |
| 0b0 | [SCTLR_EL1](AArch64-sctlr_el1.md).I is writable. |
| 0b1 | [SCTLR_EL1](AArch64-sctlr_el1.md).I is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### EOS, bit [11] when FEAT_ExS is implemented

Mask bit for EOS.

| EOS | Meaning |
| --- | --- |
| 0b0 | [SCTLR_EL1](AArch64-sctlr_el1.md).EOS is writable. |
| 0b1 | [SCTLR_EL1](AArch64-sctlr_el1.md).EOS is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EnRCTX, bit [10] when FEAT_SPECRES is implemented

Mask bit for EnRCTX.

| EnRCTX | Meaning |
| --- | --- |
| 0b0 | [SCTLR_EL1](AArch64-sctlr_el1.md).EnRCTX is writable. |
| 0b1 | [SCTLR_EL1](AArch64-sctlr_el1.md).EnRCTX is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### UMA, bit [9]

Mask bit for UMA.

| UMA | Meaning |
| --- | --- |
| 0b0 | [SCTLR_EL1](AArch64-sctlr_el1.md).UMA is writable. |
| 0b1 | [SCTLR_EL1](AArch64-sctlr_el1.md).UMA is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### SED, bit [8] when FEAT_AA32EL0 is implemented

Mask bit for SED.

| SED | Meaning |
| --- | --- |
| 0b0 | [SCTLR_EL1](AArch64-sctlr_el1.md).SED is writable. |
| 0b1 | [SCTLR_EL1](AArch64-sctlr_el1.md).SED is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### ITD, bit [7] when FEAT_AA32EL0 is implemented

Mask bit for ITD.

| ITD | Meaning |
| --- | --- |
| 0b0 | [SCTLR_EL1](AArch64-sctlr_el1.md).ITD is writable. |
| 0b1 | [SCTLR_EL1](AArch64-sctlr_el1.md).ITD is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### nAA, bit [6] when FEAT_LSE2

Mask bit for nAA.

| nAA | Meaning |
| --- | --- |
| 0b0 | [SCTLR_EL1](AArch64-sctlr_el1.md).nAA is writable. |
| 0b1 | [SCTLR_EL1](AArch64-sctlr_el1.md).nAA is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### CP15BEN, bit [5] when FEAT_AA32EL0 is implemented

Mask bit for CP15BEN.

| CP15BEN | Meaning |
| --- | --- |
| 0b0 | [SCTLR_EL1](AArch64-sctlr_el1.md).CP15BEN is writable. |
| 0b1 | [SCTLR_EL1](AArch64-sctlr_el1.md).CP15BEN is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### SA0, bit [4]

Mask bit for SA0.

| SA0 | Meaning |
| --- | --- |
| 0b0 | [SCTLR_EL1](AArch64-sctlr_el1.md).SA0 is writable. |
| 0b1 | [SCTLR_EL1](AArch64-sctlr_el1.md).SA0 is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### SA, bit [3]

Mask bit for SA.

| SA | Meaning |
| --- | --- |
| 0b0 | [SCTLR_EL1](AArch64-sctlr_el1.md).SA is writable. |
| 0b1 | [SCTLR_EL1](AArch64-sctlr_el1.md).SA is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### C, bit [2]

Mask bit for C.

| C | Meaning |
| --- | --- |
| 0b0 | [SCTLR_EL1](AArch64-sctlr_el1.md).C is writable. |
| 0b1 | [SCTLR_EL1](AArch64-sctlr_el1.md).C is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### A, bit [1]

Mask bit for A.

| A | Meaning |
| --- | --- |
| 0b0 | [SCTLR_EL1](AArch64-sctlr_el1.md).A is writable. |
| 0b1 | [SCTLR_EL1](AArch64-sctlr_el1.md).A is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### M, bit [0]

Mask bit for M.

| M | Meaning |
| --- | --- |
| 0b0 | [SCTLR_EL1](AArch64-sctlr_el1.md).M is writable. |
| 0b1 | [SCTLR_EL1](AArch64-sctlr_el1.md).M is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

When the Effective value of [HCR_EL2](AArch64-hcr_el2.md).E2H is 1, without explicit synchronization, accesses from EL3 using the accessor name SCTLRMASK_EL1 or SCTLRMASK_EL12 are not guaranteed to be ordered with respect to accesses using the other accessor name.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, SCTLRMASK_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0001, CRm = 0b0100, op2 = 0b000)`

```asl
if !(IsFeatureImplemented(FEAT_SRMASK) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && SCR_EL3().SRMASKEn == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT2) && ((HaveEL(EL3) && SCR_EL3().FGTEn2 == '0') || HFGRTR2_EL2().nSCTLRMASK_EL1 == '0') then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && (!IsHCRXEL2Enabled() || HCRX_EL2().SRMASKEn == '0') then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && SCR_EL3().SRMASKEn == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif EffectiveHCR_EL2_NVx() IN {'111'} then
        X{64}(t) = NVMem(0x318);
    else
        X{64}(t) = SCTLRMASK_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && SCR_EL3().SRMASKEn == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif ELIsInHost(EL2) then
        X{64}(t) = SCTLRMASK_EL2();
    else
        X{64}(t) = SCTLRMASK_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = SCTLRMASK_EL1();
end;
```

```asm
MSR SCTLRMASK_EL1, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0001, CRm = 0b0100, op2 = 0b000)`

```asl
if !(IsFeatureImplemented(FEAT_SRMASK) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && SCR_EL3().SRMASKEn == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT2) && ((HaveEL(EL3) && SCR_EL3().FGTEn2 == '0') || HFGWTR2_EL2().nSCTLRMASK_EL1 == '0') then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && (!IsHCRXEL2Enabled() || HCRX_EL2().SRMASKEn == '0') then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && SCR_EL3().SRMASKEn == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif EffectiveHCR_EL2_NVx() IN {'111'} then
        NVMem(0x318) = X{64}(t);
    elsif !IsZero(SCTLRMASK_EL1()) then
        Undefined();
    else
        SCTLRMASK_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && SCR_EL3().SRMASKEn == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif ELIsInHost(EL2) then
        if !IsZero(SCTLRMASK_EL2()) then
            Undefined();
        else
            SCTLRMASK_EL2() = X{64}(t);
        end;
    else
        SCTLRMASK_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    SCTLRMASK_EL1() = X{64}(t);
end;
```

#### When FEAT_VHE is implemented

```asm
MRS <Xt>, SCTLRMASK_EL12
```

Encoding: `(op0 = 0b11, op1 = 0b101, CRn = 0b0001, CRm = 0b0100, op2 = 0b000)`

```asl
if !(IsFeatureImplemented(FEAT_SRMASK) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().SRMASKEn == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() == '101' then
        X{64}(t) = NVMem(0x318);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if ELIsInHost(EL2) then
        if HaveEL(EL3) && SCR_EL3().SRMASKEn == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = SCTLRMASK_EL1();
        end;
    else
        Undefined();
    end;
elsif PSTATE.EL == EL3 then
    if ELIsInHost(EL2) then
        X{64}(t) = SCTLRMASK_EL1();
    else
        Undefined();
    end;
end;
```

#### When FEAT_VHE is implemented

```asm
MSR SCTLRMASK_EL12, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b101, CRn = 0b0001, CRm = 0b0100, op2 = 0b000)`

```asl
if !(IsFeatureImplemented(FEAT_SRMASK) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().SRMASKEn == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() == '101' then
        NVMem(0x318) = X{64}(t);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if ELIsInHost(EL2) then
        if HaveEL(EL3) && SCR_EL3().SRMASKEn == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            SCTLRMASK_EL1() = X{64}(t);
        end;
    else
        Undefined();
    end;
elsif PSTATE.EL == EL3 then
    if ELIsInHost(EL2) then
        SCTLRMASK_EL1() = X{64}(t);
    else
        Undefined();
    end;
end;
```
