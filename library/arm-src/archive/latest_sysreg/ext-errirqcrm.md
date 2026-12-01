# ERRIRQCR<m>, n = 0 - 15 — Generic Error Interrupt Configuration Register <m>

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-errirqcrm.html)

The ERRIRQCR\<m\> registers are reserved for **IMPLEMENTATION DEFINED** interrupt configuration registers.

The architecture provides a recommended layout for the ERRIRQCR\<m\> registers. These registers are named:

- [ERRFHICR0](ext-errfhicr0.md), [ERRFHICR1](ext-errfhicr1.md), and [ERRFHICR2](ext-errfhicr2.md) for the fault handling interrupt controls.
- [ERRERICR0](ext-errericr0.md), [ERRERICR1](ext-errericr1.md), and [ERRERICR2](ext-errericr2.md) for the error recovery interrupt controls.
- [ERRCRICR0](ext-errcricr0.md), [ERRCRICR1](ext-errcricr1.md), and [ERRCRICR2](ext-errcricr2.md) for the critical error interrupt controls.
- [ERRIRQSR](ext-errirqsr.md) for the status register.

This section describes the generic, **IMPLEMENTATION DEFINED**, format.

### Configuration

This register is present only when FEAT_RASSA_IRQCR is implemented. Otherwise, direct accesses to ERRIRQCR\<m\> are **RES0**.

ERRIRQCR\<m\> is implemented only as part of a memory-mapped group of error records.

### Attributes

ERRIRQCR\<m\> is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:0]` | IMPLEMENTATION DEFINED |

#### IMPLEMENTATION DEFINED, bits [63:0]

**IMPLEMENTATION DEFINED** controls. The content of these registers is **IMPLEMENTATION DEFINED**.

## Accessing ERRIRQCR<m>

This section shows the offset of ERRIRQCR\<m\> when FEAT_RASSA_4KB_GRP is implemented. If FEAT_RASSA_16KB_GRP or FEAT_RASSA_64KB_GRP is implemented, see RAS memory-mapped error record groups for the offset of ERRIRQCR\<m\>.

#### ERRIRQCR<m> can be accessed through the memory-mapped interfaces

| Component | Offset | Instance |
| --- | --- | --- |
| RAS | `0xE80` + (8 * m) | ERRIRQCR\<m\> |

Accesses to this register are **RW**.
