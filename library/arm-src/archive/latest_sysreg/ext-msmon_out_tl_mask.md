# MSMON_OUT_TL_MASK — MPAM PMG Translation Egress Mask Control Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-msmon_out_tl_mask.html)

Configures the mask value used to calculate translation PMGs for egress PMGs that do not have direct translation.

### Configuration

The power domain of MSMON_OUT_TL_MASK is **IMPLEMENTATION DEFINED**.

This register is present only when FEAT_MPAMv2_MSC is implemented, MPAMF_IDR.HAS_OUT_TL == '1', and MPAMF_PMG_OUT_TL_IDR.BASE_MASK == '1'. Otherwise, direct accesses to MSMON_OUT_TL_MASK are **RES0**.

The effects of this register are unaffected by Resource instance selection, if implemented and identified by [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS.

The power and reset domain of each MSC component is specific to that component.

### Attributes

MSMON_OUT_TL_MASK is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:5]` | RES0 |
| `[4:0]` | MASK_WD |

#### Bits [31:5]

Reserved, **RES0**.

#### MASK_WD, bits [4:0]

Value used to calculate the mask as 2<sup>MASK_WD</sup>-1. The mask is then used to calculate the egress translation of PMGs that do not have a direct translation configured.

## Accessing MSMON_OUT_TL_MASK

#### MSMON_OUT_TL_MASK can be accessed through the memory-mapped interfaces

| Component | Offset |
| --- | --- |
| MPAM | `0x2438` |

Accesses to this register are **RW**.
