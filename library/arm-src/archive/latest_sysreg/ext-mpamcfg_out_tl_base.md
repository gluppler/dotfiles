# MPAMCFG_OUT_TL_BASE — MPAM Egress PARTID Translation Base Configuration Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-mpamcfg_out_tl_base.html)

Configures the base value used to calculate translation PARTIDs for egress PARTIDs that do not have direct translation.

### Configuration

The power domain of MPAMCFG_OUT_TL_BASE is **IMPLEMENTATION DEFINED**.

This register is present only when FEAT_MPAM_MSC_DOMAINS is implemented, MPAMF_IDR.HAS_OUT_TL == '1', and MPAMF_OUT_TL_IDR.HAS_BASE_MASK == '1'. Otherwise, direct accesses to MPAMCFG_OUT_TL_BASE are **RES0**.

The power and reset domain of each MSC component is specific to that component.

### Attributes

MPAMCFG_OUT_TL_BASE is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:16]` | RES0 |
| `[15:0]` | BASE |

#### Bits [31:16]

Reserved, **RES0**.

#### BASE, bits [15:0]

Base value used to calculate the egress translation of PARTIDs that do not have a direct translation configured.

## Accessing MPAMCFG_OUT_TL_BASE

If both FEAT_MPAM and FEAT_RME are implemented, the following statements apply:

- In a system that supports Secure, Non-secure, Root, and Realm memory maps, there must be MPAM feature pages in all four address maps:
- MPAMCFG_OUT_TL_BASE_s must only be accessible from the Secure MPAM feature page.
- MPAMCFG_OUT_TL_BASE_ns must only be accessible from the Non-secure MPAM feature page.
- MPAMCFG_OUT_TL_BASE_rt must only be accessible from the Root MPAM feature page.
- MPAMCFG_OUT_TL_BASE_rl must only be accessible from the Realm MPAM feature page.
- MPAMCFG_OUT_TL_BASE_s, MPAMCFG_OUT_TL_BASE_ns, MPAMCFG_OUT_TL_BASE_rt, and MPAMCFG_OUT_TL_BASE_rl must be separate registers:
- The Secure instance (MPAMCFG_OUT_TL_BASE_s) accesses the egress PARTID translation base used for Secure PARTIDs.
- The Non-secure instance (MPAMCFG_OUT_TL_BASE_ns) accesses the egress PARTID translation base used for Non-secure PARTIDs.
- The Root instance (MPAMCFG_OUT_TL_BASE_rt) accesses the egress PARTID translation base used for Root PARTIDs.
- The Realm instance (MPAMCFG_OUT_TL_BASE_rl) accesses the egress PARTID translation base used for Realm PARTIDs.

When RIS is implemented, loads and stores to MPAMCFG_OUT_TL_BASE access the egress PARTID translation base configuration settings without being affected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS.

#### MPAMCFG_OUT_TL_BASE can be accessed through the memory-mapped interfaces

| Component | Offset |
| --- | --- |
| MPAM | `0x3210` |

When FEAT_MPAMv2_MSC is implemented, accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_s | `0x3210` | MPAMCFG_OUT_TL_BASE_s |

When FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented, accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_ns | `0x3210` | MPAMCFG_OUT_TL_BASE_ns |

When FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented, accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rt | `0x3210` | MPAMCFG_OUT_TL_BASE_rt |

When FEAT_RME is implemented and (FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented), accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rl | `0x3210` | MPAMCFG_OUT_TL_BASE_rl |

When FEAT_RME is implemented and (FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented), accesses to this register are **RW**.
