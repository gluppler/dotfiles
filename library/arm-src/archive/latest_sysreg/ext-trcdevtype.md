# TRCDEVTYPE — Trace Device Type Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-trcdevtype.html)

Provides discovery information for the component. If the part number field is not recognized, a debugger can report the information that is provided by TRCDEVTYPE about the component instead.

For additional information, see the CoreSight Architecture Specification.

### Configuration

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCDEVTYPE are **RES0**.

### Attributes

TRCDEVTYPE is a 32-bit register.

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
| 0b0001 | When MAJOR == `0x3` (Trace source): Associated with a PE. |

This field reads as `0x1`.

Access to this field is **RO**.

#### MAJOR, bits [3:0]

Component major type.

| MAJOR | Meaning |
| --- | --- |
| 0b0011 | Trace source. |

Other values are defined by the CoreSight Architecture.

This field reads as `0x3`.

Access to this field is **RO**.

## Accessing TRCDEVTYPE

External debugger accesses to this register are unaffected by the OS Lock.

#### TRCDEVTYPE can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| ETE | `0xFCC` | TRCDEVTYPE |

Accessible as follows:

- When !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
