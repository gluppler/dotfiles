# MPAMF_PRI_IDR — MPAM Priority Partitioning Identification Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-mpamf_pri_idr.html)

Indicates which MPAM priority partitioning features are present on this MSC.

### Configuration

The power domain of MPAMF_PRI_IDR is **IMPLEMENTATION DEFINED**.

This register is present only when (FEAT_MPAMv0p1 is implemented, or FEAT_MPAMv1p0 is implemented, or FEAT_MPAMv2_MSC is implemented) and MPAMF_IDR.HAS_PRI_PART == '1'. Otherwise, direct accesses to MPAMF_PRI_IDR are **RES0**.

If [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS is 1, some fields in this register give information for the resource instance currently selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS. The description of every field affected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS has information within the field description.

If FEAT_MPAMv1p0 or FEAT_MPAMv0p1 is implemented, then the following statements apply:

- MPAMF_PRI_IDR_s indicates priority partitioning features accessed from the Secure MPAM feature page.
- MPAMF_PRI_IDR_ns indicates priority partitioning features accessed from the Non-secure MPAM feature page.
- If FEAT_RME is implemented, then the following statements also apply:
  - MPAMF_PRI_IDR_rt indicates priority partitioning features accessed from the Root MPAM feature page.
  - MPAMF_PRI_IDR_rl indicates priority partitioning features accessed from the Realm MPAM feature page.

The power and reset domain of each MSC component is specific to that component.

### Attributes

MPAMF_PRI_IDR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:26]` | RES0 |
| `[25:20]` | DSPRI_WD |
| `[19:18]` | RES0 |
| `[17]` | DSPRI_0_IS_LOW |
| `[16]` | HAS_DSPRI |
| `[15:10]` | RES0 |
| `[9:4]` | INTPRI_WD |
| `[3:2]` | RES0 |
| `[1]` | INTPRI_0_IS_LOW |
| `[0]` | HAS_INTPRI |

#### Bits [31:26]

Reserved, **RES0**.

#### DSPRI_WD, bits [25:20]

Number of implemented bits in the downstream priority field (DSPRI) of [MPAMCFG_PRI](ext-mpamcfg_pri.md).

If HAS_DSPRI == 1, this field must contain a value from 1 to 16, inclusive.

If HAS_DSPRI == 0, this field must be 0.

If RIS is implemented, this field indicates the number of downstream priority bits for the resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Bits [19:18]

Reserved, **RES0**.

#### DSPRI_0_IS_LOW, bit [17]

Indicates whether 0 in [MPAMCFG_PRI](ext-mpamcfg_pri.md).DSPRI is the lowest or the highest downstream priority.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| DSPRI_0_IS_LOW | Meaning |
| --- | --- |
| 0b0 | In the [MPAMCFG_PRI](ext-mpamcfg_pri.md).DSPRI field, a value of 0 means the highest priority. |
| 0b1 | In the [MPAMCFG_PRI](ext-mpamcfg_pri.md).DSPRI field, a value of 0 means the lowest priority. |

If RIS is implemented, this field indicates that 0 is the lowest downstream priority for the resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS.

Access to this field is **RO**.

#### HAS_DSPRI, bit [16]

Indicates that the [MPAMCFG_PRI](ext-mpamcfg_pri.md) register implements the DSPRI field.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_DSPRI | Meaning |
| --- | --- |
| 0b0 | This MSC supports priority partitioning, but does not implement a downstream priority (DSPRI) field in the [MPAMCFG_PRI](ext-mpamcfg_pri.md) register. |
| 0b1 | This MSC supports downstream priority partitioning and implements the downstream priority (DSPRI) field in the [MPAMCFG_PRI](ext-mpamcfg_pri.md) register. |

If RIS is implemented, this field indicates that downstream priority is implemented for the resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS.

Access to this field is **RO**.

#### Bits [15:10]

Reserved, **RES0**.

#### INTPRI_WD, bits [9:4]

Number of implemented bits in the internal priority field (INTPRI) in the [MPAMCFG_PRI](ext-mpamcfg_pri.md) register.

If HAS_INTPRI == 1, this field must contain a value from 1 to 16, inclusive.

If HAS_INTPRI == 0, this field must be 0.

If RIS is implemented, this field indicates the number of internal priority bits for the resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Bits [3:2]

Reserved, **RES0**.

#### INTPRI_0_IS_LOW, bit [1]

Indicates whether 0 in [MPAMCFG_PRI](ext-mpamcfg_pri.md).INTPRI is the lowest or the highest internal priority.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| INTPRI_0_IS_LOW | Meaning |
| --- | --- |
| 0b0 | In the [MPAMCFG_PRI](ext-mpamcfg_pri.md).INTPRI field, a value of 0 means the highest priority. |
| 0b1 | In the [MPAMCFG_PRI](ext-mpamcfg_pri.md).INTPRI field, a value of 0 means the lowest priority. |

If RIS is implemented, this field indicates that 0 is the lowest internal priority for the resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS.

Access to this field is **RO**.

#### HAS_INTPRI, bit [0]

Indicates that this MSC implements the INTPRI field in the [MPAMCFG_PRI](ext-mpamcfg_pri.md) register.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_INTPRI | Meaning |
| --- | --- |
| 0b0 | This MSC supports priority partitioning, but does not implement the internal priority (INTPRI) field in the [MPAMCFG_PRI](ext-mpamcfg_pri.md) register. |
| 0b1 | This MSC supports internal priority partitioning and implements the internal priority (INTPRI) field in the [MPAMCFG_PRI](ext-mpamcfg_pri.md) register. |

If RIS is implemented, this field indicates that internal priority is implemented for the resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS.

Access to this field is **RO**.

## Accessing MPAMF_PRI_IDR

If both FEAT_MPAM and FEAT_RME are implemented, the following statements apply:

- In a system that supports Secure, Non-secure, Root, and Realm memory maps, there must be MPAM feature pages in all four address maps.
- MPAMF_PRI_IDR must be readable from the Non-secure, Secure, Root, and Realm MPAM feature pages.
- MPAMF_PRI_IDR is permitted to have the same contents when read from the Secure, Non-secure, Root, and Realm MPAM feature pages unless the register contents are different for the different versions:
- MPAMF_PRI_IDR_s is permitted to have either the same or different contents to MPAMF_PRI_IDR_ns, MPAMF_PRI_IDR_rt, or MPAMF_PRI_IDR_rl.
- MPAMF_PRI_IDR_ns is permitted to have either the same or different contents to MPAMF_PRI_IDR_rt or MPAMF_PRI_IDR_rl.
- MPAMF_PRI_IDR_rt is permitted to have either the same or different contents to MPAMF_PRI_IDR_rl.
- There must be separate registers in the Secure (MPAMF_PRI_IDR_s), Non-secure (MPAMF_PRI_IDR_ns), Root (MPAMF_PRI_IDR_rt), and Realm (MPAMF_PRI_IDR_rl) MPAM feature pages.

If any one of these features is implemented:

- FEAT_MPAMv0p1
- FEAT_MPAMv1p1
- FEAT_MPAMv2_MSC

then, the following statements apply:

- When [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS is 1, MPAMF_PRI_IDR shows the configuration of priority partitioning for the resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS. Fields that mention RIS in their field descriptions have values that track the implemented properties of the resource instance. Fields that do not mention RIS are constant across all resource instances.

#### MPAMF_PRI_IDR can be accessed through the memory-mapped interfaces

| Component | Offset |
| --- | --- |
| MPAM | `0x0048` |

When FEAT_MPAMv2_MSC is implemented, accesses to this register are **RO**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_s | `0x0048` | MPAMF_PRI_IDR_s |

When FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented, accesses to this register are **RO**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_ns | `0x0048` | MPAMF_PRI_IDR_ns |

When FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented, accesses to this register are **RO**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rt | `0x0048` | MPAMF_PRI_IDR_rt |

When FEAT_RME is implemented and (FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented), accesses to this register are **RO**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rl | `0x0048` | MPAMF_PRI_IDR_rl |

When FEAT_RME is implemented and (FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented), accesses to this register are **RO**.
