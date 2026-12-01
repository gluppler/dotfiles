# MSMON_OFLOW_MSI_MPAM — MPAM Monitor Overflow MSI Write MPAM Information Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-msmon_oflow_msi_mpam.html)

MSMON_OFLOW_MSI_MPAM is a 32-bit read/write register that sets the MPAM information for a monitor overflow MSI write.

### Configuration

The power domain of MSMON_OFLOW_MSI_MPAM is **IMPLEMENTATION DEFINED**.

This register is present only when (FEAT_MPAMv1p1 is implemented or FEAT_MPAMv2_MSC is implemented) and MPAMF_MSMON_IDR.HAS_OFLW_MSI == '1'. Otherwise, direct accesses to MSMON_OFLOW_MSI_MPAM are **RES0**.

If FEAT_MPAMv1p1 is implemented, then the following statements apply:

- MSMON_OFLOW_MSI_MPAM_s controls MPAM information labeling of Secure monitor overflow MSI writes.
- MSMON_OFLOW_MSI_MPAM_ns controls MPAM information labeling of Non-secure monitor overflow MSI writes.
- If FEAT_RME is implemented, then the following statements also apply:
  - MSMON_OFLOW_MSI_MPAM_rt controls MPAM information labeling of Root monitor overflow MSI writes.
  - MSMON_OFLOW_MSI_MPAM_rl controls MPAM information labeling of Realm monitor overflow MSI writes.

[MSMON_OFLOW_MSI_ADDR_L](ext-msmon_oflow_msi_addr_l.md), [MSMON_OFLOW_MSI_ADDR_H](ext-msmon_oflow_msi_addr_h.md), [MSMON_OFLOW_MSI_ATTR](ext-msmon_oflow_msi_attr.md), [MSMON_OFLOW_MSI_DATA](ext-msmon_oflow_msi_data.md), and [MSMON_OFLOW_MSI_MPAM](ext-msmon_oflow_msi_mpam.md) must all be implemented to support MSI writes for monitor overflow interrupts.

The power and reset domain of each MSC component is specific to that component.

### Attributes

MSMON_OFLOW_MSI_MPAM is a 32-bit register.

## Field descriptions

### When FEAT_MPAMv2_MSC is implemented:

| Bits | Field |
| --- | --- |
| `[31:16]` | PMG |
| `[15:0]` | PARTID |

#### PMG, bits [31:16]

Performance monitoring group for an MSC monitor overflow MSI write.

The reset behavior of this field is:

- On a MSC reset, this field resets to an architecturally **UNKNOWN** value.

#### PARTID, bits [15:0]

Partition number for an MSC monitor overflow MSI write.

The reset behavior of this field is:

- On a MSC reset, this field resets to an architecturally **UNKNOWN** value.

### Otherwise:

| Bits | Field |
| --- | --- |
| `[31:24]` | RES0 |
| `[23:16]` | PMG |
| `[15:0]` | PARTID |

#### Bits [31:24]

Reserved, **RES0**.

#### PMG, bits [23:16]

Performance monitoring group property for an MSC monitor overflow MSI write.

The reset behavior of this field is:

- On a MSC reset, this field resets to an architecturally **UNKNOWN** value.

#### PARTID, bits [15:0]

Partition ID for an MSC monitor overflow MSI write.

The PARTID in this field is in the Secure PARTID space in the MSMON_OFLOW_MSI_MPAM_s instance and in the Non-secure PARTID space in the MSMON_OFLOW_MSI_MPAM_ns instance of this register.

The reset behavior of this field is:

- On a MSC reset, this field resets to an architecturally **UNKNOWN** value.

## Accessing MSMON_OFLOW_MSI_MPAM

This register is within the MPAM feature page memory frames.

In a system that supports Secure, Non-secure, Root, and Realm memory maps, there must be MPAM feature pages in all four address maps:

- MSMON_OFLOW_MSI_MPAM_s must only be accessible from the Secure MPAM feature page.
- MSMON_OFLOW_MSI_MPAM_ns must only be accessible from the Non-secure MPAM feature page.
- MSMON_OFLOW_MSI_MPAM_rt must only be accessible from the Root MPAM feature page.
- MSMON_OFLOW_MSI_MPAM_rl must only be accessible from the Realm MPAM feature page.

MSMON_OFLOW_MSI_MPAM_s, MSMON_OFLOW_MSI_MPAM_ns, MSMON_OFLOW_MSI_MPAM_rt, and MSMON_OFLOW_MSI_MPAM_rl must be separate registers:

- The Secure instance (MSMON_OFLOW_MSI_MPAM_s) accesses the monitor overflow MSI MPAM information of Secure monitors.
- The Non-secure instance (MSMON_OFLOW_MSI_MPAM_ns) accesses the monitor overflow MSI MPAM information of Non-secure monitors.
- The Root instance (MSMON_OFLOW_MSI_MPAM_rt) accesses the monitor overflow MSI MPAM information of Root monitors.
- The Realm instance (MSMON_OFLOW_MSI_MPAM_rl) accesses the monitor overflow MSI MPAM information of Realm monitors.

#### MSMON_OFLOW_MSI_MPAM can be accessed through the memory-mapped interfaces

| Component | Offset |
| --- | --- |
| MPAM | `0x08DC` |

When FEAT_MPAMv2_MSC is implemented, accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_s | `0x08DC` | MSMON_OFLOW_MSI_MPAM_s |

When FEAT_MPAMv1p1 is implemented, accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_ns | `0x08DC` | MSMON_OFLOW_MSI_MPAM_ns |

When FEAT_MPAMv1p1 is implemented, accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rt | `0x08DC` | MSMON_OFLOW_MSI_MPAM_rt |

When FEAT_RME is implemented and FEAT_MPAMv1p1 is implemented, accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rl | `0x08DC` | MSMON_OFLOW_MSI_MPAM_rl |

When FEAT_RME is implemented and FEAT_MPAMv1p1 is implemented, accesses to this register are **RW**.
