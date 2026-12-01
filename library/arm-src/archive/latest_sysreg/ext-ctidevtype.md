# CTIDEVTYPE — CTI Device Type register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-ctidevtype.html)

Indicates to a debugger that this component is part of a PE's cross-trigger interface.

### Configuration

CTIDEVTYPE is in the Debug power domain.

This register is present only when FEAT_CTI_PIDR is implemented. Otherwise, direct accesses to CTIDEVTYPE are **RES0**.

### Attributes

CTIDEVTYPE is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:8]` | RES0 |
| `[7:4]` | SUB |
| `[3:0]` | MAJOR |

#### Bits [31:8]

Reserved, **RES0**.

#### SUB, bits [7:4]

Subtype. Indicates this is a component within a PE.

Reads as `0b0001`.

Access to this field is **RO**.

#### MAJOR, bits [3:0]

Major type. Indicates this is a cross-trigger component.

Reads as `0b0100`.

Access to this field is **RO**.

## Accessing CTIDEVTYPE

#### CTIDEVTYPE can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| CTI | `0xFCC` | CTIDEVTYPE |

Accesses to this register are **RO**.
