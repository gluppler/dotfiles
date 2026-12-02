# MSMON_SEL_ROOTCR — MPAM Monitor Selection Root Control Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-msmon_sel_rootcr.html)

Allows Root software to select a monitor instance to be assigned to a physical address space.

### Configuration

The power domain of MSMON_SEL_ROOTCR is **IMPLEMENTATION DEFINED**.

This register is present only when FEAT_MPAMv2_MSC is implemented, FEAT_RME is implemented, FEAT_MPAM_MSC_MSMON is implemented, and ((FEAT_MPAM_CSA is implemented and MPAMF_CSAMON_IDR.HAS_MON_SEC == '1'), or (MPAMF_MSMON_IDR.MSMON_CSU == '1' and MPAMF_CSUMON_IDR.HAS_MON_SEC == '1'), or (MPAMF_MSMON_IDR.MSMON_MBWU == '1' and MPAMF_MBWUMON_IDR.HAS_MON_SEC == '1')). Otherwise, direct accesses to MSMON_SEL_ROOTCR are **RES0**.

The power and reset domain of each MSC component is specific to that component.

### Attributes

MSMON_SEL_ROOTCR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:28]` | RES0 |
| `[27:24]` | RIS |
| `[23:16]` | RES0 |
| `[15:0]` | MON_SEL |

#### Bits [31:28]

Reserved, **RES0**.

#### RIS, bits [27:24] when MPAMF_IDR.HAS_RIS == '1'

Index of the resource instance to which the selected monitor instance is associated.

#### Otherwise

Reserved, **RES0**.

#### Bits [23:16]

Reserved, **RES0**.

#### MON_SEL, bits [15:0]

Index of the selected monitor instance to be assigned to a physical address space.

## Accessing MSMON_SEL_ROOTCR

#### MSMON_SEL_ROOTCR can be accessed through the memory-mapped interfaces

| Component | Offset |
| --- | --- |
| MPAM | `0x2208` |

Accessible as follows:

- When an access is not Root, accesses to this register are **RAZ/WI**.
- Otherwise, accesses to this register are **RW**.
