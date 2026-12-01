# MPAMCFG_MBW_PBM<n>, n = 0 - 127 — MPAM Bandwidth Portion Bitmap Partition Configuration Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-mpamcfg_mbw_pbmn.html)

The MPAMCFG_MBW_PBM\<n\> register array gives access to the memory bandwidth portion bitmap. Each register in the array is a read/write register that configures whether a PARTID is allowed to allocate bandwidth portions within a range.

The range of portions covered in MPAMCFG_MBW_PBM\<n\> is from portion <32*n> to portion <32*n +31>.

After setting [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md) with a PARTID, software writes to one or more of the MPAMCFG_MBW_PBM\<n\> registers to configure with bandwidth portions the PARTID is allowed to allocate.

The MPAMCFG_MBW_PBM\<n\> register that contains the bitmap bit corresponding to memory bandwidth portion p has n equal to p[11:5]. The field, P\<x\> of that MPAMCFG_MBW_PBM\<n\> register that contains the bitmap bit corresponding to memory bandwidth portion p has \<x\> equal to p[4:0].

### Configuration

The power domain of MPAMCFG_MBW_PBM\<n\> is **IMPLEMENTATION DEFINED**.

This register is present only when (FEAT_MPAMv0p1 is implemented, or FEAT_MPAMv1p0 is implemented, or FEAT_MPAMv2_MSC is implemented), MPAMF_IDR.HAS_MBW_PART == '1', and MPAMF_MBW_IDR.HAS_PBM == '1'. Otherwise, direct accesses to MPAMCFG_MBW_PBM\<n\> are **RES0**.

If [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS is 1, the control settings accessed are those of the resource instance currently selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS and the PARTID selected by MPAMCFG_PART_SEL.PARTID_SEL.

If FEAT_MPAMv0p1 or FEAT_MPAMv1p0 is implemented, then the following statements apply:

- The MPAMCFG_MBW_PBM\<n\>_s registers control the bandwidth portion bitmap for the Secure PARTID selected by the Secure instance of [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).
- The MPAMCFG_MBW_PBM\<n\>_ns registers control the bandwidth portion bitmap for the Non-secure PARTID selected by the Non-secure instance of [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).
- If FEAT_RME is implemented, then the following statements also apply:
  - The MPAMCFG_MBW_PBM\<n\>_rt registers control the bandwidth portion bitmap for the Root PARTID selected by the Root instance of [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).
  - The MPAMCFG_MBW_PBM\<n\>_rl registers control the bandwidth portion bitmap for the Realm PARTID selected by the Realm instance of [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).

The power and reset domain of each MSC component is specific to that component.

### Attributes

MPAMCFG_MBW_PBM\<n\> is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | P31 |
| `[30]` | P30 |
| `[29]` | P29 |
| `[28]` | P28 |
| `[27]` | P27 |
| `[26]` | P26 |
| `[25]` | P25 |
| `[24]` | P24 |
| `[23]` | P23 |
| `[22]` | P22 |
| `[21]` | P21 |
| `[20]` | P20 |
| `[19]` | P19 |
| `[18]` | P18 |
| `[17]` | P17 |
| `[16]` | P16 |
| `[15]` | P15 |
| `[14]` | P14 |
| `[13]` | P13 |
| `[12]` | P12 |
| `[11]` | P11 |
| `[10]` | P10 |
| `[9]` | P9 |
| `[8]` | P8 |
| `[7]` | P7 |
| `[6]` | P6 |
| `[5]` | P5 |
| `[4]` | P4 |
| `[3]` | P3 |
| `[2]` | P2 |
| `[1]` | P1 |
| `[0]` | P0 |

#### P<x>, bit [x], for x = 31 to 0

Portion allocation control bit. Each bandwidth portion allocation control bit MPAMCFG_MBW_PBM\<n\>.P\<x\> grants permission to the PARTID selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md) to allocate bandwidth within bandwidth portion <32*n> + \<x\>.

| P\<x\> | Meaning |
| --- | --- |
| 0b0 | The PARTID is not permitted to allocate into bandwidth portion <32*n> + \<x\>. |
| 0b1 | The PARTID is permitted to allocate within bandwidth portion <32*n> + \<x\>. |

The number of bits in the bandwidth portion partitioning bit map of this component is given in [MPAMF_MBW_IDR](ext-mpamf_mbw_idr.md).BWPBM_WD. BWPBM_WD contains a value from 1 to 2<sup>12</sup>, inclusive. Values of [MPAMF_MBW_IDR](ext-mpamf_mbw_idr.md).BWPBM_WD greater than 32 require a group of 32-bit registers to access the bandwidth portion bitmap, up to 128 32-bit registers.

When (n * 32) + x > UInt(MPAMF_MBW_IDR().BWPBM_WD), access to this field is ****RES0****.

## Accessing MPAMCFG_MBW_PBM<n>

If both FEAT_MPAM and FEAT_RME are implemented, the following statements apply:

- In a system that supports Secure, Non-secure, Root, and Realm memory maps, there must be MPAM feature pages in all four address maps:
- MPAMCFG_MBW_PBM\<n\>_s must only be accessible from the Secure MPAM feature page.
- MPAMCFG_MBW_PBM\<n\>_ns must only be accessible from the Non-secure MPAM feature page.
- MPAMCFG_MBW_PBM\<n\>_rt must only be accessible from the Root MPAM feature page.
- MPAMCFG_MBW_PBM\<n\>_rl must only be accessible from the Realm MPAM feature page.
- MPAMCFG_MBW_PBM\<n\>_s, MPAMCFG_MBW_PBM\<n\>_ns, MPAMCFG_MBW_PBM\<n\>_rt, and MPAMCFG_MBW_PBM\<n\>_rl must be separate registers:
- The Secure instance (MPAMCFG_MBW_PBM\<n\>_s) accesses the memory bandwidth portion bitmap used for Secure PARTIDs.
- The Non-secure instance (MPAMCFG_MBW_PBM\<n\>_ns) accesses the memory bandwidth portion bitmap used for Non-secure PARTIDs.
- The Root instance (MPAMCFG_MBW_PBM\<n\>_rt) accesses the memory bandwidth portion bitmap used for Root PARTIDs.
- The Realm instance (MPAMCFG_MBW_PBM\<n\>_rl) accesses the memory bandwidth portion bitmap used for Realm PARTIDs.

When RIS is implemented, loads and stores to MPAMCFG_MBW_PBM\<n\> access the memory bandwidth portion bitmap configuration settings for the bandwidth resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS and the PARTID selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).PARTID_SEL.

When RIS is not implemented, loads and stores to MPAMCFG_MBW_PBM\<n\> access the memory bandwidth portion bitmap configuration settings for the PARTID selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).PARTID_SEL.

When PARTID narrowing is implemented, loads and stores to MPAMCFG_MBW_PBM\<n\> access the memory bandwidth portion bitmap configuration settings for the internal PARTID selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).PARTID_SEL, and [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).INTERNAL must be 1.

When PARTID narrowing is not implemented, loads and stores to MPAMCFG_MBW_PBM\<n\> access the memory bandwidth portion bitmap configuration settings for the request PARTID selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).PARTID_SEL, and [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).INTERNAL must be 0.

#### MPAMCFG_MBW_PBM<n> can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_s | `0x2000` + (4 * n) | MPAMCFG_MBW_PBM\<n\>_s |

When FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented, accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_ns | `0x2000` + (4 * n) | MPAMCFG_MBW_PBM\<n\>_ns |

When FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented, accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rt | `0x2000` + (4 * n) | MPAMCFG_MBW_PBM\<n\>_rt |

When FEAT_RME is implemented and (FEAT_MPAMv0p1 is implemented or FEAT_MPAMv1p0 is implemented), accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rl | `0x2000` + (4 * n) | MPAMCFG_MBW_PBM\<n\>_rl |

When FEAT_RME is implemented and (FEAT_MPAMv0p1 is implemented or FEAT_MPAMv1p0 is implemented), accesses to this register are **RW**.
