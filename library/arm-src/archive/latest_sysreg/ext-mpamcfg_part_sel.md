# MPAMCFG_PART_SEL — MPAM Partition Configuration Selection Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-mpamcfg_part_sel.html)

Selects a partition ID to configure.

After setting this register with a PARTID, software (usually a hypervisor) can perform a series of accesses to MPAMCFG registers to configure parameters for MPAM resource controls to use when requests have that PARTID.

### Configuration

The power domain of MPAMCFG_PART_SEL is **IMPLEMENTATION DEFINED**.

This register is present only when ((FEAT_MPAMv0p1 is implemented or FEAT_MPAMv1p0 is implemented) and (MPAMF_IDR.MPAMv0or1px.HAS_CCAP_PART == '1', or MPAMF_IDR.MPAMv0or1px.HAS_CPOR_PART == '1', or MPAMF_IDR.MPAMv0or1px.HAS_MBW_PART == '1', or MPAMF_IDR.MPAMv0or1px.HAS_PRI_PART == '1', or MPAMF_IDR.MPAMv0or1px.HAS_PARTID_NRW == '1', or (MPAMF_IDR.MPAMv0or1px.HAS_IMPL_IDR == '1' and (FEAT_MPAMv0p1 is not implemented and FEAT_MPAMv1p1 is not implemented)), or ((FEAT_MPAMv0p1 is implemented or FEAT_MPAMv1p1 is implemented), MPAMF_IDR.MPAMv0or1px.HAS_IMPL_IDR == '1', and (MPAMF_IDR.MPAMv0or1p1.EXT == '0' or (MPAMF_IDR.MPAMv0or1p1.EXT == '1' and MPAMF_IDR.MPAMv0or1p1.NO_IMPL_PART == '0'))))) or (FEAT_MPAMv2_MSC is implemented and (MPAMF_IDR.MPAMv2.HAS_CCAP_PART == '1', or MPAMF_IDR.MPAMv2.HAS_CPOR_PART == '1', or MPAMF_IDR.MPAMv2.HAS_MBW_PART == '1', or MPAMF_IDR.MPAMv2.HAS_PRI_PART == '1', or MPAMF_IDR.MPAMv2.HAS_PARTID_NRW == '1', or (MPAMF_IDR.MPAMv2.HAS_IMPL_IDR == '1' and MPAMF_IDR.MPAMv2.NO_IMPL_PART == '0'))). Otherwise, direct accesses to MPAMCFG_PART_SEL are **RES0**.

If FEAT_MPAMv1p0 or FEAT_MPAMv0p1 is implemented, then the following statements apply:

- MPAMCFG_PART_SEL_s selects a Secure PARTID to configure.
- MPAMCFG_PART_SEL_ns selects a Non-secure PARTID to configure.
- If FEAT_RME is implemented, then the following statements also apply:
  - MPAMCFG_PART_SEL_rt selects a Root PARTID to configure.
  - MPAMCFG_PART_SEL_rl selects a Realm PARTID to configure.

The power and reset domain of each MSC component is specific to that component.

### Attributes

MPAMCFG_PART_SEL is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:28]` | RES0 |
| `[27:24]` | RIS |
| `[23:19]` | RES0 |
| `[18]` | DEFAULT_PARTID |
| `[17]` | INGRESS_TL |
| `[16]` | INTERNAL |
| `[15:0]` | PARTID_SEL |

#### Bits [31:28]

Reserved, **RES0**.

#### RIS, bits [27:24] when (FEAT_MPAMv0p1 is implemented or FEAT_MPAMv1p1 is implemented), MPAMF_IDR.MPAMv0or1p1.EXT == '1', and MPAMF_IDR.MPAMv0or1p1.HAS_RIS == '1'

Resource Instance Selector. RIS selects one resource to configure through MPAMCFG registers and describe with MPAMF ID registers.

#### Otherwise

Reserved, **RES0**.

#### Bits [23:19]

Reserved, **RES0**.

#### DEFAULT_PARTID, bit [18] when FEAT_MPAM_MSC_DCTRL is implemented

Disables PARTID selection and instead configures the default resource control behavior.

| DEFAULT_PARTID | Meaning |
| --- | --- |
| 0b0 | PARTID_SEL is interpreted as a request PARTID. |
| 0b1 | PARTID_SEL is ignored and any access to MPAMCFG registers is intended to be for configuring the default resource control behavior. |

#### Otherwise

Reserved, **RES0**.

#### INGRESS_TL, bit [17] when FEAT_MPAM_MSC_DOMAINS is implemented

Indicates that PARTID_SEL is used for ingress translation.

| INGRESS_TL | Meaning |
| --- | --- |
| 0b0 | PARTID_SEL is interpreted as a request PARTID for configuring MSC controls. |
| 0b1 | PARTID_SEL is interpreted as an untranslated ingress request PARTID to be used for configuring direct translations. |

Accessing this field has the following behavior:

- Access to this field is **RAZ/WI** if any of the following are true:
  - (FEAT_MPAMv0p1 is implemented or FEAT_MPAMv1p1 is implemented) and (MPAMF_IDR.MPAMv0or1p1.EXT == '0' or MPAMF_IDR.MPAMv0or1p1.HAS_IN_TL == '0').
  - FEAT_MPAMv2_MSC is implemented and MPAMF_IDR.MPAMv2.HAS_IN_TL == '0'.

#### Otherwise

Reserved, **RES0**.

#### INTERNAL, bit [16] when ((FEAT_MPAMv0p1 is implemented or FEAT_MPAMv1p0 is implemented) and MPAMF_IDR.MPAMv0or1px.HAS_PARTID_NRW == '1') or (FEAT_MPAMv2_MSC is implemented and MPAMF_IDR.MPAMv2.HAS_PARTID_NRW == '1')

Internal PARTID.

| INTERNAL | Meaning |
| --- | --- |
| 0b0 | PARTID_SEL is interpreted as a request PARTID. |
| 0b1 | PARTID_SEL is interpreted as an internal PARTID. |

For accesses to [MPAMCFG_INTPARTID](ext-mpamcfg_intpartid.md), PARTID_SEL is interpreted as a request PARTID and the value of INTERNAL must be 0.

For accesses to MPAMCFG registers other than [MPAMCFG_INTPARTID](ext-mpamcfg_intpartid.md), PARTID_SEL is interpreted as an internal PARTID and the value of INTERNAL must be 1.

If PARTID narrowing is implemented as indicated by [MPAMF_IDR](ext-mpamf_idr.md).HAS_PARTID_NRW = 1, when accessing other MPAMCFG registers the value of the MPAMCFG_PART_SEL.INTERNAL bit is checked for these conditions:

- When the [MPAMCFG_INTPARTID](ext-mpamcfg_intpartid.md) register is read or written, if the value of MPAMCFG_PART_SEL.INTERNAL is not 0, an Unexpected_INTERNAL error is set in [MPAMF_ESR](ext-mpamf_esr.md).
- When an MPAMCFG register other than [MPAMCFG_INTPARTID](ext-mpamcfg_intpartid.md) is read or written, if the value of MPAMCFG_PART_SEL.INTERNAL is not 1, [MPAMF_ESR](ext-mpamf_esr.md) is set to indicate an intPARTID_Range error.

In either error case listed here, the value returned by a read operation is **UNPREDICTABLE**, and the control settings are not affected by a write.

#### Otherwise

Reserved, **RES0**.

#### PARTID_SEL, bits [15:0]

Selects the partition ID to configure.

Reads and writes to other MPAMCFG registers are indexed by PARTID_SEL and by the NS bit used to access MPAMCFG_PART_SEL to access the configuration for a single partition.

## Accessing MPAMCFG_PART_SEL

If both FEAT_MPAM and FEAT_RME are implemented, the following statements apply:

- In a system that supports Secure, Non-secure, Root, and Realm memory maps, there must be MPAM feature pages in all four address maps:
- MPAMCFG_PART_SEL_s must only be accessible from the Secure MPAM feature page.
- MPAMCFG_PART_SEL_ns must only be accessible from the Non-secure MPAM feature page.
- MPAMCFG_PART_SEL_rt must only be accessible from the Root MPAM feature page.
- MPAMCFG_PART_SEL_rl must only be accessible from the Realm MPAM feature page.
- MPAMCFG_PART_SEL_s, MPAMCFG_PART_SEL_ns, MPAMCFG_PART_SEL_rt, and MPAMCFG_PART_SEL_rl must be separate registers:
- The Secure instance (MPAMCFG_PART_SEL_s) accesses the PARTID selector used for Secure PARTIDs.
- The Non-secure instance (MPAMCFG_PART_SEL_ns) accesses the PARTID selector used for Non-secure PARTIDs.
- The Root instance (MPAMCFG_PART_SEL_rt) accesses the PARTID selector used for Root PARTIDs.
- The Realm instance (MPAMCFG_PART_SEL_rl) accesses the PARTID selector used for Realm PARTIDs.

#### MPAMCFG_PART_SEL can be accessed through the memory-mapped interfaces

| Component | Offset |
| --- | --- |
| MPAM | `0x0100` |

When FEAT_MPAMv2_MSC is implemented, accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_s | `0x0100` | MPAMCFG_PART_SEL_s |

When FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented, accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_ns | `0x0100` | MPAMCFG_PART_SEL_ns |

When FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented, accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rt | `0x0100` | MPAMCFG_PART_SEL_rt |

When FEAT_RME is implemented and (FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented), accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rl | `0x0100` | MPAMCFG_PART_SEL_rl |

When FEAT_RME is implemented and (FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented), accesses to this register are **RW**.
