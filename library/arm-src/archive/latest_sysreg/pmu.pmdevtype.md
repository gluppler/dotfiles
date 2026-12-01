# PMDEVTYPE — Performance Monitors Device Type register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/pmu.pmdevtype.html)

Indicates to a debugger that this component is part of a PE's performance monitor interface.

### Configuration

This register is present only when FEAT_PMUv3_EXT is implemented and FEAT_PMU_PIDR is implemented. Otherwise, direct accesses to PMDEVTYPE are **RES0**.

If FEAT_DoPD is implemented, this register is in the Core power domain. If FEAT_DoPD is not implemented, this register is in the Debug power domain.

### Attributes

PMDEVTYPE is a 32-bit register.

This register is part of the [PMU](pmu.md) block.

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

Major type.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| MAJOR | Meaning |
| --- | --- |
| 0b0000 | Unspecified. |
| 0b0110 | Performance monitor component. |

FEAT_PMUv3 implements the functionality described by the value `0b0110`.

Access to this field is **RO**.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0xFCC` from PMU

- When FEAT_DoPD is implemented and !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
