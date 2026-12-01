# ERRERICR0 — Error Recovery Interrupt Configuration Register 0

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-errericr0.html)

Error Recovery Interrupt configuration register.

### Configuration

This register is present only when FEAT_RASSA_IRQCR is implemented and (FEAT_RASSA_ERI is implemented or (FEAT_RASSA_IRQCR_SIMPLE is not implemented and FEAT_RASSA_IRQCR_MSI is not implemented)). Otherwise, direct accesses to ERRERICR0 are **RES0**.

ERRERICR0 is implemented only as part of a memory-mapped group of error records.

### Attributes

ERRERICR0 is a 64-bit register.

## Field descriptions

### When FEAT_RASSA_IRQCR_SIMPLE is implemented:

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:0]` | RES0 |

#### Bits [63:0]

Reserved, **RES0**.

### When FEAT_RASSA_IRQCR_MSI is implemented:

| Bits | Field |
| --- | --- |
| `[63:56]` | RES0 |
| `[55:2]` | ADDR |
| `[1:0]` | RES0 |

#### Bits [63:56]

Reserved, **RES0**.

#### ADDR, bits [55:2]

Message Signaled Interrupt address. (ERRERICR0.ADDR << 2) is the address that the component writes to when signaling the Error Recovery Interrupt. Bits [1:0] of the address are always zero.

The physical address size supported by the component is **IMPLEMENTATION DEFINED**. Unimplemented high-order physical address bits are **RES0**.

The reset behavior of this field is:

- On an Error recovery reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [1:0]

Reserved, **RES0**.

### Otherwise:

| Bits | Field |
| --- | --- |
| `[63:0]` | IMPLEMENTATION DEFINED |

#### IMPLEMENTATION DEFINED, bits [63:0]

**IMPLEMENTATION DEFINED**.

## Accessing ERRERICR0

If the implementation does not use the recommended layout for the ERRIRQCR registers then accesses to ERRERICR0 are **IMPLEMENTATION DEFINED**.

This section shows the offset of ERRERICR0 when FEAT_RASSA_4KB_GRP is implemented. If FEAT_RASSA_16KB_GRP or FEAT_RASSA_64KB_GRP is implemented, see RAS memory-mapped error record groups for the offset of ERRERICR0.

#### ERRERICR0 can be accessed through the memory-mapped interfaces

| Component | Offset | Instance |
| --- | --- | --- |
| RAS | `0xE90` | ERRERICR0 |

Accessible as follows:

- When FEAT_RASSA_IRQCR_MSI is implemented, (an access is Non-secure or an access is Realm), and ERRERICR2.NSMSI configures the physical address space for message-signaled interrupts as Secure, accesses to this register are **RO**.
- Otherwise, accesses to this register are **RW**.
