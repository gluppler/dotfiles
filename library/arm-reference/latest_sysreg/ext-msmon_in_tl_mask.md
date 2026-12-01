# MSMON_IN_TL_MASK — MPAM PMG Translation Ingress Mask Control Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-msmon_in_tl_mask.html)

Configures the mask value used to calculate translation PMGs for ingress PMGs that do not have direct translation.

### Configuration

The power domain of MSMON_IN_TL_MASK is **IMPLEMENTATION DEFINED**.

This register is present only when FEAT_MPAMv2_MSC is implemented, MPAMF_IDR.HAS_IN_TL == '1', and MPAMF_PMG_IN_TL_IDR.BASE_MASK == '1'. Otherwise, direct accesses to MSMON_IN_TL_MASK are **RES0**.

The effects of this register are unaffected by Resource instance selection, if implemented and identified by [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS.

The power and reset domain of each MSC component is specific to that component.

### Attributes

MSMON_IN_TL_MASK is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:5]` | RES0 |
| `[4:0]` | MASK_WD |

#### Bits [31:5]

Reserved, **RES0**.

#### MASK_WD, bits [4:0]

Value used to calculate the mask as 2<sup>MASK_WD</sup>-1. The mask is then used to calculate the ingress translation of PMGs that do not have a direct translation configured.

## Accessing MSMON_IN_TL_MASK

#### MSMON_IN_TL_MASK can be accessed through the memory-mapped interfaces

| Component | Offset |
| --- | --- |
| MPAM | `0x2420` |

Accesses to this register are **RW**.
