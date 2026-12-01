# ERRERICR1 — Error Recovery Interrupt Configuration Register 1

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-errericr1.html)

Error Recovery Interrupt configuration register.

### Configuration

This register is present only when FEAT_RASSA_IRQCR is implemented and (FEAT_RASSA_ERI is implemented or (FEAT_RASSA_IRQCR_SIMPLE is not implemented and FEAT_RASSA_IRQCR_MSI is not implemented)). Otherwise, direct accesses to ERRERICR1 are **RES0**.

ERRERICR1 is implemented only as part of a memory-mapped group of error records.

### Attributes

ERRERICR1 is a 32-bit register.

## Field descriptions

### When FEAT_RASSA_IRQCR_SIMPLE is implemented:

| Bits | Field |
| --- | --- |
| `[31:0]` | RES0 |

#### Bits [31:0]

Reserved, **RES0**.

### When FEAT_RASSA_IRQCR_MSI is implemented:

| Bits | Field |
| --- | --- |
| `[31:0]` | DATA |

#### DATA, bits [31:0]

Payload for the message signaled interrupt.

The reset behavior of this field is:

- On an Error recovery reset, this field resets to an architecturally **UNKNOWN** value.

### Otherwise:

| Bits | Field |
| --- | --- |
| `[31:0]` | IMPLEMENTATION DEFINED |

#### IMPLEMENTATION DEFINED, bits [31:0]

**IMPLEMENTATION DEFINED**.

## Accessing ERRERICR1

If the implementation does not use the recommended layout for the ERRIRQCR registers then accesses to ERRERICR1 are **IMPLEMENTATION DEFINED**.

This section shows the offset of ERRERICR1 when FEAT_RASSA_4KB_GRP is implemented. If FEAT_RASSA_16KB_GRP or FEAT_RASSA_64KB_GRP is implemented, see RAS memory-mapped error record groups for the offset of ERRERICR1.

#### ERRERICR1 can be accessed through the memory-mapped interfaces

| Component | Offset | Instance |
| --- | --- | --- |
| RAS | `0xE98` | ERRERICR1 |

Accessible as follows:

- When FEAT_RASSA_IRQCR_MSI is implemented, (an access is Non-secure or an access is Realm), and ERRERICR2.NSMSI configures the physical address space for message-signaled interrupts as Secure, accesses to this register are **RO**.
- Otherwise, accesses to this register are **RW**.
