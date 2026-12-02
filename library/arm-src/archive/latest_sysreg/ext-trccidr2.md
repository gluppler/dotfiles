# TRCCIDR2 — Trace Component Identification Register 2

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-trccidr2.html)

Provides discovery information about the component.

For additional information, see the CoreSight Architecture Specification.

### Configuration

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCCIDR2 are **RES0**.

### Attributes

TRCCIDR2 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:8]` | RES0 |
| `[7:0]` | PRMBL_2 |

#### Bits [31:8]

Reserved, **RES0**.

#### PRMBL_2, bits [7:0]

Preamble.

Reads as `0x05`.

Access to this field is **RO**.

## Accessing TRCCIDR2

External debugger accesses to this register are unaffected by the OS Lock.

#### TRCCIDR2 can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| ETE | `0xFF8` | TRCCIDR2 |

Accessible as follows:

- When !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
