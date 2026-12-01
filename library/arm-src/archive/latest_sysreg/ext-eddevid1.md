# EDDEVID1 — External Debug Device ID Register 1

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-eddevid1.html)

Provides extra information for external debuggers about features of the debug implementation.

### Configuration

When FEAT_DoPD is implemented, EDDEVID1 is in the Core power domain. Otherwise, EDDEVID1 is in the Debug power domain.

### Attributes

EDDEVID1 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:8]` | RES0 |
| `[7:4]` | HSR |
| `[3:0]` | PCSROffset |

#### Bits [31:8]

Reserved, **RES0**.

#### HSR, bits [7:4]

Indicates support for the External Debug Halt Status Register, [EDHSR](ext-edhsr.md).

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HSR | Meaning |
| --- | --- |
| 0b0000 | [EDHSR](ext-edhsr.md) not implemented, and the PE follows behaviors consistent with all of the [EDHSR](ext-edhsr.md) fields having a zero value. |
| 0b0001 | [EDHSR](ext-edhsr.md) implemented. |
| 0b0010 | As `0b0001`, but extends [EDHSR](ext-edhsr.md) to include the VNCR, CM, and WnR fields. |

All other values are reserved.

FEAT_EDHSR implements the functionality identified by the value `0b0001`.

FEAT_Debugv8p9 implements the functionality identified by the value `0b0010`.

When FEAT_Debugv8p2 is not implemented, the only permitted value is `0b0000`.

From Armv8.9, the values `0b0000` and `0b0001` are not permitted.

Access to this field is **RO**.

#### PCSROffset, bits [3:0]

Indicates the offset applied to PC samples returned by reads of [EDPCSR](ext-edpcsr.md).

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| PCSROffset | Meaning |
| --- | --- |
| 0b0000 | [EDPCSR](ext-edpcsr.md) not implemented. |
| 0b0010 | [EDPCSR](ext-edpcsr.md) implemented, and samples have no offset applied and do not sample the instruction set state in AArch32 state. |

When FEAT_PCSRv8p2 is implemented, the only permitted value is `0b0000`.

> FEAT_PCSRv8p2 implements the PC Sample-based Profiling Extension in the Performance Monitors register space, as indicated by the value of [PMDEVID](pmu.pmdevid.md).PCSample.

Access to this field is **RO**.

## Accessing EDDEVID1

#### EDDEVID1 can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| Debug | `0xFC4` | EDDEVID1 |

Accessible as follows:

- When FEAT_DoPD is implemented and !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
