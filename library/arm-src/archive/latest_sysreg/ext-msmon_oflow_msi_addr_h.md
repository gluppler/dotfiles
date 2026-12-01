# MSMON_OFLOW_MSI_ADDR_H — MPAM Monitor Overflow MSI Write High-part Address Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-msmon_oflow_msi_addr_h.html)

MSMON_OFLOW_MSI_ADDR_H is a 32-bit read/write register for the high part of the MPAM monitor overflow MSI address.

### Configuration

The power domain of MSMON_OFLOW_MSI_ADDR_H is **IMPLEMENTATION DEFINED**.

This register is present only when (FEAT_MPAMv1p1 is implemented or FEAT_MPAMv2_MSC is implemented) and MPAMF_MSMON_IDR.HAS_OFLW_MSI == '1'. Otherwise, direct accesses to MSMON_OFLOW_MSI_ADDR_H are **RES0**.

If FEAT_MPAMv1p1 is implemented, then the following statements apply:

- MSMON_OFLOW_MSI_ADDR_H_s is the high part of the MSI write address for monitor overflow interrupts from Secure monitor instances.
- MSMON_OFLOW_MSI_ADDR_H_ns is the high part of the MSI write address for monitor overflow interrupts from Non-secure monitor instances.
- If FEAT_RME is implemented, then the following statements also apply:
  - MSMON_OFLOW_MSI_ADDR_H_rt is the high part of the MSI write address for monitor overflow interrupts from Root monitor instances.
  - MSMON_OFLOW_MSI_ADDR_H_rl is the high part of the MSI write address for monitor overflow interrupts from Realm monitor instances.

[MSMON_OFLOW_MSI_ADDR_L](ext-msmon_oflow_msi_addr_l.md), [MSMON_OFLOW_MSI_ADDR_H](ext-msmon_oflow_msi_addr_h.md), [MSMON_OFLOW_MSI_ATTR](ext-msmon_oflow_msi_attr.md), [MSMON_OFLOW_MSI_DATA](ext-msmon_oflow_msi_data.md), and [MSMON_OFLOW_MSI_MPAM](ext-msmon_oflow_msi_mpam.md) must all be implemented to support MSI writes for monitor overflow interrupts.

The power and reset domain of each MSC component is specific to that component.

### Attributes

MSMON_OFLOW_MSI_ADDR_H is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:20]` | RES0 |
| `[19:0]` | MSI_ADDR_H |

#### Bits [31:20]

Reserved, **RES0**.

#### MSI_ADDR_H, bits [19:0]

MSI write address bits[51:32].

## Accessing MSMON_OFLOW_MSI_ADDR_H

This register is within the MPAM feature page memory frames.

In a system that supports Secure, Non-secure, Root, and Realm memory maps, there must be MPAM feature pages in all four address maps:

- MSMON_OFLW_MSI_ADDR_H_s must only be accessible from the Secure MPAM feature page.
- MSMON_OFLW_MSI_ADDR_H_ns must only be accessible from the Non-secure MPAM feature page.
- MSMON_OFLW_MSI_ADDR_H_rt must only be accessible from the Root MPAM feature page.
- MSMON_OFLW_MSI_ADDR_H_rl must only be accessible from the Realm MPAM feature page.

MSMON_OFLW_MSI_ADDR_H_s, MSMON_OFLW_MSI_ADDR_H_ns, MSMON_OFLW_MSI_ADDR_H_rt, and MSMON_OFLW_MSI_ADDR_H_rl must be separate registers:

- The Secure instance (MSMON_OFLW_MSI_ADDR_H_s) accesses the high part of the monitor overflow MSI write address of Secure monitors.
- The Non-secure instance (MSMON_OFLW_MSI_ADDR_H_ns) accesses the high part of the monitor overflow MSI write address of Non-secure monitors.
- The Root instance (MSMON_OFLW_MSI_ADDR_H_rt) accesses the high part of the monitor overflow MSI write address of Root monitors.
- The Realm instance (MSMON_OFLW_MSI_ADDR_H_rl) accesses the high part of the monitor overflow MSI write address of Realm monitors.

#### MSMON_OFLOW_MSI_ADDR_H can be accessed through the memory-mapped interfaces

| Component | Offset |
| --- | --- |
| MPAM | `0x08E4` |

When FEAT_MPAMv2_MSC is implemented, accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_s | `0x08E4` | MSMON_OFLW_MSI_ADDR_H_s |

When FEAT_MPAMv1p1 is implemented, accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_ns | `0x08E4` | MSMON_OFLW_MSI_ADDR_H_ns |

When FEAT_MPAMv1p1 is implemented, accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rt | `0x08E4` | MSMON_OFLW_MSI_ADDR_H_rt |

When FEAT_RME is implemented and FEAT_MPAMv1p1 is implemented, accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rl | `0x08E4` | MSMON_OFLW_MSI_ADDR_H_rl |

When FEAT_RME is implemented and FEAT_MPAMv1p1 is implemented, accesses to this register are **RW**.
