# MPAMF_ERR_MSI_MPAM — MPAM Error MSI Write MPAM Information Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-mpamf_err_msi_mpam.html)

MPAMF_ERR_MSI_MPAM is a 32-bit read/write register that sets the MPAM information for error MSI write attributes for MPAM errors in this MSC.

### Configuration

The power domain of MPAMF_ERR_MSI_MPAM is **IMPLEMENTATION DEFINED**.

This register is present only when (FEAT_MPAMv0p1 is implemented, or FEAT_MPAMv1p1 is implemented, or FEAT_MPAMv2_MSC is implemented) and MPAMF_IDR.HAS_ERR_MSI == '1'. Otherwise, direct accesses to MPAMF_ERR_MSI_MPAM are **RES0**.

If FEAT_MPAMv0p1 or FEAT_MPAMv1p1 is implemented, the register is banked, and the following statements apply:

- MPAMF_ERR_MSI_MPAM_s controls MPAM information labeling of Secure MPAM error MSI writes.
- MPAMF_ERR_MSI_MPAM_ns controls MPAM information labeling of Non-secure MPAM error MSI writes.
- If FEAT_RME is implemented, the following statements also apply:
  - MPAMF_ERR_MSI_MPAM_rt controls MPAM information labeling of Root MPAM error MSI writes.
  - MPAMF_ERR_MSI_MPAM_rl controls MPAM information labeling of Realm MPAM error MSI writes.

The power and reset domain of each MSC component is specific to that component.

### Attributes

MPAMF_ERR_MSI_MPAM is a 32-bit register.

## Field descriptions

### When FEAT_MPAMv2_MSC is implemented:

| Bits | Field |
| --- | --- |
| `[31:16]` | PMG |
| `[15:0]` | PARTID |

#### PMG, bits [31:16]

Performance monitoring group for MSI write attributes for MPAM errors in this MSC.

The reset behavior of this field is:

- On a MSC reset, this field resets to an architecturally **UNKNOWN** value.

#### PARTID, bits [15:0]

Partition number for MSI write attributes for MPAM errors in this MSC.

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

Performance monitoring group property for PARTID MSC error interrupt write.

The reset behavior of this field is:

- On a MSC reset, this field resets to an architecturally **UNKNOWN** value.

#### PARTID, bits [15:0]

Partition ID for MSC error interrupt write.

The PARTID in this register is in the Secure PARTID space in the MPAMF_ERR_MSI_MPAM_s instance and in the Non-secure PARTID space in the MPAMF_ERR_MSI_MPAM_ns instance of this register.

The reset behavior of this field is:

- On a MSC reset, this field resets to an architecturally **UNKNOWN** value.

## Accessing MPAMF_ERR_MSI_MPAM

If both FEAT_MPAM and FEAT_RME are implemented, the following statements apply:

- In a system that supports Secure, Non-secure, Root, and Realm memory maps, there must be MPAM feature pages in all four address maps:
- MPAMF_ERR_MSI_MPAM_s must only be accessible from the Secure MPAM feature page.
- MPAMF_ERR_MSI_MPAM_ns must only be accessible from the Non-secure MPAM feature page.
- MPAMF_ERR_MSI_MPAM_rt must only be accessible from the Root MPAM feature page.
- MPAMF_ERR_MSI_MPAM_rl must only be accessible from the Realm MPAM feature page.
- MPAMF_ERR_MSI_MPAM_s, MPAMF_ERR_MSI_MPAM_ns, MPAMF_ERR_MSI_MPAM_rt, and MPAMF_ERR_MSI_MPAM_rl must be separate registers:
- The Secure instance (MPAMF_ERR_MSI_MPAM_s) accesses the MPAM information for MSI write request to signal an MPAM error used for Secure PARTIDs.
- The Non-secure instance (MPAMF_ERR_MSI_MPAM_ns) accesses the MPAM information for MSI write request to signal an MPAM error used for Non-secure PARTIDs.
- The Root instance (MPAMF_ERR_MSI_MPAM_rt) accesses the MPAM information for MSI write request to signal an MPAM error used for Root PARTIDs.
- The Realm instance (MPAMF_ERR_MSI_MPAM_rl) accesses the MPAM information for MSI write request to signal an MPAM error used for Realm PARTIDs.

#### MPAMF_ERR_MSI_MPAM can be accessed through the memory-mapped interfaces

| Component | Offset |
| --- | --- |
| MPAM | `0x00DC` |

When FEAT_MPAMv2_MSC is implemented, accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_s | `0x00DC` | MPAMF_ERR_MSI_MPAM_s |

When FEAT_MPAMv1p1 is implemented or FEAT_MPAMv0p1 is implemented, accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_ns | `0x00DC` | MPAMF_ERR_MSI_MPAM_ns |

When FEAT_MPAMv1p1 is implemented or FEAT_MPAMv0p1 is implemented, accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rt | `0x00DC` | MPAMF_ERR_MSI_MPAM_rt |

When FEAT_RME is implemented and (FEAT_MPAMv1p1 is implemented or FEAT_MPAMv0p1 is implemented), accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rl | `0x00DC` | MPAMF_ERR_MSI_MPAM_rl |

When FEAT_RME is implemented and (FEAT_MPAMv1p1 is implemented or FEAT_MPAMv0p1 is implemented), accesses to this register are **RW**.
