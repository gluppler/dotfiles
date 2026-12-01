# MSMON_MBWU_OFSR — MPAM MBWU Monitor Overflow Status Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-msmon_mbwu_ofsr.html)

MSMON_MBWU_OFSR is a 32-bit read-only register that shows bitmap of MBWU monitor instance overflow status for a contiguous group of 32 monitor instances.

### Configuration

The power domain of MSMON_MBWU_OFSR is **IMPLEMENTATION DEFINED**.

This register is present only when FEAT_MPAM_MSC_MSMON is implemented, MPAMF_MSMON_IDR.MSMON_MBWU == '1', and MPAMF_MBWUMON_IDR.HAS_OFSR == '1'. Otherwise, direct accesses to MSMON_MBWU_OFSR are **RES0**.

If FEAT_MPAMv0p1 or FEAT_MPAMv1p0 is implemented, the register is banked and the following statements apply:

- MSMON_MBWU_OFSR_s gives a bitmap of pending MBWU overflow status for 32 Secure MBWU monitor instances.
- MSMON_MBWU_OFSR_ns gives a bitmap of pending MBWU overflow status for 32 Non-secure MBWU monitor instances.
- If FEAT_RME is implemented, the following statements also apply:
  - MSMON_MBWU_OFSR_rt gives a bitmap of pending MBWU overflow status for 32 Root MBWU monitor instances.
  - MSMON_MBWU_OFSR_rl gives a bitmap of pending MBWU overflow status for 32 Realm MBWU monitor instances.

The power and reset domain of each MSC component is specific to that component.

### Attributes

MSMON_MBWU_OFSR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | OFPND31 |
| `[30]` | OFPND30 |
| `[29]` | OFPND29 |
| `[28]` | OFPND28 |
| `[27]` | OFPND27 |
| `[26]` | OFPND26 |
| `[25]` | OFPND25 |
| `[24]` | OFPND24 |
| `[23]` | OFPND23 |
| `[22]` | OFPND22 |
| `[21]` | OFPND21 |
| `[20]` | OFPND20 |
| `[19]` | OFPND19 |
| `[18]` | OFPND18 |
| `[17]` | OFPND17 |
| `[16]` | OFPND16 |
| `[15]` | OFPND15 |
| `[14]` | OFPND14 |
| `[13]` | OFPND13 |
| `[12]` | OFPND12 |
| `[11]` | OFPND11 |
| `[10]` | OFPND10 |
| `[9]` | OFPND9 |
| `[8]` | OFPND8 |
| `[7]` | OFPND7 |
| `[6]` | OFPND6 |
| `[5]` | OFPND5 |
| `[4]` | OFPND4 |
| `[3]` | OFPND3 |
| `[2]` | OFPND2 |
| `[1]` | OFPND1 |
| `[0]` | OFPND0 |

#### OFPND<i>, bit [i], for i = 31 to 0

Overflow status bitmap for MBWU monitor instances. The RIS and the contiguous range of MBWU monitor instances are set in [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md). i of 0 corresponds to the MBWU monitor instance [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).MON_SEL & `0xFFE0`.

| OFPND\<i\> | Meaning |
| --- | --- |
| 0b0 | MBWU monitor instance ([MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).MON_SEL & `0xFFE0` + i) does not have a pending overflow. |
| 0b1 | MBWU monitor instance ([MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).MON_SEL & `0xFFE0` + i) has a pending overflow. |

After reading [MSMON_OFLOW_SR](ext-msmon_oflow_sr.md) to determine that an MBWU monitor instance has a pending overflow and which RIS values have pending overflows, an interrupt service routine could poll groups of 32 monitor instances in a RIS for pending monitors by reading this bitmap and incrementing [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).MON_SEL by 32.

A pending overflow may be in either the [MSMON_CFG_MBWU_CTL](ext-msmon_cfg_mbwu_ctl.md).OFLOW_STATUS or [MSMON_CFG_MBWU_CTL](ext-msmon_cfg_mbwu_ctl.md).OFLOW_STATUS_L field.

## Accessing MSMON_MBWU_OFSR

If both FEAT_MPAM and FEAT_RME are implemented, the following statements apply:

- In a system that supports Secure, Non-secure, Root, and Realm memory maps, there must be MPAM feature pages in all four address maps:
- MSMON_MBWU_OFSR_s must only be accessible from the Secure MPAM feature page.
- MSMON_MBWU_OFSR_ns must only be accessible from the Non-secure MPAM feature page.
- MSMON_MBWU_OFSR_rt must only be accessible from the Root MPAM feature page.
- MSMON_MBWU_OFSR_rl must only be accessible from the Realm MPAM feature page.
- MSMON_MBWU_OFSR_s, MSMON_MBWU_OFSR_ns, MSMON_MBWU_OFSR_rt, and MSMON_MBWU_OFSR_rl must be separate registers:
- The Secure instance (MSMON_MBWU_OFSR_s) accesses the MBWU monitor overflow status bitmap used for Secure PARTIDs.
- The Non-secure instance (MSMON_MBWU_OFSR_ns) accesses the MBWU monitor overflow status bitmap used for Non-secure PARTIDs.
- The Root instance (MSMON_MBWU_OFSR_rt) accesses the MBWU monitor overflow status bitmap used for Root PARTIDs.
- The Realm instance (MSMON_MBWU_OFSR_rl) accesses the MBWU monitor overflow status bitmap used for Realm PARTIDs.

If FEAT_MPAMv2_MSC_MON_SEC is implemented, MSMON_MBWU_OFSR is accessible in the PA space defined by MSMON_MBWU_ROOTCR.PAS. The PA space of each monitor instance selectable by MSMON_CFG_MON_SEL can be configured independently.

If FEAT_MPAMv2_MSC_MON_SEC is implemented and a monitor instance with index \<i\> is assigned to a PA space, MSMON_MBWU_OFSR.OFPND\<i\> is RAZ if the access is from a Security state that cannot access that PA space.

#### MSMON_MBWU_OFSR can be accessed through the memory-mapped interfaces

| Component | Offset |
| --- | --- |
| MPAM | `0x0898` |

When FEAT_MPAMv2_MSC is implemented, accesses to this register are **RO**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_s | `0x0898` | MSMON_MBWU_OFSR_s |

When FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented, accesses to this register are **RO**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_ns | `0x0898` | MSMON_MBWU_OFSR_ns |

When FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented, accesses to this register are **RO**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rt | `0x0898` | MSMON_MBWU_OFSR_rt |

When FEAT_RME is implemented and (FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented), accesses to this register are **RO**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rl | `0x0898` | MSMON_MBWU_OFSR_rl |

When FEAT_RME is implemented and (FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented), accesses to this register are **RO**.
