# MSMON_OUT_TL — MPAM PMG Translation Egress Control Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-msmon_out_tl.html)

Enables egress PMG translation and configures direct egress PMG translations.

### Configuration

The power domain of MSMON_OUT_TL is **IMPLEMENTATION DEFINED**.

This register is present only when FEAT_MPAMv2_MSC is implemented and MPAMF_IDR.HAS_OUT_TL == '1'. Otherwise, direct accesses to MSMON_OUT_TL are **RES0**.

The effects of this register are unaffected by Resource instance selection, if implemented and identified by [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS.

The power and reset domain of each MSC component is specific to that component.

### Attributes

MSMON_OUT_TL is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | ENABLE |
| `[30:16]` | RES0 |
| `[15:0]` | PMGTL |

#### ENABLE, bit [31]

Enables egress PMG translation in the MSC.

| ENABLE | Meaning |
| --- | --- |
| 0b0 | Egress PMG translation is disabled. |
| 0b1 | Egress PMG translation is enabled. |

The value of this field has no effect on the ability of the MSC to create direct egress translation configurations.

#### Bits [30:16]

Reserved, **RES0**.

#### PMGTL, bits [15:0] when MPAMF_PMG_OUT_TL_IDR.DIRECT == '1'

Value configured as the result of a direct PMG translation of the egress PMG configured in [MSMON_PMG_SEL](ext-msmon_pmg_sel.md).PMG when [MSMON_PMG_SEL](ext-msmon_pmg_sel.md).INGRESS_TL is 0.

#### Otherwise

Reserved, **RES0**.

## Accessing MSMON_OUT_TL

#### MSMON_OUT_TL can be accessed through the memory-mapped interfaces

| Component | Offset |
| --- | --- |
| MPAM | `0x2428` |

Accesses to this register are **RW**.
