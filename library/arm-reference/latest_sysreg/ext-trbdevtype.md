# TRBDEVTYPE — Device Type Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-trbdevtype.html)

Provides discovery information for the component. If the part number field is not recognized, a debugger can report the information that is provided by TRBDEVTYPE about the component instead.

For additional information, see the CoreSight Architecture Specification.

### Configuration

TRBDEVTYPE is in the Core power domain.

This register is present only when FEAT_TRBE_EXT is implemented. Otherwise, direct accesses to TRBDEVTYPE are **RES0**.

### Attributes

TRBDEVTYPE is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:8]` | RES0 |
| `[7:4]` | SUB |
| `[3:0]` | MAJOR |

#### Bits [31:8]

Reserved, **RES0**.

#### SUB, bits [7:4]

Component sub-type.

| SUB | Meaning |
| --- | --- |
| 0b0010 | When MAJOR == `0x1` (Trace sink), Trace buffer or router. |

This field reads as `0x2`.

Access to this field is **RO**.

#### MAJOR, bits [3:0]

Component major type.

| MAJOR | Meaning |
| --- | --- |
| 0b0001 | Trace sink. |

This field reads as `0x1`.

Access to this field is **RO**.

## Accessing TRBDEVTYPE

#### TRBDEVTYPE can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| TRBE | `0xFCC` | TRBDEVTYPE |

Accessible as follows:

- When DoubleLockStatus() or !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
