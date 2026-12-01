# ERRERICR2 — Error Recovery Interrupt Configuration Register 2

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-errericr2.html)

Error Recovery Interrupt control and configuration register.

### Configuration

This register is present only when FEAT_RASSA_IRQCR is implemented and (FEAT_RASSA_ERI is implemented or (FEAT_RASSA_IRQCR_SIMPLE is not implemented and FEAT_RASSA_IRQCR_MSI is not implemented)). Otherwise, direct accesses to ERRERICR2 are **RES0**.

ERRERICR2 is implemented only as part of a memory-mapped group of error records.

### Attributes

ERRERICR2 is a 32-bit register.

## Field descriptions

### When FEAT_RASSA_IRQCR_SIMPLE is implemented:

| Bits | Field |
| --- | --- |
| `[31:8]` | RES0 |
| `[7]` | IRQEN |
| `[6:0]` | RES0 |

#### Bits [31:8]

Reserved, **RES0**.

#### IRQEN, bit [7]

Interrupts enable. Enables generation of interrupts.

| IRQEN | Meaning |
| --- | --- |
| 0b0 | Disabled. |
| 0b1 | Enabled. |

The reset behavior of this field is:

- On an Error recovery reset, this field resets to an **IMPLEMENTATION DEFINED** value.

#### Bits [6:0]

Reserved, **RES0**.

### When FEAT_RASSA_IRQCR_MSI is implemented:

| Bits | Field |
| --- | --- |
| `[31:8]` | RES0 |
| `[7]` | IRQEN |
| `[6]` | NSMSI |
| `[5:4]` | SH |
| `[3:0]` | MemAttr |

#### Bits [31:8]

Reserved, **RES0**.

#### IRQEN, bit [7] when the component supports disabling message signaled interrupts

Message signaled interrupt enable. Enables generation of message signaled interrupts.

| IRQEN | Meaning |
| --- | --- |
| 0b0 | Disabled. |
| 0b1 | Enabled. |

The reset behavior of this field is:

- On an Error recovery reset, this field resets to `'0'`.

#### Otherwise

Reserved, **RES0**.

Message signaled interrupts are always enabled.

#### NSMSI, bit [6] when the component supports configuring the physical address space for message signaled interrupts

Non-secure message signaled interrupt. Defines the physical address space for message signaled interrupts.

| NSMSI | Meaning |
| --- | --- |
| 0b0 | Secure physical address space. |
| 0b1 | Non-secure physical address space. |

The reset behavior of this field is:

- On an Error recovery reset, this field resets to an **IMPLEMENTATION DEFINED** value.

Accessing this field has the following behavior:

- When an access is Non-secure, access to this field is **RO**.
- When an access is Realm, access to this field is **RO**.
- Otherwise, access to this field is **RW**.

#### Otherwise

Reserved, **RES0**.

The physical address space for message signaled interrupts is **IMPLEMENTATION DEFINED**.

#### SH, bits [5:4] when the component supports configuring the Shareability domain for message signaled interrupts

Shareability. Defines the Shareability domain for message signaled interrupts.

| SH | Meaning |
| --- | --- |
| 0b00 | Not shared. |
| 0b10 | Outer Shareable. |
| 0b11 | Inner Shareable. |

All other values are reserved.

This field is ignored when ERRERICR2.MemAttr specifies any of the following memory types:

- Any Device memory type.
- Normal memory, Inner Non-cacheable, Outer Non-cacheable.

All Device and Normal Inner Non-cacheable Outer Non-cacheable memory regions are always treated as Outer Shareable.

The reset behavior of this field is:

- On an Error recovery reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

The Shareability domain for message signaled interrupts is **IMPLEMENTATION DEFINED**.

#### MemAttr, bits [3:0] when the component supports configuring the memory type for message signaled interrupts

Memory type. Defines the memory type and attributes for message signaled interrupts.

| MemAttr | Meaning |
| --- | --- |
| 0b0000 | Device-nGnRnE memory. |
| 0b0001 | Device-nGnRE memory. |
| 0b0010 | Device-nGRE memory. |
| 0b0011 | Device-GRE memory. |
| 0b0101 | Normal memory, Inner Non-cacheable, Outer Non-cacheable. |
| 0b0110 | Normal memory, Inner Write-Through, Outer Non-cacheable. |
| 0b0111 | Normal memory, Inner Write-Back, Outer Non-cacheable. |
| 0b1001 | Normal memory, Inner Non-cacheable, Outer Write-Through. |
| 0b1010 | Normal memory, Inner Write-Through, Outer Write-Through. |
| 0b1011 | Normal memory, Inner Write-Back, Outer Write-Through. |
| 0b1101 | Normal memory, Inner Non-cacheable, Outer Write-Back. |
| 0b1110 | Normal memory, Inner Write-Through, Outer Write-Back. |
| 0b1111 | Normal memory, Inner Write-Back, Outer Write-Back. |

All other values are reserved.

> This is the same format as the VMSAv8-64 stage 2 memory region attributes.

The reset behavior of this field is:

- On an Error recovery reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

The memory type used for message signaled interrupts is **IMPLEMENTATION DEFINED**.

### Otherwise:

| Bits | Field |
| --- | --- |
| `[31:0]` | IMPLEMENTATION DEFINED |

#### IMPLEMENTATION DEFINED, bits [31:0]

**IMPLEMENTATION DEFINED**.

## Accessing ERRERICR2

If the implementation does not use the recommended layout for the ERRIRQCR registers then accesses to ERRERICR2 are **IMPLEMENTATION DEFINED**.

This section shows the offset of ERRERICR2 when FEAT_RASSA_4KB_GRP is implemented. If FEAT_RASSA_16KB_GRP or FEAT_RASSA_64KB_GRP is implemented, see RAS memory-mapped error record groups for the offset of ERRERICR2.

#### ERRERICR2 can be accessed through the memory-mapped interfaces

| Component | Offset | Instance |
| --- | --- | --- |
| RAS | `0xE9C` | ERRERICR2 |

Accessible as follows:

- When FEAT_RASSA_IRQCR_MSI is implemented, (an access is Non-secure or an access is Realm), and ERRERICR2.NSMSI configures the physical address space for message-signaled interrupts as Secure, accesses to this register are **RO**.
- Otherwise, accesses to this register are **RW**.
