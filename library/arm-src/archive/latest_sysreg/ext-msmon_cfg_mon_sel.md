# MSMON_CFG_MON_SEL — MPAM Monitor Instance Selection Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-msmon_cfg_mon_sel.html)

MSMON_CFG_MON_SEL selects a monitor instance to access through the MSMON configuration and counter registers.

> Different performance monitoring features within an MSC could have different numbers of monitor instances. See the NUM_MON field in the corresponding ID register. This means that a monitor out-of-bounds error might be signaled when an MSMON_CFG register is accessed because the value in MSMON_CFG_MON_SEL.MON_SEL is too large for the particular monitoring feature.

To configure a monitor, set MON_SEL in this register to the index of the monitor instance to configure, then write to the MSMON_CFG_x register to set the configuration of the monitor. At a later time, read the monitor register (for example, MSMON_MBWU) to get the value of the monitor.

### Configuration

The power domain of MSMON_CFG_MON_SEL is **IMPLEMENTATION DEFINED**.

This register is present only when (FEAT_MPAMv0p1 is implemented, or FEAT_MPAMv1p0 is implemented, or FEAT_MPAMv2_MSC is implemented) and (FEAT_MPAM_MSC_MSMON is implemented, or (MPAMF_IDR.HAS_IMPL_IDR == '1' and MPAMF_IDR.EXT == '0'), or (MPAMF_IDR.HAS_IMPL_IDR == '1', MPAMF_IDR.EXT == '1', and MPAMF_IDR.NO_IMPL_MSMON == '0')). Otherwise, direct accesses to MSMON_CFG_MON_SEL are **RES0**.

When FEAT_MPAMv2_MSC_MON_SEC is implemented:

- MSMON_CFG_MON_SEL_s selects a Secure monitor instance to access.
- MSMON_CFG_MON_SEL_ns selects a Non-secure monitor instance to access.
- If FEAT_RME is implemented, MSMON_CFG_MON_SEL_rt selects a Root monitor instance to access and MSMON_CFG_MON_SEL_rl selects a Realm monitor instance to access.
- These are banked instances of MSMON_CFG_MON_SEL, and the banked instance accessed is determined by the physical address space of the MMIO access.

Otherwise:

- MSMON_CFG_MON_SEL_s selects a Secure monitor instance to access using the Secure MPAM feature page.
- MSMON_CFG_MON_SEL_ns selects a Non-secure monitor instance to access using the Non-secure MPAM feature page.
- If FEAT_RME is implemented, MSMON_CFG_MON_SEL_rt selects a Root monitor instance to access using the Root MPAM feature page, and MSMON_CFG_MON_SEL_rl selects a Realm monitor instance to access using the Realm MPAM feature page.

The power and reset domain of each MSC component is specific to that component.

### Attributes

MSMON_CFG_MON_SEL is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:28]` | RES0 |
| `[27:24]` | RIS |
| `[23:16]` | RES0 |
| `[15:0]` | MON_SEL |

#### Bits [31:28]

Reserved, **RES0**.

#### RIS, bits [27:24] when (FEAT_MPAMv0p1 is implemented or FEAT_MPAMv1p1 is implemented), MPAMF_IDR.EXT == '1', and MPAMF_IDR.HAS_RIS == '1'

Resource Instance Selector. RIS selects one resource to configure through MSMON_CFG registers.

#### Otherwise

Reserved, **RES0**.

#### Bits [23:16]

Reserved, **RES0**.

#### MON_SEL, bits [15:0]

Selects the monitor instance to configure or read.

Reads and writes to other MSMON registers are indexed by MON_SEL and by the NS bit used to access MSMON_CFG_MON_SEL to access the configuration for a single monitor.

## Accessing MSMON_CFG_MON_SEL

This register is within the MPAM feature page memory frames.

If FEAT_MPAM is implemented, the following statements apply:

- In a system that supports Secure and Non-secure memory maps, there must be both Secure and Non-secure MPAM feature pages.
- MSMON_CFG_MON_SEL_s must only be accessible from the Secure MPAM feature page. MSMON_CFG_MON_SEL_ns must only be accessible from the Non-secure MPAM feature page.
- MSMON_CFG_MON_SEL_s and MSMON_CFG_MON_SEL_ns must be separate registers. The Secure instance (MSMON_CFG_MON_SEL_s) accesses the monitor instance selector used for Secure PARTIDs, and the Non-secure instance (MSMON_CFG_MON_SEL_ns) accesses the monitor instance selector used for Non-secure PARTIDs.

If both FEAT_MPAM and FEAT_RME are implemented, the following statements apply:

- In a system that supports Secure, Non-secure, Root, and Realm memory maps, there must be MPAM feature pages in all four address maps:
- MSMON_CFG_MON_SEL_s must only be accessible from the Secure MPAM feature page.
- MSMON_CFG_MON_SEL_ns must only be accessible from the Non-secure MPAM feature page.
- MSMON_CFG_MON_SEL_rt must only be accessible from the Root MPAM feature page.
- MSMON_CFG_MON_SEL_rl must only be accessible from the Realm MPAM feature page.
- MSMON_CFG_MON_SEL_s, MSMON_CFG_MON_SEL_ns, MSMON_CFG_MON_SEL_rt, and MSMON_CFG_MON_SEL_rl must be separate registers:
- The Secure instance (MSMON_CFG_MON_SEL_s) accesses the monitor instance selector used for Secure PARTIDs.
- The Non-secure instance (MSMON_CFG_MON_SEL_ns) accesses the monitor instance selector used for Non-secure PARTIDs.
- The Root instance (MSMON_CFG_MON_SEL_rt) accesses the monitor instance selector used for Root PARTIDs.
- The Realm instance (MSMON_CFG_MON_SEL_rl) accesses the monitor instance selector used for Realm PARTIDs.

#### MSMON_CFG_MON_SEL can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_s | `0x0800` | MSMON_CFG_MON_SEL_s |

When FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented, accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_ns | `0x0800` | MSMON_CFG_MON_SEL_ns |

When FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented, accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rt | `0x0800` | MSMON_CFG_MON_SEL_rt |

When FEAT_RME is implemented and (FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented), accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rl | `0x0800` | MSMON_CFG_MON_SEL_rl |

When FEAT_RME is implemented and (FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented), accesses to this register are **RW**.

| Component | Offset |
| --- | --- |
| MPAM | `0x0800` |

When FEAT_MPAMv2_MSC is implemented and FEAT_MPAMv2_MSC_MON_SEC is not implemented, accesses to this register are **RW**.

| Component | Offset | Instance |
| --- | --- | --- |
| MPAM | `0x0800` | MSMON_CFG_MON_SEL_ns |

When FEAT_MPAMv2_MSC_MON_SEC is implemented and an access is Non-secure, accesses to this register are **RW**.

| Component | Offset | Instance |
| --- | --- | --- |
| MPAM | `0x0800` | MSMON_CFG_MON_SEL_s |

When FEAT_MPAMv2_MSC_MON_SEC is implemented and an access is Secure, accesses to this register are **RW**.

| Component | Offset | Instance |
| --- | --- | --- |
| MPAM | `0x0800` | MSMON_CFG_MON_SEL_rl |

When FEAT_MPAMv2_MSC_MON_SEC is implemented and an access is Realm, accesses to this register are **RW**.

| Component | Offset | Instance |
| --- | --- | --- |
| MPAM | `0x0800` | MSMON_CFG_MON_SEL_rt |

When FEAT_MPAMv2_MSC_MON_SEC is implemented and an access is Root, accesses to this register are **RW**.
