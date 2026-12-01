# MSMON_OFLOW_MSI_DATA — MPAM Monitor Overflow MSI Write Data Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-msmon_oflow_msi_data.html)

MSMON_OFLOW_MSI_DATA is a 32-bit read/write register for the MPAM monitor overflow MSI data.

### Configuration

The power domain of MSMON_OFLOW_MSI_DATA is **IMPLEMENTATION DEFINED**.

This register is present only when (FEAT_MPAMv1p1 is implemented or FEAT_MPAMv2_MSC is implemented) and MPAMF_MSMON_IDR.HAS_OFLW_MSI == '1'. Otherwise, direct accesses to MSMON_OFLOW_MSI_DATA are **RES0**.

If FEAT_MPAMv1p1 is implemented, then the following statements apply:

- MSMON_OFLOW_MSI_DATA_s is the data for the MSI write for monitor overflow from Secure monitor instances.
- MSMON_OFLOW_MSI_DATA_ns is the data for the MSI writes for monitor overflow interrupts from Non-secure monitor instances.
- If FEAT_RME is implemented, then the following statements also apply:
  - MSMON_OFLOW_MSI_DATA_rt is the data for the MSI write for monitor overflow from Root monitor instances.
  - MSMON_OFLOW_MSI_DATA_rl is the data for the MSI writes for monitor overflow interrupts from Realm monitor instances.

[MSMON_OFLOW_MSI_ADDR_L](ext-msmon_oflow_msi_addr_l.md), [MSMON_OFLOW_MSI_ADDR_H](ext-msmon_oflow_msi_addr_h.md), [MSMON_OFLOW_MSI_ATTR](ext-msmon_oflow_msi_attr.md), [MSMON_OFLOW_MSI_DATA](ext-msmon_oflow_msi_data.md), and [MSMON_OFLOW_MSI_MPAM](ext-msmon_oflow_msi_mpam.md) must all be implemented to support MSI writes for monitor overflow interrupts.

The power and reset domain of each MSC component is specific to that component.

### Attributes

MSMON_OFLOW_MSI_DATA is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:0]` | MSI_DATA |

#### MSI_DATA, bits [31:0]

MSI write data word.

## Accessing MSMON_OFLOW_MSI_DATA

This register is within the MPAM feature page memory frames.

In a system that supports Secure, Non-secure, Root, and Realm memory maps, there must be MPAM feature pages in all four address maps:

- MSMON_OFLOW_MSI_DATA_s must only be accessible from the Secure MPAM feature page.
- MSMON_OFLOW_MSI_DATA_ns must only be accessible from the Non-secure MPAM feature page.
- MSMON_OFLOW_MSI_DATA_rt must only be accessible from the Root MPAM feature page.
- MSMON_OFLOW_MSI_DATA_rl must only be accessible from the Realm MPAM feature page.

MSMON_OFLOW_MSI_DATA_s, MSMON_OFLOW_MSI_DATA_ns, MSMON_OFLOW_MSI_DATA_rt, and MSMON_OFLOW_MSI_DATA_rl must be separate registers:

- The Secure instance (MSMON_OFLOW_MSI_DATA_s) accesses the monitor overflow MSI write data of Secure monitors.
- The Non-secure instance (MSMON_OFLOW_MSI_DATA_ns) accesses the monitor overflow MSI write data of Non-secure monitors.
- The Root instance (MSMON_OFLOW_MSI_DATA_rt) accesses the monitor overflow MSI write data of Root monitors.
- The Realm instance (MSMON_OFLOW_MSI_DATA_rl) accesses the monitor overflow MSI write data of Realm monitors.

#### MSMON_OFLOW_MSI_DATA can be accessed through the memory-mapped interfaces

| Component | Offset |
| --- | --- |
| MPAM | `0x08E8` |

When FEAT_MPAMv2_MSC is implemented, accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_s | `0x08E8` | MSMON_OFLOW_MSI_DATA_s |

When FEAT_MPAMv1p1 is implemented, accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_ns | `0x08E8` | MSMON_OFLOW_MSI_DATA_ns |

When FEAT_MPAMv1p1 is implemented, accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rt | `0x08E8` | MSMON_OFLOW_MSI_DATA_rt |

When FEAT_RME is implemented and FEAT_MPAMv1p1 is implemented, accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rl | `0x08E8` | MSMON_OFLOW_MSI_DATA_rl |

When FEAT_RME is implemented and FEAT_MPAMv1p1 is implemented, accesses to this register are **RW**.
