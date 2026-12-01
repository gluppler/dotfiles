# MSMON_IN_TL — MPAM PMG Translation Ingress Control Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-msmon_in_tl.html)

Enables ingress PMG translation and configures direct ingress PMG translations.

### Configuration

The power domain of MSMON_IN_TL is **IMPLEMENTATION DEFINED**.

This register is present only when FEAT_MPAMv2_MSC is implemented and MPAMF_IDR.HAS_IN_TL == '1'. Otherwise, direct accesses to MSMON_IN_TL are **RES0**.

The effects of this register are unaffected by Resource instance selection, if implemented and identified by [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS.

The power and reset domain of each MSC component is specific to that component.

### Attributes

MSMON_IN_TL is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | ENABLE |
| `[30:16]` | RES0 |
| `[15:0]` | PMGTL |

#### ENABLE, bit [31]

Enables ingress PMG translation in the MSC.

| ENABLE | Meaning |
| --- | --- |
| 0b0 | Ingress PMG translation is disabled. |
| 0b1 | Ingress PMG translation is enabled. |

The value of this field has no effect on the ability of the MSC to create direct ingress translation configurations.

#### Bits [30:16]

Reserved, **RES0**.

#### PMGTL, bits [15:0] when MPAMF_PMG_IN_TL_IDR.DIRECT == '1'

Value configured as the result of a direct PMG translation of the ingress PMG configured in [MSMON_PMG_SEL](ext-msmon_pmg_sel.md).PMG when [MSMON_PMG_SEL](ext-msmon_pmg_sel.md).INGRESS_TL is 1.

#### Otherwise

Reserved, **RES0**.

## Accessing MSMON_IN_TL

#### MSMON_IN_TL can be accessed through the memory-mapped interfaces

| Component | Offset |
| --- | --- |
| MPAM | `0x2410` |

Accesses to this register are **RW**.
