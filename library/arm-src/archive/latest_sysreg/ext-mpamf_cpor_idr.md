# MPAMF_CPOR_IDR — MPAM Features Cache Portion Partitioning ID register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-mpamf_cpor_idr.html)

Indicates the number of bits in [MPAMCFG_CPBM\<n\>](ext-mpamcfg_cpbmn.md).

### Configuration

The power domain of MPAMF_CPOR_IDR is **IMPLEMENTATION DEFINED**.

This register is present only when (FEAT_MPAMv1p0 is implemented, or FEAT_MPAMv0p1 is implemented, or FEAT_MPAMv2_MSC is implemented) and MPAMF_IDR.HAS_CPOR_PART == '1'. Otherwise, direct accesses to MPAMF_CPOR_IDR are **RES0**.

If [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS is 1, some fields in this register give information for the resource instance currently selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS. The description of every field affected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS has information within the field description.

If FEAT_MPAMv1p0 or FEAT_MPAMv0p1 is implemented, then the following statements apply:

- MPAMF_CPOR_IDR_s indicates the number of bits in the Secure instance of [MPAMCFG_CPBM\<n\>](ext-mpamcfg_cpbmn.md).
- MPAMF_CPOR_IDR_ns indicates the number of bits in the Non-secure instance of [MPAMCFG_CPBM\<n\>](ext-mpamcfg_cpbmn.md).
- If FEAT_RME is implemented, the following statements also apply:
  - MPAMF_CPOR_IDR_rt indicates the number of bits in the Root instance of [MPAMCFG_CPBM\<n\>](ext-mpamcfg_cpbmn.md).
  - MPAMF_CPOR_IDR_rl indicates the number of bits in the Realm instance of [MPAMCFG_CPBM\<n\>](ext-mpamcfg_cpbmn.md).

The power and reset domain of each MSC component is specific to that component.

### Attributes

MPAMF_CPOR_IDR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:16]` | RES0 |
| `[15:0]` | CPBM_WD |

#### Bits [31:16]

Reserved, **RES0**.

#### CPBM_WD, bits [15:0]

Number of bits in the cache portion partitioning bit map of this device. See [MPAMCFG_CPBM\<n\>](ext-mpamcfg_cpbmn.md).

This field must contain a value from 1 to 32768, inclusive. Values greater than 32 require a group of 32-bit registers to access the CPBM, up to 1024 if CPBM_WD is the largest value.

If RIS is implemented, this field indicates the number bits in the cache portion bitmap for the resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

## Accessing MPAMF_CPOR_IDR

If both FEAT_MPAM and FEAT_RME are implemented, the following statements apply:

- In a system that supports Secure, Non-secure, Root, and Realm memory maps, there must be MPAM feature pages in all four address maps.
- MPAMF_CPOR_IDR must be readable from the Non-secure, Secure, Root, and Realm MPAM feature pages.
- MPAMF_CPOR_IDR is permitted to have the same contents when read from the Secure, Non-secure, Root, and Realm MPAM feature pages unless the register contents are different for the different versions:
- MPAMF_CPOR_IDR_s is permitted to have either the same or different contents to MPAMF_CPOR_IDR_ns, MPAMF_CPOR_IDR_rt, or MPAMF_CPOR_IDR_rl.
- MPAMF_CPOR_IDR_ns is permitted to have either the same or different contents to MPAMF_CPOR_IDR_rt or MPAMF_CPOR_IDR_rl.
- MPAMF_CPOR_IDR_rt is permitted to have either the same or different contents to MPAMF_CPOR_IDR_rl.
- There must be separate registers in the Secure (MPAMF_CPOR_IDR_s), Non-secure (MPAMF_CPOR_IDR_ns), Root (MPAMF_CPOR_IDR_rt), and Realm (MPAMF_CPOR_IDR_rl) MPAM feature pages.

If any one of these features is implemented:

- FEAT_MPAMv0p1
- FEAT_MPAMv1p1
- FEAT_MPAMv2_MSC

then, the following statements apply:

- When [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS is 1, MPAMF_CPOR_IDR shows the configuration of cache portion partitioning for the cache resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS. Fields that mention RIS in their field descriptions have values that track the implemented properties of the resource instance. Fields that do not mention RIS are constant across all resource instances.

#### MPAMF_CPOR_IDR can be accessed through the memory-mapped interfaces

| Component | Offset |
| --- | --- |
| MPAM | `0x0030` |

When FEAT_MPAMv2_MSC is implemented, accesses to this register are **RO**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_s | `0x0030` | MPAMF_CPOR_IDR_s |

When FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented, accesses to this register are **RO**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_ns | `0x0030` | MPAMF_CPOR_IDR_ns |

When FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented, accesses to this register are **RO**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rt | `0x0030` | MPAMF_CPOR_IDR_rt |

When FEAT_RME is implemented and (FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented), accesses to this register are **RO**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rl | `0x0030` | MPAMF_CPOR_IDR_rl |

When FEAT_RME is implemented and (FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented), accesses to this register are **RO**.
