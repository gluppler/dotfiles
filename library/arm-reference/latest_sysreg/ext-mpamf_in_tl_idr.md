# MPAMF_IN_TL_IDR — MPAM Ingress PARTID Translation ID Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-mpamf_in_tl_idr.html)

Indicates the ingress PARTID translation capabilities of the MSC.

### Configuration

The power domain of MPAMF_IN_TL_IDR is **IMPLEMENTATION DEFINED**.

This register is present only when FEAT_MPAM_MSC_DOMAINS is implemented and MPAMF_IDR.HAS_IN_TL == '1'. Otherwise, direct accesses to MPAMF_IN_TL_IDR are **RES0**.

The power and reset domain of each MSC component is specific to that component.

### Attributes

MPAMF_IN_TL_IDR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | HAS_DIRECT_TL |
| `[30]` | HAS_BASE_MASK |
| `[29:16]` | RES0 |
| `[15:0]` | IN_PARTID_MAX |

#### HAS_DIRECT_TL, bit [31]

Indicates support for direct ingress translation of PARTIDs.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_DIRECT_TL | Meaning |
| --- | --- |
| 0b0 | Direct ingress translation of PARTIDs is not supported. |
| 0b1 | Direct ingress translation of PARTIDs is supported for those PARTIDs with an explicitly set translation configuration. |

Access to this field is **RO**.

#### HAS_BASE_MASK, bit [30]

Indicates support for calculated ingress translation of PARTIDs using a configurable mask and base.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_BASE_MASK | Meaning |
| --- | --- |
| 0b0 | Calculated ingress translation of PARTIDs using a configurable mask and base is not supported. |
| 0b1 | Calculated ingress translation of PARTIDs using a configurable mask and base is supported for those PARTIDs without an explicitly set translation configuration. |

Access to this field is **RO**.

#### Bits [29:16]

Reserved, **RES0**.

#### IN_PARTID_MAX, bits [15:0] when MPAMF_IN_TL_IDR.HAS_DIRECT_TL == '1'

Maximum value for PARTIDs to be used as direct ingress translations, as configured in [MPAMCFG_IN_TL](ext-mpamcfg_in_tl.md).PARTID_TL.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

## Accessing MPAMF_IN_TL_IDR

If both FEAT_MPAM and FEAT_RME are implemented, the following statements apply:

- In a system that supports Secure, Non-secure, Root, and Realm memory maps, there must be MPAM feature pages in all four address maps.
- MPAMF_IN_TL_IDR must be readable from the Non-secure, Secure, Root, and Realm MPAM feature pages.
- MPAMF_IN_TL_IDR is permitted to have the same contents when read from the Secure, Non-secure, Root, and Realm MPAM feature pages unless the register contents are different for the different versions:
- MPAMF_IN_TL_IDR_s is permitted to have either the same or different contents to MPAMF_IN_TL_IDR_ns, MPAMF_IN_TL_IDR_rt, or MPAMF_IN_TL_IDR_rl.
- MPAMF_IN_TL_IDR_ns is permitted to have either the same or different contents to MPAMF_IN_TL_IDR_rt or MPAMF_IN_TL_IDR_rl.
- MPAMF_IN_TL_IDR_rt is permitted to have either the same or different contents to MPAMF_IN_TL_IDR_rl.
- There must be separate registers in the Secure (MPAMF_IN_TL_IDR_s), Non-secure (MPAMF_IN_TL_IDR_ns), Root (MPAMF_IN_TL_IDR_rt), and Realm (MPAMF_IN_TL_IDR_rl) MPAM feature pages.

#### MPAMF_IN_TL_IDR can be accessed through the memory-mapped interfaces

| Component | Offset |
| --- | --- |
| MPAM | `0x3000` |

When FEAT_MPAMv2_MSC is implemented, accesses to this register are **RO**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_s | `0x3000` | MPAMF_IN_TL_IDR_s |

When FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented, accesses to this register are **RO**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_ns | `0x3000` | MPAMF_IN_TL_IDR_ns |

When FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented, accesses to this register are **RO**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rt | `0x3000` | MPAMF_IN_TL_IDR_rt |

When FEAT_RME is implemented and (FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented), accesses to this register are **RO**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rl | `0x3000` | MPAMF_IN_TL_IDR_rl |

When FEAT_RME is implemented and (FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented), accesses to this register are **RO**.
