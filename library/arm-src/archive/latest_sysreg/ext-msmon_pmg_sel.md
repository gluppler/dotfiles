# MSMON_PMG_SEL — MPAM PMG Selection Control Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-msmon_pmg_sel.html)

Selects the PMG to configure by subsequent writes to control registers.

### Configuration

The power domain of MSMON_PMG_SEL is **IMPLEMENTATION DEFINED**.

This register is present only when FEAT_MPAMv2_MSC is implemented and FEAT_MPAM_MSC_DOMAINS is implemented. Otherwise, direct accesses to MSMON_PMG_SEL are **RES0**.

If the MSC is implemented as shared by multiple physical address spaces, [MSMON_PMG_SEL](ext-msmon_pmg_sel.md) is banked for each physical address space that shares the MSC.

The power and reset domain of each MSC component is specific to that component.

### Attributes

MSMON_PMG_SEL is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:18]` | RES0 |
| `[17]` | INGRESS_TL |
| `[16]` | RES0 |
| `[15:0]` | PMG |

#### Bits [31:18]

Reserved, **RES0**.

#### INGRESS_TL, bit [17] when (MPAMF_IDR.HAS_IN_TL == '1' and MPAMF_PMG_IN_TL_IDR.DIRECT == '1') or (MPAMF_IDR.HAS_OUT_TL == '1' and MPAMF_PMG_OUT_TL_IDR.DIRECT == '1')

Controls if the value in [MSMON_PMG_SEL](ext-msmon_pmg_sel.md).PMG is used for either ingress translation configuration, or PMG-sensitive behavior and egress translation configuration.

| INGRESS_TL | Meaning |
| --- | --- |
| 0b0 | [MSMON_PMG_SEL](ext-msmon_pmg_sel.md).PMG is used on configuration of PMG-sensitive behavior. If [MPAMF_IDR](ext-mpamf_idr.md).HAS_OUT_TL is 1 and [MPAMF_PMG_OUT_TL_IDR](ext-mpamf_pmg_out_tl_idr.md).DIRECT is 1, [MSMON_PMG_SEL](ext-msmon_pmg_sel.md).PMG is also used on configuration of a direct egress translation as the source PMG to be translated. |
| 0b1 | [MSMON_PMG_SEL](ext-msmon_pmg_sel.md).PMG is used on configuration of a direct ingress translation as the source PMG to be translated. |

Accessing this field has the following behavior:

- Access to this field is **RAZ/WI** if any of the following are true:
  - MPAMF_IDR.HAS_IN_TL == '0'.
  - MPAMF_PMG_IN_TL_IDR.DIRECT == '0'.
- Otherwise, access to this field is **RW**.

#### Otherwise

Reserved, **RES0**.

#### Bit [16]

Reserved, **RES0**.

#### PMG, bits [15:0]

Selects the PMG to configure by subsequent writes to control registers.

Reads and writes to other MSMON registers with PMG-sensitive behavior are indexed by the value of this field to access the configuration for a single PMG.

## Accessing MSMON_PMG_SEL

#### MSMON_PMG_SEL can be accessed through the memory-mapped interfaces

| Component | Offset |
| --- | --- |
| MPAM | `0x2500` |

Accesses to this register are **RW**.
