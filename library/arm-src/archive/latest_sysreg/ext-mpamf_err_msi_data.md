# MPAMF_ERR_MSI_DATA — MPAM Error MSI Data Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-mpamf_err_msi_data.html)

MPAMF_ERR_MSI_DATA is a 32-bit read/write register for the MPAM error MSI data.

### Configuration

The power domain of MPAMF_ERR_MSI_DATA is **IMPLEMENTATION DEFINED**.

This register is present only when (FEAT_MPAMv0p1 is implemented, or FEAT_MPAMv1p1 is implemented, or FEAT_MPAMv2_MSC is implemented) and MPAMF_IDR.HAS_ERR_MSI == '1'. Otherwise, direct accesses to MPAMF_ERR_MSI_DATA are **RES0**.

If FEAT_MPAMv1p1 or FEAT_MPAMv0p1 is implemented, then the following statements apply:

- MPAMF_ERR_MSI_DATA_s is the data for the MSI write for error interrupts related to Secure PARTIDs.
- MPAMF_ERR_MSI_DATA_ns is the data for the MSI write for error interrupts related to Non-secure PARTIDs.
- If FEAT_RME is implemented, then the following statements also apply:
  - MPAMF_ERR_MSI_DATA_rt is the data for the MSI write for error interrupts related to Root PARTIDs.
  - MPAMF_ERR_MSI_DATA_rl is the data for the MSI write for error interrupts related to Realm PARTIDs.

The power and reset domain of each MSC component is specific to that component.

### Attributes

MPAMF_ERR_MSI_DATA is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:0]` | MSI_DATA |

#### MSI_DATA, bits [31:0]

MSI data to be written to ITS to signal an MSI.

## Accessing MPAMF_ERR_MSI_DATA

If both FEAT_MPAM and FEAT_RME are implemented, the following statements apply:

- In a system that supports Secure, Non-secure, Root, and Realm memory maps, there must be MPAM feature pages in all four address maps:
- MPAMF_ERR_MSI_DATA_s must only be accessible from the Secure MPAM feature page.
- MPAMF_ERR_MSI_DATA_ns must only be accessible from the Non-secure MPAM feature page.
- MPAMF_ERR_MSI_DATA_rt must only be accessible from the Root MPAM feature page.
- MPAMF_ERR_MSI_DATA_rl must only be accessible from the Realm MPAM feature page.
- MPAMF_ERR_MSI_DATA_s, MPAMF_ERR_MSI_DATA_ns, MPAMF_ERR_MSI_DATA_rt, and MPAMF_ERR_MSI_DATA_rl must be separate registers:
- The Secure instance (MPAMF_ERR_MSI_DATA_s) accesses the data for MSI write to signal an MPAM error used for Secure PARTIDs.
- The Non-secure instance (MPAMF_ERR_MSI_DATA_ns) accesses the data for MSI write to signal an MPAM error used for Non-secure PARTIDs.
- The Root instance (MPAMF_ERR_MSI_DATA_rt) accesses the data for MSI write to signal an MPAM error used for Root PARTIDs.
- The Realm instance (MPAMF_ERR_MSI_DATA_rl) accesses the data for MSI write to signal an MPAM error used for Realm PARTIDs.

#### MPAMF_ERR_MSI_DATA can be accessed through the memory-mapped interfaces

| Component | Offset |
| --- | --- |
| MPAM | `0x00E8` |

When FEAT_MPAMv2_MSC is implemented, accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_s | `0x00E8` | MPAMF_ERR_MSI_DATA_s |

When FEAT_MPAMv1p1 is implemented or FEAT_MPAMv0p1 is implemented, accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_ns | `0x00E8` | MPAMF_ERR_MSI_DATA_ns |

When FEAT_MPAMv1p1 is implemented or FEAT_MPAMv0p1 is implemented, accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rt | `0x00E8` | MPAMF_ERR_MSI_DATA_rt |

When FEAT_RME is implemented and (FEAT_MPAMv1p1 is implemented or FEAT_MPAMv0p1 is implemented), accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rl | `0x00E8` | MPAMF_ERR_MSI_DATA_rl |

When FEAT_RME is implemented and (FEAT_MPAMv1p1 is implemented or FEAT_MPAMv0p1 is implemented), accesses to this register are **RW**.
