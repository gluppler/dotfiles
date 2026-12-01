# MSMON_OFLOW_MSI_ATTR — MPAM Monitor Overflow MSI Write Attributes Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-msmon_oflow_msi_attr.html)

MSMON_OFLOW_MSI_ATTR is a 32-bit read/write register that controls MPAM monitor overflow MSI write attributes for MPAM monitor overflows in this MSC.

### Configuration

The power domain of MSMON_OFLOW_MSI_ATTR is **IMPLEMENTATION DEFINED**.

This register is present only when (FEAT_MPAMv1p1 is implemented or FEAT_MPAMv2_MSC is implemented) and MPAMF_MSMON_IDR.HAS_OFLW_MSI == '1'. Otherwise, direct accesses to MSMON_OFLOW_MSI_ATTR are **RES0**.

If FEAT_MPAMv1p1 is implemented, then the following statements apply:

- MSMON_OFLOW_MSI_ATTR_s controls Secure MPAM monitor overflow MSI writes.
- MSMON_OFLOW_MSI_ATTR_ns controls Non-secure MPAM monitor overflow MSI writes.
- If FEAT_RME is implemented, then the following statements also apply:
  - MSMON_OFLOW_MSI_ATTR_rt controls Root MPAM monitor overflow MSI writes.
  - MSMON_OFLOW_MSI_ATTR_rl controls Realm MPAM monitor overflow MSI writes.

[MSMON_OFLOW_MSI_ADDR_L](ext-msmon_oflow_msi_addr_l.md), [MSMON_OFLOW_MSI_ADDR_H](ext-msmon_oflow_msi_addr_h.md), [MSMON_OFLOW_MSI_ATTR](ext-msmon_oflow_msi_attr.md), [MSMON_OFLOW_MSI_DATA](ext-msmon_oflow_msi_data.md), and [MSMON_OFLOW_MSI_MPAM](ext-msmon_oflow_msi_mpam.md) must all be implemented to support MSI writes for monitor overflow interrupts.

The power and reset domain of each MSC component is specific to that component.

### Attributes

MSMON_OFLOW_MSI_ATTR is a 32-bit register.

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

When MSMON_OFLOW_MSI_ATTR.MSI_MEMATTR specifies a Device memory type, the contents of this field are IGNORED and Shareability is effectively Outer Shareable.

#### MSI_MEMATTR, bits [27:24]

Memory attributes of MSI writes.

> This encoding matches the VMSAv8-64 stage 2 MemAttr[3:0] field as described in the Arm ARM, except that the following encodings are Reserved (not **UNPREDICTABLE**) and behave as DEvice-nGnRnE: `0b0100`, `0b1000`, and `0b1100`.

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

When this field specifies a Device memory type, the contents of MSMON_OFLOW_MSI_ATTR.MSI_SH are IGNORED and Shareability is effectively Outer Shareable.

Device types may be implemented as any Device type with more n characters. For example, if this field is set to `0b0010`, an implementation may treat the MSI write as the specified type, Device-nGRE, or as Device-nGnRE or as Device-nGnRnE.

Reserved encodings `0b0100`, `0b1000`, and `0b1100` must be implemented to behave the same as the `0b0000` encoding.

#### Bits [23:1]

Reserved, **RES0**.

#### MSIEN, bit [0]

Monitor overflow MSI write enable.

| MSIEN | Meaning |
| --- | --- |
| 0b0 | MPAM monitor overflow MSI writes are not generated to signal enabled MPAM monitor overflow interrupts. When monitor overflow MSI writes are disabled, hardwired monitor overflow interrupt could be generated if hardwired monitor overflow interrupt is implemented. |
| 0b1 | MPAM monitor overflow MSI writes are generated to signal enabled MPAM monitor overflow interrupts. When monitor overflow MSI writes are enabled, hardwired monitor overflow interrupts are not generated. |

This enable affects whether a hardwired overflow interrupt is generated.

The reset behavior of this field is:

- On a MSC reset, this field resets to `'0'`.

## Accessing MSMON_OFLOW_MSI_ATTR

This register is within the MPAM feature page memory frames.

In a system that supports Secure, Non-secure, Root, and Realm memory maps, there must be MPAM feature pages in all four address maps:

- MSMON_OFLOW_MSI_ATTR_s must only be accessible from the Secure MPAM feature page.
- MSMON_OFLOW_MSI_ATTR_ns must only be accessible from the Non-secure MPAM feature page.
- MSMON_OFLOW_MSI_ATTR_rt must only be accessible from the Root MPAM feature page.
- MSMON_OFLOW_MSI_ATTR_rl must only be accessible from the Realm MPAM feature page.

MSMON_OFLOW_MSI_ATTR_s, MSMON_OFLOW_MSI_ATTR_ns, MSMON_OFLOW_MSI_ATTR_rt, and MSMON_OFLOW_MSI_ATTR_rl must be separate registers:

- The Secure instance (MSMON_OFLOW_MSI_ATTR_s) accesses the monitor overflow MSI write attributes of Secure monitors.
- The Non-secure instance (MSMON_OFLOW_MSI_ATTR_ns) accesses the monitor overflow MSI write attributes of Non-secure monitors.
- The Root instance (MSMON_OFLOW_MSI_ATTR_rt) accesses the monitor overflow MSI write attributes of Root monitors.
- The Realm instance (MSMON_OFLOW_MSI_ATTR_rl) accesses the monitor overflow MSI write attributes of Realm monitors.

#### MSMON_OFLOW_MSI_ATTR can be accessed through the memory-mapped interfaces

| Component | Offset |
| --- | --- |
| MPAM | `0x08EC` |

When FEAT_MPAMv2_MSC is implemented, accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_s | `0x08EC` | MSMON_OFLOW_MSI_ATTR_s |

When FEAT_MPAMv1p1 is implemented, accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_ns | `0x08EC` | MSMON_OFLOW_MSI_ATTR_ns |

When FEAT_MPAMv1p1 is implemented, accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rt | `0x08EC` | MSMON_OFLOW_MSI_ATTR_rt |

When FEAT_RME is implemented and FEAT_MPAMv1p1 is implemented, accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rl | `0x08EC` | MSMON_OFLOW_MSI_ATTR_rl |

When FEAT_RME is implemented and FEAT_MPAMv1p1 is implemented, accesses to this register are **RW**.
