# EDDEVTYPE — External Debug Device Type register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-eddevtype.html)

Indicates to a debugger that this component is part of a PE's debug logic.

### Configuration

When FEAT_DoPD is implemented, EDDEVTYPE is in the Core power domain. Otherwise, EDDEVTYPE is in the Debug power domain.

### Attributes

EDDEVTYPE is a 32-bit register.

## Field descriptions

### When FEAT_ED_PIDR is implemented:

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

Major type. Indicates this is a debug logic component.

Reads as `0b0101`.

Access to this field is **RO**.

### Otherwise:

| Bits | Field |
| --- | --- |
| `[31:0]` | RES0 |

#### Bits [31:0]

Reserved, **RES0**.

## Accessing EDDEVTYPE

#### EDDEVTYPE can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| Debug | `0xFCC` | EDDEVTYPE |

Accessible as follows:

- When FEAT_DoPD is implemented and !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
