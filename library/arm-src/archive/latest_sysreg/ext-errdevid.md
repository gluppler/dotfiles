# ERRDEVID — Device Configuration Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-errdevid.html)

Provides discovery information for the component.

### Configuration

ERRDEVID is implemented only as part of a memory-mapped group of error records.

### Attributes

ERRDEVID is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:22]` | RES0 |
| `[21]` | PFG |
| `[20]` | RES0 |
| `[19:16]` | IRQCR |
| `[15:0]` | NUM |

#### Bits [31:22]

Reserved, **RES0**.

#### PFG, bit [21] when RAS System Architecture v2 is implemented

Common Fault Injection Mechanism. Describes whether any FEAT_RASSA_PFG registers are implemented in the same page as this register.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| PFG | Meaning |
| --- | --- |
| 0b0 | Any FEAT_RASSA_PFG registers are implemented in the same page as this register. |
| 0b1 | Any FEAT_RASSA_PFG registers are implemented in a separate fault injection group page. |

FEAT_RASSA_PFG_GRP implements the functionality identified by the value `0b1`

> The value of this field does not indicate that any FEAT_RASSA_PFG registers are implemented by the nodes in this error record group. Software must use [ERR\<n\>FR](ext-errnfr.md) to discover whether each node implements FEAT_RASSA_PFG registers.

Accessing this field has the following behavior:

- When ERRDEVID is part of a fault injection group, access to this field is **RAZ/WI**.
- Otherwise, access to this field is **RO**.

#### Otherwise

Reserved, RAZ.

#### Bit [20]

Reserved, **RES0**.

#### IRQCR, bits [19:16]

Interrupt configuration registers. Describes whether the interrupt configuration registers are implemented.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| IRQCR | Meaning |
| --- | --- |
| 0b0000 | It is **IMPLEMENTATION DEFINED** whether any interrupt configuration registers are implemented. |
| 0b0001 | An **IMPLEMENTATION DEFINED** form of interrupt configuration registers are implemented. |
| 0b0010 | The recommended layout form of interrupt configuration registers are implemented, for simple interrupts. |
| 0b0011 | The recommended layout form of interrupt configuration registers are implemented, for message-signaled interrupts. |
| 0b1111 | Interrupt configuration registers are not implemented. |

If this field reads as `0b0000`, then it is **IMPLEMENTATION DEFINED** whether FEAT_RASSA_IRQCR_SIMPLE, or FEAT_RASSA_IRQCR_MSI, or neither are implemented.

FEAT_RASSA_IRQCR implements the functionality identified by the values `0b0001`, `0b0010`, and `0b0011`.

FEAT_RASSA_IRQCR_SIMPLE implements the functionality identified by the value `0b0010`.

FEAT_RASSA_IRQCR_MSI implements the functionality identified by the value `0b0011`.

From FEAT_RASSAv2, the value `0b0000` is not permitted.

All other values are reserved.

Accessing this field has the following behavior:

- When ERRDEVID is part of a fault injection group, access to this field is **RAZ/WI**.
- Otherwise, access to this field is **RO**.

#### NUM, bits [15:0]

Highest numbered index of the error records in this group, plus one. Each implemented record is owned by a node. A node might own multiple records.

For more information, see Error record groups.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

## Accessing ERRDEVID

This section shows the offset of ERRDEVID when FEAT_RASSA_4KB_GRP is implemented. If FEAT_RASSA_16KB_GRP or FEAT_RASSA_64KB_GRP is implemented, see RAS memory-mapped error record groups for the offset of ERRDEVID.

#### ERRDEVID can be accessed through the memory-mapped interfaces

| Component | Offset | Instance |
| --- | --- | --- |
| RAS | `0xFC8` | ERRDEVID |

Accesses to this register are **RO**.
