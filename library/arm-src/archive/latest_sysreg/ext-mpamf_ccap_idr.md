# MPAMF_CCAP_IDR — MPAM Features Cache Capacity Partitioning ID register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-mpamf_ccap_idr.html)

Indicates the number of fractional bits in [MPAMCFG_CMAX](ext-mpamcfg_cmax.md).CMAX.

### Configuration

The power domain of MPAMF_CCAP_IDR is **IMPLEMENTATION DEFINED**.

This register is present only when (FEAT_MPAMv0p1 is implemented, or FEAT_MPAMv1p0 is implemented, or FEAT_MPAMv2_MSC is implemented) and MPAMF_IDR.HAS_CCAP_PART == '1'. Otherwise, direct accesses to MPAMF_CCAP_IDR are **RES0**.

If [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS is 1, some fields in this register give information for the resource instance currently selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS. The description of every field affected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS has information within the field description.

If FEAT_MPAMv1p0 or FEAT_MPAMv0p1 is implemented, then the following statements apply:

- MPAMF_CCAP_IDR_s indicates the number of fractional bits in the Secure instance of [MPAMCFG_CMAX](ext-mpamcfg_cmax.md).
- MPAMF_CCAP_IDR_ns indicates the number of fractional bits in the Non-secure instance of [MPAMCFG_CMAX](ext-mpamcfg_cmax.md).
- If FEAT_RME is implemented, the following statements also apply:
  - MPAMF_CCAP_IDR_rt indicates the number of fractional bits in the Root cache capacity control settings register field, [MPAMCFG_CMAX](ext-mpamcfg_cmax.md).CMAX.
  - MPAMF_CCAP_IDR_rl indicates the number of fractional bits in the Realm cache capacity control settings register field, [MPAMCFG_CMAX](ext-mpamcfg_cmax.md).CMAX.

The power and reset domain of each MSC component is specific to that component.

### Attributes

MPAMF_CCAP_IDR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | HAS_CMAX_SOFTLIM |
| `[30]` | NO_CMAX |
| `[29]` | HAS_CMIN |
| `[28]` | HAS_CASSOC |
| `[27:13]` | RES0 |
| `[12:8]` | CASSOC_WD |
| `[7:6]` | RES0 |
| `[5:0]` | CMAX_WD |

#### HAS_CMAX_SOFTLIM, bit [31] when FEAT_MPAMv0p1 is implemented or FEAT_MPAMv1p1 is implemented

Has soft limiting selection field in [MPAMCFG_CMAX](ext-mpamcfg_cmax.md).

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_CMAX_SOFTLIM | Meaning |
| --- | --- |
| 0b0 | If [MPAMCFG_CMAX](ext-mpamcfg_cmax.md) is implemented, it has no SOFTLIM field and the maximum capacity is controlled with a hard limit. |
| 0b1 | If [MPAMCFG_CMAX](ext-mpamcfg_cmax.md) is implemented, that register has a SOFTLIMIT field to select between hard or soft limiting to the CMAX parameter. |

If RIS is implemented, this field indicates selectable limiting for the cache maximum capacity control for the resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### NO_CMAX, bit [30] when FEAT_MPAMv0p1 is implemented or FEAT_MPAMv1p1 is implemented

Does not have CMAX partitioning.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| NO_CMAX | Meaning |
| --- | --- |
| 0b0 | [MPAMCFG_CMAX](ext-mpamcfg_cmax.md) is implemented. |
| 0b1 | [MPAMCFG_CMAX](ext-mpamcfg_cmax.md) is not implemented. |

If RIS is implemented, this field indicates the absence of a cache maximum capacity partitioning control for the resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### HAS_CMIN, bit [29] when FEAT_MPAMv0p1 is implemented or FEAT_MPAMv1p1 is implemented

Has cache minimum capacity partitioning.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_CMIN | Meaning |
| --- | --- |
| 0b0 | [MPAMCFG_CMIN](ext-mpamcfg_cmin.md) is not implemented. |
| 0b1 | [MPAMCFG_CMIN](ext-mpamcfg_cmin.md) is implemented. |

If RIS is implemented, this field indicates the presence of a cache minimum capacity partitioning control for the resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### HAS_CASSOC, bit [28] when FEAT_MPAMv0p1 is implemented or FEAT_MPAMv1p1 is implemented

Has cache maximum associativity partitioning.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_CASSOC | Meaning |
| --- | --- |
| 0b0 | [MPAMCFG_CASSOC](ext-mpamcfg_cassoc.md) is not implemented. |
| 0b1 | [MPAMCFG_CASSOC](ext-mpamcfg_cassoc.md) is implemented. |

If RIS is implemented, this field indicates the presence of a cache maximum associativity partitioning control for the resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### Bits [27:13]

Reserved, **RES0**.

#### CASSOC_WD, bits [12:8] when FEAT_MPAMv0p1 is implemented or FEAT_MPAMv1p1 is implemented

Number of fractional bits implemented in the cache associativity partitioning control, [MPAMCFG_CASSOC](ext-mpamcfg_cassoc.md).CASSOC, of this MSC. See [MPAMCFG_CASSOC](ext-mpamcfg_cassoc.md).

If RIS is implemented, this field indicates the number of fractional bits in the cache capacity partitioning control for the resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### Bits [7:6]

Reserved, **RES0**.

#### CMAX_WD, bits [5:0]

Number of fractional bits implemented in the cache capacity partitioning control, [MPAMCFG_CMAX](ext-mpamcfg_cmax.md).CMAX, of this device. See [MPAMCFG_CMAX](ext-mpamcfg_cmax.md).

This field must contain a value from 1 to 16, inclusive.

If RIS is implemented, this field indicates the number of fractional bits in the cache capacity partitioning control for the resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

## Accessing MPAMF_CCAP_IDR

If both FEAT_MPAM and FEAT_RME are implemented, the following statements apply:

- In a system that supports Secure, Non-secure, Root, and Realm memory maps, there must be MPAM feature pages in all four address maps.
- MPAMF_CCAP_IDR must be readable from the Non-secure, Secure, Root, and Realm MPAM feature pages.
- MPAMF_CCAP_IDR is permitted to have the same contents when read from the Secure, Non-secure, Root, and Realm MPAM feature pages unless the register contents are different for the different versions:
- MPAMF_CCAP_IDR_s is permitted to have either the same or different contents to MPAMF_CCAP_IDR_ns, MPAMF_CCAP_IDR_rt, or MPAMF_CCAP_IDR_rl.
- MPAMF_CCAP_IDR_ns is permitted to have either the same or different contents to MPAMF_CCAP_IDR_rt or MPAMF_CCAP_IDR_rl.
- MPAMF_CCAP_IDR_rt is permitted to have either the same or different contents to MPAMF_CCAP_IDR_rl.
- There must be separate registers in the Secure (MPAMF_CCAP_IDR_s), Non-secure (MPAMF_CCAP_IDR_ns), Root (MPAMF_CCAP_IDR_rt), and Realm (MPAMF_CCAP_IDR_rl) MPAM feature pages.

If any one of these features is implemented:

- FEAT_MPAMv0p1
- FEAT_MPAMv1p1
- FEAT_MPAMv2_MSC

then, the following statements apply:

- When [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS is 1, MPAMF_CCAP_IDR shows the configuration of cache capacity partitioning for the cache resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS. Fields that mention RIS in their field descriptions have values that track the implemented properties of the resource instance. Fields that do not mention RIS are constant across all resource instances.

#### MPAMF_CCAP_IDR can be accessed through the memory-mapped interfaces

| Component | Offset |
| --- | --- |
| MPAM | `0x0038` |

When FEAT_MPAMv2_MSC is implemented, accesses to this register are **RO**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_s | `0x0038` | MPAMF_CCAP_IDR_s |

When FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented, accesses to this register are **RO**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_ns | `0x0038` | MPAMF_CCAP_IDR_ns |

When FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented, accesses to this register are **RO**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rt | `0x0038` | MPAMF_CCAP_IDR_rt |

When FEAT_RME is implemented and (FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented), accesses to this register are **RO**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rl | `0x0038` | MPAMF_CCAP_IDR_rl |

When FEAT_RME is implemented and (FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented), accesses to this register are **RO**.
