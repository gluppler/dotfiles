# MPAMCFG_OUT_TL_MASK — MPAM Egress PARTID Translation Mask Configuration Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-mpamcfg_out_tl_mask.html)

Configures the mask value used to calculate translation PARTIDs for egress PARTIDs that do not have direct translation.

### Configuration

The power domain of MPAMCFG_OUT_TL_MASK is **IMPLEMENTATION DEFINED**.

This register is present only when FEAT_MPAM_MSC_DOMAINS is implemented, MPAMF_IDR.HAS_OUT_TL == '1', and MPAMF_OUT_TL_IDR.HAS_BASE_MASK == '1'. Otherwise, direct accesses to MPAMCFG_OUT_TL_MASK are **RES0**.

The power and reset domain of each MSC component is specific to that component.

### Attributes

MPAMCFG_OUT_TL_MASK is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:5]` | RES0 |
| `[4:0]` | MASK_WD |

#### Bits [31:5]

Reserved, **RES0**.

#### MASK_WD, bits [4:0]

Value used to calculate the mask as 2<sup>MASK_WD</sup>-1. The mask is then used to calculate the egress translation of PARTIDs that do not have a direct translation configured.

## Accessing MPAMCFG_OUT_TL_MASK

If both FEAT_MPAM and FEAT_RME are implemented, the following statements apply:

- In a system that supports Secure, Non-secure, Root, and Realm memory maps, there must be MPAM feature pages in all four address maps:
- MPAMCFG_OUT_TL_MASK_s must only be accessible from the Secure MPAM feature page.
- MPAMCFG_OUT_TL_MASK_ns must only be accessible from the Non-secure MPAM feature page.
- MPAMCFG_OUT_TL_MASK_rt must only be accessible from the Root MPAM feature page.
- MPAMCFG_OUT_TL_MASK_rl must only be accessible from the Realm MPAM feature page.
- MPAMCFG_OUT_TL_MASK_s, MPAMCFG_OUT_TL_MASK_ns, MPAMCFG_OUT_TL_MASK_rt, and MPAMCFG_OUT_TL_MASK_rl must be separate registers:
- The Secure instance (MPAMCFG_OUT_TL_MASK_s) accesses the egress PARTID translation mask used for Secure PARTIDs.
- The Non-secure instance (MPAMCFG_OUT_TL_MASK_ns) accesses the egress PARTID translation mask used for Non-secure PARTIDs.
- The Root instance (MPAMCFG_OUT_TL_MASK_rt) accesses the egress PARTID translation mask used for Root PARTIDs.
- The Realm instance (MPAMCFG_OUT_TL_MASK_rl) accesses the egress PARTID translation mask used for Realm PARTIDs.

When RIS is implemented, loads and stores to MPAMCFG_OUT_TL_MASK access the egress PARTID translation mask configuration settings without being affected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS.

#### MPAMCFG_OUT_TL_MASK can be accessed through the memory-mapped interfaces

| Component | Offset |
| --- | --- |
| MPAM | `0x3218` |

When FEAT_MPAMv2_MSC is implemented, accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_s | `0x3218` | MPAMCFG_OUT_TL_MASK_s |

When FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented, accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_ns | `0x3218` | MPAMCFG_OUT_TL_MASK_ns |

When FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented, accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rt | `0x3218` | MPAMCFG_OUT_TL_MASK_rt |

When FEAT_RME is implemented and (FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented), accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rl | `0x3218` | MPAMCFG_OUT_TL_MASK_rl |

When FEAT_RME is implemented and (FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented), accesses to this register are **RW**.
