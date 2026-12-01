# TRCCIDR1 — Trace Component Identification Register 1

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-trccidr1.html)

Provides discovery information about the component.

For additional information, see the CoreSight Architecture Specification.

### Configuration

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCCIDR1 are **RES0**.

### Attributes

TRCCIDR1 is a 32-bit register.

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

## Accessing TRCCIDR1

External debugger accesses to this register are unaffected by the OS Lock.

#### TRCCIDR1 can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| ETE | `0xFF4` | TRCCIDR1 |

Accessible as follows:

- When !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
