# MPAMF_ERR_MSI_ATTR — MPAM Error MSI Write Attributes Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-mpamf_err_msi_attr.html)

MPAMF_ERR_MSI_ATTR is a 32-bit read/write register that controls MPAM error MSI write attributes for MPAM errors in this MSC.

### Configuration

The power domain of MPAMF_ERR_MSI_ATTR is **IMPLEMENTATION DEFINED**.

This register is present only when (FEAT_MPAMv0p1 is implemented, or FEAT_MPAMv1p1 is implemented, or FEAT_MPAMv2_MSC is implemented) and MPAMF_IDR.HAS_ERR_MSI == '1'. Otherwise, direct accesses to MPAMF_ERR_MSI_ATTR are **RES0**.

If FEAT_MPAMv1p1 or FEAT_MPAMv0p1 is implemented, then the following statements apply:

- MPAMF_ERR_MSI_ATTR_s controls the attributes of Secure MPAM error MSI writes.
- MPAMF_ERR_MSI_ATTR_ns controls the attributes of Non-secure MPAM error MSI writes.
- If FEAT_RME is implemented, then the following statements also apply:
  - MPAMF_ERR_MSI_ATTR_rt controls the attributes of Root MPAM error MSI writes.
  - MPAMF_ERR_MSI_ATTR_rl controls the attributes of Realm MPAM error MSI writes.

The power and reset domain of each MSC component is specific to that component.

### Attributes

MPAMF_ERR_MSI_ATTR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:30]` | RES0 |
| `[29:28]` | MSI_SH |
| `[27:24]` | MSI_MEMATTR |
| `[23:1]` | RES0 |
| `[0]` | MSIEN |

#### Bits [31:30]

Reserved, **RES0**.

#### MSI_SH, bits [29:28]

Shareability attribute of MSI writes.

| MSI_SH | Meaning |
| --- | --- |
| 0b00 | Non-shareable. |
| 0b01 | Reserved, **CONSTRAINED UNPREDICTABLE**. |
| 0b10 | Outer Shareable. |
| 0b11 | Inner Shareable. |

When MPAMF_ERR_MSI_ATTR.MSI_MEMATTR specifies a Device memory type, the contents of this field are IGNORED and Shareability is effectively Outer Shareable.

#### MSI_MEMATTR, bits [27:24]

Memory attributes of MSI writes.

> This encoding matches the VMSAv8-64 stage 2 MemAttr[3:0] field as described in the Arm ARM, except that the following encodings are Reserved (not **UNPREDICTABLE**).

| MSI_MEMATTR | Meaning |
| --- | --- |
| 0b0000 | Device-nGnRnE. |
| 0b0001 | Device-nGnRE. |
| 0b0010 | Device-nGRE. |
| 0b0011 | Device-GRE. |
| 0b0100 | Reserved. Behave as Device-nGnRnE, `0b0000`. |
| 0b0101 | Normal Inner Non-cacheable, Outer Non-cacheable. |
| 0b0110 | Normal Inner Write-Through Cacheable, Outer Non-cacheable. |
| 0b0111 | Normal Inner Write-Back Cacheable, Outer Non-cacheable. |
| 0b1000 | Reserved. Behave as Device-nGnRnE, `0b0000`. |
| 0b1001 | Normal Inner Non-Cacheable, Outer Write-Through Cacheable. |
| 0b1010 | Normal Inner Write-Through Cacheable, Outer Write-Through Cacheable. |
| 0b1011 | Normal Inner Write-Back Cacheable, Outer Write-Through Cacheable. |
| 0b1100 | Reserved. Behave as Device-nGnRnE, `0b0000`. |
| 0b1101 | Normal Inner Non-cacheable, Outer Write-Back Cacheable. |
| 0b1110 | Normal Inner Write-Through Cacheable, Outer Write-Back Cacheable. |
| 0b1111 | Normal Inner Write-Back Cacheable, Outer Write-Back Cacheable. |

When this field specifies a Device memory type, the contents of MPAMF_ERR_MSI_ATTR.MSI_SH are IGNORED and Shareability is effectively Outer Shareable.

Device types may be implemented as any Device type with more than 'n' characters. For example, if this field is set to `0b0010`, an implementation may treat the MSI write as the specified type, Device-nGRE, or as Device-nGnRE or as Device-nGnRnE.

Reserved encodings `0b0100`, `0b1000`, and `0b1100` must be implemented to behave the same as the `0b0000` encoding.

#### Bits [23:1]

Reserved, **RES0**.

#### MSIEN, bit [0]

Error interrupt MSI Enable.

| MSIEN | Meaning |
| --- | --- |
| 0b0 | MPAM error MSI writes are not generated to signal enabled MPAM error interrupts. When error MSI writes are disabled, hardwired error interrupts could be generated. |
| 0b1 | MPAM error MSI writes are generated to signal enabled MPAM error interrupts. When error MSI writes are enabled, hardwired error interrupts are not generated. |

The value of this field affects whether hardwired error interrupts are generated.

The reset behavior of this field is:

- On a MSC reset, this field resets to `'0'`.

## Accessing MPAMF_ERR_MSI_ATTR

If both FEAT_MPAM and FEAT_RME are implemented, the following statements apply:

- In a system that supports Secure, Non-secure, Root, and Realm memory maps, there must be MPAM feature pages in all four address maps:
- MPAMF_ERR_MSI_ATTR_s must only be accessible from the Secure MPAM feature page.
- MPAMF_ERR_MSI_ATTR_ns must only be accessible from the Non-secure MPAM feature page.
- MPAMF_ERR_MSI_ATTR_rt must only be accessible from the Root MPAM feature page.
- MPAMF_ERR_MSI_ATTR_rl must only be accessible from the Realm MPAM feature page.
- MPAMF_ERR_MSI_ATTR_s, MPAMF_ERR_MSI_ATTR_ns, MPAMF_ERR_MSI_ATTR_rt, and MPAMF_ERR_MSI_ATTR_rl must be separate registers:
- The Secure instance (MPAMF_ERR_MSI_ATTR_s) accesses the memory access attributes for MSI write to signal an MPAM error used for Secure PARTIDs.
- The Non-secure instance (MPAMF_ERR_MSI_ATTR_ns) accesses the memory access attributes for MSI write to signal an MPAM error used for Non-secure PARTIDs.
- The Root instance (MPAMF_ERR_MSI_ATTR_rt) accesses the memory access attributes for MSI write to signal an MPAM error used for Root PARTIDs.
- The Realm instance (MPAMF_ERR_MSI_ATTR_rl) accesses the memory access attributes for MSI write to signal an MPAM error used for Realm PARTIDs.

#### MPAMF_ERR_MSI_ATTR can be accessed through the memory-mapped interfaces

| Component | Offset |
| --- | --- |
| MPAM | `0x00EC` |

When FEAT_MPAMv2_MSC is implemented, accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_s | `0x00EC` | MPAMF_ERR_MSI_ATTR_s |

When FEAT_MPAMv1p1 is implemented or FEAT_MPAMv0p1 is implemented, accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_ns | `0x00EC` | MPAMF_ERR_MSI_ATTR_ns |

When FEAT_MPAMv1p1 is implemented or FEAT_MPAMv0p1 is implemented, accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rt | `0x00EC` | MPAMF_ERR_MSI_ATTR_rt |

When FEAT_RME is implemented and (FEAT_MPAMv1p1 is implemented or FEAT_MPAMv0p1 is implemented), accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rl | `0x00EC` | MPAMF_ERR_MSI_ATTR_rl |

When FEAT_RME is implemented and (FEAT_MPAMv1p1 is implemented or FEAT_MPAMv0p1 is implemented), accesses to this register are **RW**.
