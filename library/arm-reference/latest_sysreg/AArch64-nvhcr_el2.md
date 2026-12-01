# NVHCR_EL2 — Nested Virtual Hypervisor Configuration Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-nvhcr_el2.html)

Provides storage for a virtual view of [HCR_EL2](AArch64-hcr_el2.md) under nested virtualization. Except for the TGE bit, all bits in this register are simply stateful and have no effect on PE behavior.

### Configuration

This register is present only when FEAT_NV3 is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to NVHCR_EL2 are **UNDEFINED**.

### Attributes

NVHCR_EL2 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:60]` | TWEDEL |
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
| `[11:10]` | BSU |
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

#### TWEDEL, bits [63:60] when FEAT_TWED is implemented

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).TWEDEL under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRMASK_EL2.TWEDEL == '1'.

#### Otherwise

Reserved, **RES0**.

#### TWEDEn, bit [59] when FEAT_TWED is implemented

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).TWEDEn under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRMASK_EL2.TWEDEn == '1'.

#### Otherwise

Reserved, **RES0**.

#### TID5, bit [58] when FEAT_MTE2 is implemented

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).TID5 under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRMASK_EL2.TID5 == '1'.

#### Otherwise

Reserved, **RES0**.

#### DCT, bit [57] when FEAT_MTE2 is implemented and ID_AA64MMFR2_EL1.HCRMAC == '1111'

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).DCT under nested virtualization.

This field is **RES0**.

#### when FEAT_MTE2 is implemented

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).DCT under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRMASK_EL2.DCT == '1'.

#### Otherwise

Reserved, **RES0**.

#### ATA, bit [56] when FEAT_MTE2 is implemented

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).ATA under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRMASK_EL2.ATA == '1'.

#### Otherwise

Reserved, **RES0**.

#### TTLBOS, bit [55] when FEAT_EVT is implemented

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).TTLBOS under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRMASK_EL2.TTLBOS == '1'.

#### Otherwise

Reserved, **RES0**.

#### TTLBIS, bit [54] when FEAT_EVT is implemented

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).TTLBIS under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRMASK_EL2.TTLBIS == '1'.

#### Otherwise

Reserved, **RES0**.

#### EnSCXT, bit [53] when FEAT_CSV2_2 is implemented

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).EnSCXT under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRMASK_EL2.EnSCXT == '1'.

#### Otherwise

Reserved, **RES0**.

#### TOCU, bit [52] when FEAT_EVT is implemented

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).TOCU under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRMASK_EL2.TOCU == '1'.

#### Otherwise

Reserved, **RES0**.

#### AMVOFFEN, bit [51] when FEAT_AMUv1p1 is implemented

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).AMVOFFEN under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRMASK_EL2.AMVOFFEN == '1'.

#### Otherwise

Reserved, **RES0**.

#### TICAB, bit [50] when FEAT_EVT is implemented

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).TICAB under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRMASK_EL2.TICAB == '1'.

#### Otherwise

Reserved, **RES0**.

#### TID4, bit [49] when FEAT_EVT is implemented

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).TID4 under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRMASK_EL2.TID4 == '1'.

#### Otherwise

Reserved, **RES0**.

#### GPF, bit [48] when FEAT_RME is implemented

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).GPF under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRMASK_EL2.GPF == '1'.

#### Otherwise

Reserved, **RES0**.

#### FIEN, bit [47] when FEAT_RASv1p1 is implemented

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).FIEN under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRMASK_EL2.FIEN == '1'.

#### Otherwise

Reserved, **RES0**.

#### FWB, bit [46] when FEAT_S2FWB is implemented and ID_AA64MMFR2_EL1.HCRMAC == '1111'

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).FWB under nested virtualization.

This field is **RES1**.

#### when FEAT_S2FWB is implemented

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).FWB under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRMASK_EL2.FWB == '1'.

#### Otherwise

Reserved, **RES0**.

#### NV2, bit [45] when FEAT_NV2 is implemented

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).NV2 under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRMASK_EL2.NV2 == '1'.

#### Otherwise

Reserved, **RES0**.

#### AT, bit [44] when FEAT_NV is implemented

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).AT under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRMASK_EL2.AT == '1'.

#### Otherwise

Reserved, **RES0**.

#### NV1, bit [43] when FEAT_NV is implemented

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).NV1 under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRMASK_EL2.NV1 == '1'.

#### Otherwise

Reserved, **RES0**.

#### NV, bit [42] when FEAT_NV is implemented

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).NV under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRMASK_EL2.NV == '1'.

#### Otherwise

Reserved, **RES0**.

#### API, bit [41] when FEAT_PAuth is implemented

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).API under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRMASK_EL2.API == '1'.

#### Otherwise

Reserved, **RES0**.

#### APK, bit [40] when FEAT_PAuth is implemented

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).APK under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRMASK_EL2.APK == '1'.

#### Otherwise

Reserved, **RES0**.

#### Bits [39:38]

Reserved, **RES0**.

#### TEA, bit [37] when FEAT_RAS is implemented

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).TEA under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRMASK_EL2.TEA == '1'.

#### Otherwise

Reserved, **RES0**.

#### TERR, bit [36] when FEAT_RAS is implemented

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).TERR under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRMASK_EL2.TERR == '1'.

#### Otherwise

Reserved, **RES0**.

#### TLOR, bit [35] when FEAT_LOR is implemented

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).TLOR under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRMASK_EL2.TLOR == '1'.

#### Otherwise

Reserved, **RES0**.

#### E2H, bit [34] when FEAT_VHE is implemented and FEAT_E2H0 is implemented

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).E2H under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRMASK_EL2.E2H == '1'.

#### when FEAT_VHE is implemented

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).E2H under nested virtualization.

This field is **RES1**.

#### Otherwise

Reserved, **RES0**.

#### ID, bit [33] when ID_AA64MMFR2_EL1.HCRMAC == '1111'

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).ID under nested virtualization.

This field is **RES0**.

#### Otherwise

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).ID under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRMASK_EL2.ID == '1'.

#### CD, bit [32] when ID_AA64MMFR2_EL1.HCRMAC == '1111'

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).CD under nested virtualization.

This field is **RES0**.

#### Otherwise

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).CD under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRMASK_EL2.CD == '1'.

#### RW, bit [31] when FEAT_AA32EL1 is implemented

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).RW under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TRVM, bit [30]

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).TRVM under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRMASK_EL2.TRVM == '1'.

#### HCD, bit [29] when EL3 is not implemented

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).HCD under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - NVHCRMASK_EL2.HCD == '1'.

#### Otherwise

Reserved, **RES0**.

#### TDZ, bit [28]

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).TDZ under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRMASK_EL2.TDZ == '1'.

#### TGE, bit [27]

Guest TGE control bit.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRMASK_EL2.TGE == '1'.

#### TVM, bit [26]

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).TVM under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRMASK_EL2.TVM == '1'.

#### TTLB, bit [25]

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).TTLB under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRMASK_EL2.TTLB == '1'.

#### TPU, bit [24]

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).TPU under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRMASK_EL2.TPU == '1'.

#### TPCP, bit [23]

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).TPCP under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRMASK_EL2.TPCP == '1'.

#### TSW, bit [22]

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).TSW under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRMASK_EL2.TSW == '1'.

#### TACR, bit [21]

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).TACR under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRMASK_EL2.TACR == '1'.

#### TIDCP, bit [20]

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).TIDCP under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRMASK_EL2.TIDCP == '1'.

#### TSC, bit [19]

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).TSC under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRMASK_EL2.TSC == '1'.

#### TID3, bit [18]

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).TID3 under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRMASK_EL2.TID3 == '1'.

#### TID2, bit [17]

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).TID2 under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRMASK_EL2.TID2 == '1'.

#### TID1, bit [16]

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).TID1 under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRMASK_EL2.TID1 == '1'.

#### TID0, bit [15] when FEAT_AA32 is implemented

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).TID0 under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRMASK_EL2.TID0 == '1'.

#### Otherwise

Reserved, **RES0**.

#### TWE, bit [14]

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).TWE under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRMASK_EL2.TWE == '1'.

#### TWI, bit [13]

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).TWI under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRMASK_EL2.TWI == '1'.

#### DC, bit [12] when ID_AA64MMFR2_EL1.HCRMAC == '1111'

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).DC under nested virtualization.

This field is **RES0**.

#### Otherwise

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).DC under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRMASK_EL2.DC == '1'.

#### BSU, bits [11:10]

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).BSU under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRMASK_EL2.BSU == '1'.

#### FB, bit [9]

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).FB under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRMASK_EL2.FB == '1'.

#### VSE, bit [8]

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).VSE under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRMASK_EL2.VSE == '1'.

#### VI, bit [7]

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).VI under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRMASK_EL2.VI == '1'.

#### VF, bit [6]

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).VF under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRMASK_EL2.VF == '1'.

#### AMO, bit [5]

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).AMO under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRMASK_EL2.AMO == '1'.

#### IMO, bit [4]

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).IMO under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRMASK_EL2.IMO == '1'.

#### FMO, bit [3]

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).FMO under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRMASK_EL2.FMO == '1'.

#### PTW, bit [2] when ID_AA64MMFR2_EL1.HCRMAC == '1111'

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).PTW under nested virtualization.

This field is **RES1**.

#### Otherwise

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).PTW under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRMASK_EL2.PTW == '1'.

#### SWIO, bit [1]

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).SWIO under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRMASK_EL2.SWIO == '1'.

#### VM, bit [0]

Storage for the virtual view of [HCR_EL2](AArch64-hcr_el2.md).VM under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRMASK_EL2.VM == '1'.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, NVHCR_EL2
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0001, CRm = 0b0101, op2 = 0b000)`

```asl
if !(IsFeatureImplemented(FEAT_NV3) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR2_EL3().NV3En == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if IsFeatureImplemented(FEAT_NV3) && EffectiveHCRX_EL2_NVTGE() == '1' then
        X{64}(t) = NVMem(0x078);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && IsFeatureImplemented(FEAT_SCR2) && SCR2_EL3().NV3En == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = NVHCR_EL2();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = NVHCR_EL2();
end;
```

```asm
MSR NVHCR_EL2, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0001, CRm = 0b0101, op2 = 0b000)`

```asl
if !(IsFeatureImplemented(FEAT_NV3) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR2_EL3().NV3En == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if IsFeatureImplemented(FEAT_NV3) && EffectiveHCRX_EL2_NVTGE() == '1' then
        NVMem(0x078) = X{64}(t);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && IsFeatureImplemented(FEAT_SCR2) && SCR2_EL3().NV3En == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        NVHCR_EL2() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    NVHCR_EL2() = X{64}(t);
end;
```
