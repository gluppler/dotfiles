# MPAMF_PMG_IN_TL_IDR — MPAM PMG Translation Ingress Identification Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-mpamf_pmg_in_tl_idr.html)

Reports the capabilities and properties of the ingress PMG translation feature of the MSC.

### Configuration

The power domain of MPAMF_PMG_IN_TL_IDR is **IMPLEMENTATION DEFINED**.

This register is present only when FEAT_MPAMv2_MSC is implemented and MPAMF_IDR.HAS_IN_TL == '1'. Otherwise, direct accesses to MPAMF_PMG_IN_TL_IDR are **RES0**.

The power and reset domain of each MSC component is specific to that component.

### Attributes

MPAMF_PMG_IN_TL_IDR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | DIRECT |
| `[30]` | BASE_MASK |
| `[29:16]` | RES0 |
| `[15:0]` | PMGTL_MAX |

#### DIRECT, bit [31]

Reports support for direct translation of PMG at ingress to the MSC.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| DIRECT | Meaning |
| --- | --- |
| 0b0 | Direct translation of PMG at ingress to the MSC is not supported. |
| 0b1 | Direct translation of PMG at ingress to the MSC is supported. Direct translations are configured in [MSMON_IN_TL](ext-msmon_in_tl.md). |

Access to this field is **RO**.

#### BASE_MASK, bit [30]

Reports support for calculated translation of PMG at ingress to the MSC, using a configurable base and mask.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| BASE_MASK | Meaning |
| --- | --- |
| 0b0 | Calculated translation of PMG at ingress to the MSC using a configurable base and mask is not supported. |
| 0b1 | Calculated translation of PMG at ingress to the MSC using a configurable base and mask is supported. Direct translation takes precedence. Base and mask are configured in [MSMON_IN_TL_BASE](ext-msmon_in_tl_base.md) and [MSMON_IN_TL_MASK](ext-msmon_in_tl_mask.md). |

Access to this field is **RO**.

#### Bits [29:16]

Reserved, **RES0**.

#### PMGTL_MAX, bits [15:0] when MPAMF_PMG_IN_TL_IDR.DIRECT == '1'

Reports the maximum value of PMG translation supported for direct translations at ingress to the MSC, as configured in [MSMON_IN_TL](ext-msmon_in_tl.md).PMGTL.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

## Accessing MPAMF_PMG_IN_TL_IDR

#### MPAMF_PMG_IN_TL_IDR can be accessed through the memory-mapped interfaces

| Component | Offset |
| --- | --- |
| MPAM | `0x2400` |

Accesses to this register are **RO**.
