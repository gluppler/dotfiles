# HCRMASK_EL2 — Hypervisor Configuration Masking Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-hcrmask_el2.html)

Mask register to prevent updates of fields in HCR_EL2 on direct writes to HCR_EL2.

### Configuration

This register is present only when FEAT_SRMASK2 is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to HCRMASK_EL2 are **UNDEFINED**.

### Attributes

HCRMASK_EL2 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:61]` | RES0 |
| `[60]` | TWEDEL |
| `[59]` | TWEDEn |
| `[58]` | TID5 |
| `[57]` | DCT |
| `[56]` | ATA |
| `[55]` | TTLBOS |
| `[54]` | TTLBIS |
| `[53]` | EnSCXT |
| `[52]` | TOCU |
| `[51]` | AMVOFFEN |
| `[50]` | TICAB |
| `[49]` | TID4 |
| `[48]` | GPF |
| `[47]` | FIEN |
| `[46]` | FWB |
| `[45]` | NV2 |
| `[44]` | AT |
| `[43]` | NV1 |
| `[42]` | NV |
| `[41]` | API |
| `[40]` | APK |
| `[39:38]` | RES0 |
| `[37]` | TEA |
| `[36]` | TERR |
| `[35]` | TLOR |
| `[34]` | E2H |
| `[33]` | ID |
| `[32]` | CD |
| `[31]` | RW |
| `[30]` | TRVM |
| `[29]` | HCD |
| `[28]` | TDZ |
| `[27]` | TGE |
| `[26]` | TVM |
| `[25]` | TTLB |
| `[24]` | TPU |
| `[23]` | TPCP |
| `[22]` | TSW |
| `[21]` | TACR |
| `[20]` | TIDCP |
| `[19]` | TSC |
| `[18]` | TID3 |
| `[17]` | TID2 |
| `[16]` | TID1 |
| `[15]` | TID0 |
| `[14]` | TWE |
| `[13]` | TWI |
| `[12]` | DC |
| `[11]` | RES0 |
| `[10]` | BSU |
| `[9]` | FB |
| `[8]` | VSE |
| `[7]` | VI |
| `[6]` | VF |
| `[5]` | AMO |
| `[4]` | IMO |
| `[3]` | FMO |
| `[2]` | PTW |
| `[1]` | SWIO |
| `[0]` | VM |

#### Bits [63:61]

Reserved, **RES0**.

#### TWEDEL, bit [60] when FEAT_TWED is implemented

Mask bit for TWEDEL.

| TWEDEL | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).TWEDEL is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).TWEDEL is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TWEDEn, bit [59] when FEAT_TWED is implemented

Mask bit for TWEDEn.

| TWEDEn | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).TWEDEn is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).TWEDEn is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TID5, bit [58] when FEAT_MTE2 is implemented

Mask bit for TID5.

| TID5 | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).TID5 is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).TID5 is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### DCT, bit [57] when FEAT_MTE2 is implemented and ID_AA64MMFR2_EL1.HCRMAC == '1111'

Reserved, **RES0**.

#### when FEAT_MTE2 is implemented

Mask bit for DCT.

| DCT | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).DCT is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).DCT is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### ATA, bit [56] when FEAT_MTE2 is implemented

Mask bit for ATA.

| ATA | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).ATA is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).ATA is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TTLBOS, bit [55] when FEAT_EVT2 is implemented

Mask bit for TTLBOS.

| TTLBOS | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).TTLBOS is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).TTLBOS is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TTLBIS, bit [54] when FEAT_EVT2 is implemented

Mask bit for TTLBIS.

| TTLBIS | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).TTLBIS is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).TTLBIS is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EnSCXT, bit [53] when FEAT_CSV2_2 is implemented or FEAT_CSV2_1p2 is implemented

Mask bit for EnSCXT.

| EnSCXT | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).EnSCXT is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).EnSCXT is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TOCU, bit [52] when FEAT_EVT is implemented

Mask bit for TOCU.

| TOCU | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).TOCU is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).TOCU is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### AMVOFFEN, bit [51] when FEAT_AMUv1p1 is implemented

Mask bit for AMVOFFEN.

| AMVOFFEN | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).AMVOFFEN is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).AMVOFFEN is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TICAB, bit [50] when FEAT_EVT is implemented

Mask bit for TICAB.

| TICAB | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).TICAB is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).TICAB is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TID4, bit [49] when FEAT_EVT is implemented

Mask bit for TID4.

| TID4 | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).TID4 is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).TID4 is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### GPF, bit [48] when FEAT_RME is implemented

Mask bit for GPF.

| GPF | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).GPF is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).GPF is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### FIEN, bit [47] when FEAT_RASv1p1 is implemented

Mask bit for FIEN.

| FIEN | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).FIEN is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).FIEN is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### FWB, bit [46] when FEAT_S2FWB is implemented and ID_AA64MMFR2_EL1.HCRMAC == '1111'

Reserved, **RES0**.

#### when FEAT_S2FWB is implemented

Mask bit for FWB.

| FWB | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).FWB is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).FWB is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### NV2, bit [45] when FEAT_NV2 is implemented

Mask bit for NV2.

| NV2 | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).NV2 is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).NV2 is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### AT, bit [44] when FEAT_NV is implemented

Mask bit for AT.

| AT | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).AT is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).AT is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### NV1, bit [43] when FEAT_NV is implemented

Mask bit for NV1.

| NV1 | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).NV1 is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).NV1 is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### NV, bit [42] when FEAT_NV is implemented

Mask bit for NV.

| NV | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).NV is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).NV is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### API, bit [41] when FEAT_PAuth is implemented

Mask bit for API.

| API | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).API is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).API is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### APK, bit [40] when FEAT_PAuth is implemented

Mask bit for APK.

| APK | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).APK is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).APK is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [39:38]

Reserved, **RES0**.

#### TEA, bit [37] when FEAT_RAS is implemented

Mask bit for TEA.

| TEA | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).TEA is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).TEA is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TERR, bit [36] when FEAT_RAS is implemented

Mask bit for TERR.

| TERR | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).TERR is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).TERR is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TLOR, bit [35] when FEAT_LOR is implemented

Mask bit for TLOR.

| TLOR | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).TLOR is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).TLOR is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### E2H, bit [34] when FEAT_VHE is implemented and FEAT_E2H0 is implemented

Mask bit for E2H.

| E2H | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).E2H is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).E2H is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### ID, bit [33] when ID_AA64MMFR2_EL1.HCRMAC == '1111'

Reserved, **RES0**.

#### Otherwise

Mask bit for ID.

| ID | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).ID is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).ID is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### CD, bit [32] when ID_AA64MMFR2_EL1.HCRMAC == '1111'

Reserved, **RES0**.

#### Otherwise

Mask bit for CD.

| CD | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).CD is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).CD is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### RW, bit [31] when FEAT_AA32EL1 is implemented

Mask bit for RW.

| RW | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).RW is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).RW is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TRVM, bit [30]

Mask bit for TRVM.

| TRVM | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).TRVM is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).TRVM is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### HCD, bit [29] when EL3 is not implemented

Mask bit for HCD.

| HCD | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).HCD is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).HCD is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TDZ, bit [28]

Mask bit for TDZ.

| TDZ | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).TDZ is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).TDZ is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### TGE, bit [27]

Mask bit for TGE.

| TGE | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).TGE is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).TGE is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### TVM, bit [26]

Mask bit for TVM.

| TVM | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).TVM is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).TVM is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### TTLB, bit [25]

Mask bit for TTLB.

| TTLB | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).TTLB is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).TTLB is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### TPU, bit [24]

Mask bit for TPU.

| TPU | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).TPU is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).TPU is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### TPCP, bit [23]

Mask bit for TPCP.

| TPCP | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).TPCP is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).TPCP is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### TSW, bit [22]

Mask bit for TSW.

| TSW | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).TSW is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).TSW is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### TACR, bit [21]

Mask bit for TACR.

| TACR | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).TACR is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).TACR is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### TIDCP, bit [20]

Mask bit for TIDCP.

| TIDCP | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).TIDCP is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).TIDCP is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### TSC, bit [19]

Mask bit for TSC.

| TSC | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).TSC is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).TSC is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### TID3, bit [18]

Mask bit for TID3.

| TID3 | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).TID3 is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).TID3 is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### TID2, bit [17]

Mask bit for TID2.

| TID2 | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).TID2 is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).TID2 is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### TID1, bit [16]

Mask bit for TID1.

| TID1 | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).TID1 is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).TID1 is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### TID0, bit [15] when FEAT_AA32 is implemented

Mask bit for TID0.

| TID0 | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).TID0 is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).TID0 is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TWE, bit [14]

Mask bit for TWE.

| TWE | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).TWE is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).TWE is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### TWI, bit [13]

Mask bit for TWI.

| TWI | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).TWI is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).TWI is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### DC, bit [12] when ID_AA64MMFR2_EL1.HCRMAC == '1111'

Reserved, **RES0**.

#### Otherwise

Mask bit for DC.

| DC | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).DC is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).DC is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Bit [11]

Reserved, **RES0**.

#### BSU, bit [10]

Mask bit for BSU.

| BSU | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).BSU is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).BSU is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### FB, bit [9]

Mask bit for FB.

| FB | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).FB is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).FB is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### VSE, bit [8]

Mask bit for VSE.

| VSE | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).VSE is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).VSE is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### VI, bit [7]

Mask bit for VI.

| VI | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).VI is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).VI is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### VF, bit [6]

Mask bit for VF.

| VF | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).VF is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).VF is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### AMO, bit [5]

Mask bit for AMO.

| AMO | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).AMO is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).AMO is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### IMO, bit [4]

Mask bit for IMO.

| IMO | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).IMO is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).IMO is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### FMO, bit [3]

Mask bit for FMO.

| FMO | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).FMO is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).FMO is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### PTW, bit [2] when ID_AA64MMFR2_EL1.HCRMAC == '1111'

Reserved, **RES0**.

#### Otherwise

Mask bit for PTW.

| PTW | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).PTW is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).PTW is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### SWIO, bit [1]

Mask bit for SWIO.

| SWIO | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).SWIO is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).SWIO is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### VM, bit [0]

Mask bit for VM.

| VM | Meaning |
| --- | --- |
| 0b0 | [HCR_EL2](AArch64-hcr_el2.md).VM is writable. |
| 0b1 | [HCR_EL2](AArch64-hcr_el2.md).VM is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, HCRMASK_EL2
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0001, CRm = 0b0101, op2 = 0b110)`

```asl
if !(IsFeatureImplemented(FEAT_SRMASK2) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR2_EL3().SRMASK2En == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCRX_EL2_NVTGE() == '1' && (!HaveEL(EL3) || SCR2_EL3().SRMASK2En == '1') then
        X{64}(t) = NVHCRMASK_EL2();
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && IsFeatureImplemented(FEAT_SCR2) && SCR2_EL3().SRMASK2En == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = HCRMASK_EL2();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = HCRMASK_EL2();
end;
```

```asm
MSR HCRMASK_EL2, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0001, CRm = 0b0101, op2 = 0b110)`

```asl
if !(IsFeatureImplemented(FEAT_SRMASK2) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR2_EL3().SRMASK2En == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCRX_EL2_NVTGE() == '1' && (!HaveEL(EL3) || SCR2_EL3().SRMASK2En == '1') then
        if !IsZero(NVHCRMASK_EL2()) then
            Undefined();
        else
            NVHCRMASK_EL2() = X{64}(t);
        end;
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && IsFeatureImplemented(FEAT_SCR2) && SCR2_EL3().SRMASK2En == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif !IsZero(HCRMASK_EL2()) then
        Undefined();
    else
        HCRMASK_EL2() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    HCRMASK_EL2() = X{64}(t);
end;
```
