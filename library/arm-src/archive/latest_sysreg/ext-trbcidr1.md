# TRBCIDR1 — Component Identification Register 1

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-trbcidr1.html)

Provides discovery information about the component.

For additional information, see the CoreSight Architecture Specification.

### Configuration

TRBCIDR1 is in the Core power domain.

This register is present only when FEAT_TRBE_EXT is implemented. Otherwise, direct accesses to TRBCIDR1 are **RES0**.

### Attributes

TRBCIDR1 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:8]` | RES0 |
| `[7:4]` | CLASS |
| `[3:0]` | PRMBL_1 |

#### Bits [31:8]

Reserved, **RES0**.

#### CLASS, bits [7:4]

Component class.

| CLASS | Meaning |
| --- | --- |
| 0b1001 | CoreSight component. |

Other values are defined by the CoreSight Architecture.

This field reads as `0x9`.

Access to this field is **RO**.

#### PRMBL_1, bits [3:0]

Preamble.

Reads as `0b0000`.

Access to this field is **RO**.

## Accessing TRBCIDR1

#### TRBCIDR1 can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| TRBE | `0xFF4` | TRBCIDR1 |

Accessible as follows:

- When DoubleLockStatus() or !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
