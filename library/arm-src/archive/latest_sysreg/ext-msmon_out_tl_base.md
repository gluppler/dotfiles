# MSMON_OUT_TL_BASE — MPAM PMG Translation Egress Base Control Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-msmon_out_tl_base.html)

Configures the base value used to calculate translation PMGs for egress PMGs that do not have direct translation.

### Configuration

The power domain of MSMON_OUT_TL_BASE is **IMPLEMENTATION DEFINED**.

This register is present only when FEAT_MPAMv2_MSC is implemented, MPAMF_IDR.HAS_OUT_TL == '1', and MPAMF_PMG_OUT_TL_IDR.BASE_MASK == '1'. Otherwise, direct accesses to MSMON_OUT_TL_BASE are **RES0**.

The effects of this register are unaffected by Resource instance selection, if implemented and identified by [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS.

The power and reset domain of each MSC component is specific to that component.

### Attributes

MSMON_OUT_TL_BASE is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:16]` | RES0 |
| `[15:0]` | BASE |

#### Bits [31:16]

Reserved, **RES0**.

#### BASE, bits [15:0]

Base value used to calculate the egress translation of PMGs that do not have a direct translation configured.

## Accessing MSMON_OUT_TL_BASE

#### MSMON_OUT_TL_BASE can be accessed through the memory-mapped interfaces

| Component | Offset |
| --- | --- |
| MPAM | `0x2430` |

Accesses to this register are **RW**.
