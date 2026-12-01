# MSMON_OFLOW_MSI_ADDR_L — MPAM Monitor Overflow MSI Low-part Address Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-msmon_oflow_msi_addr_l.html)

MSMON_OFLOW_MSI_ADDR_L is a 32-bit read/write register for the low part of the MPAM monitor MSI address.

### Configuration

The power domain of MSMON_OFLOW_MSI_ADDR_L is **IMPLEMENTATION DEFINED**.

This register is present only when (FEAT_MPAMv1p1 is implemented or FEAT_MPAMv2_MSC is implemented) and MPAMF_MSMON_IDR.HAS_OFLW_MSI == '1'. Otherwise, direct accesses to MSMON_OFLOW_MSI_ADDR_L are **RES0**.

If FEAT_MPAMv1p1 is implemented, then the following statements apply:

- MSMON_OFLOW_MSI_ADDR_L_s is the low part of the MSI write address for overflow interrupts from Secure monitor instances.
- MSMON_OFLOW_MSI_ADDR_L_ns is the low part of the MSI write address for overflow interrupts from Non-secure monitor instances.
- If FEAT_RME is implemented, then the following statements also apply:
  - MSMON_OFLOW_MSI_ADDR_L_rt is the low part of the MSI write address for overflow interrupts from Root monitor instances.
  - MSMON_OFLOW_MSI_ADDR_L_rl is the low part of the MSI write address for overflow interrupts from Realm monitor instances.

[MSMON_OFLOW_MSI_ADDR_L](ext-msmon_oflow_msi_addr_l.md), [MSMON_OFLOW_MSI_ADDR_H](ext-msmon_oflow_msi_addr_h.md), [MSMON_OFLOW_MSI_ATTR](ext-msmon_oflow_msi_attr.md), [MSMON_OFLOW_MSI_DATA](ext-msmon_oflow_msi_data.md), and [MSMON_OFLOW_MSI_MPAM](ext-msmon_oflow_msi_mpam.md) must all be implemented to support MSI writes for monitor overflow interrupts.

The power and reset domain of each MSC component is specific to that component.

### Attributes

MSMON_OFLOW_MSI_ADDR_L is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:2]` | MSI_ADDR_L |
| `[1:0]` | RES0 |

#### MSI_ADDR_L, bits [31:2]

MSI write address bits[31:2].

#### Bits [1:0]

Reserved, **RES0**.

## Accessing MSMON_OFLOW_MSI_ADDR_L

If both FEAT_MPAM and FEAT_RME are implemented, the following statements apply:

- In a system that supports Secure, Non-secure, Root, and Realm memory maps, there must be MPAM feature pages in all four address maps:
- MSMON_OFLOW_MSI_ADDR_L_s must only be accessible from the Secure MPAM feature page.
- MSMON_OFLOW_MSI_ADDR_L_ns must only be accessible from the Non-secure MPAM feature page.
- MSMON_OFLOW_MSI_ADDR_L_rt must only be accessible from the Root MPAM feature page.
- MSMON_OFLOW_MSI_ADDR_L_rl must only be accessible from the Realm MPAM feature page.
- MSMON_OFLOW_MSI_ADDR_L_s, MSMON_OFLOW_MSI_ADDR_L_ns, MSMON_OFLOW_MSI_ADDR_L_rt, and MSMON_OFLOW_MSI_ADDR_L_rl must be separate registers:
- The Secure instance (MSMON_OFLOW_MSI_ADDR_L_s) accesses the low part of the overflow MSI write address used for Secure PARTIDs.
- The Non-secure instance (MSMON_OFLOW_MSI_ADDR_L_ns) accesses the low part of the overflow MSI write address used for Non-secure PARTIDs.
- The Root instance (MSMON_OFLOW_MSI_ADDR_L_rt) accesses the low part of the overflow MSI write address used for Root PARTIDs.
- The Realm instance (MSMON_OFLOW_MSI_ADDR_L_rl) accesses the low part of the overflow MSI write address used for Realm PARTIDs.

#### MSMON_OFLOW_MSI_ADDR_L can be accessed through the memory-mapped interfaces

| Component | Offset |
| --- | --- |
| MPAM | `0x08E0` |

When FEAT_MPAMv2_MSC is implemented, accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_s | `0x08E0` | MSMON_OFLOW_MSI_ADDR_L_s |

When FEAT_MPAMv1p1 is implemented, accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_ns | `0x08E0` | MSMON_OFLOW_MSI_ADDR_L_ns |

When FEAT_MPAMv1p1 is implemented, accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rt | `0x08E0` | MSMON_OFLOW_MSI_ADDR_L_rt |

When FEAT_RME is implemented and FEAT_MPAMv1p1 is implemented, accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rl | `0x08E0` | MSMON_OFLOW_MSI_ADDR_L_rl |

When FEAT_RME is implemented and FEAT_MPAMv1p1 is implemented, accesses to this register are **RW**.
