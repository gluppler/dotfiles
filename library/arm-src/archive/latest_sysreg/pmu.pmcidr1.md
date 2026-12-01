# PMCIDR1 — Performance Monitors Component Identification Register 1

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/pmu.pmcidr1.html)

Provides information to identify a Performance Monitor component.

For more information, see 'About the Component Identification scheme'.

### Configuration

This register is present only when FEAT_PMUv3_EXT is implemented. Otherwise, direct accesses to PMCIDR1 are **RES0**.

If FEAT_DoPD is implemented, this register is in the Core power domain. If FEAT_DoPD is not implemented, this register is in the Debug power domain.

### Attributes

PMCIDR1 is a 32-bit register.

This register is part of the [PMU](pmu.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:8]` | RES0 |
| `[7:4]` | CLASS |
| `[3:0]` | PRMBL_1 |

#### Bits [31:8]

Reserved, **RES0**.

#### CLASS, bits [7:4] when FEAT_PMU_PIDR is implemented

Component class.

| CLASS | Meaning |
| --- | --- |
| 0b1001 | CoreSight component. |

Other values are defined by the CoreSight Architecture.

This field reads as `0x9`.

Access to this field is **RO**.

#### Otherwise

Reserved, RAZ.

#### PRMBL_1, bits [3:0] when FEAT_PMU_PIDR is implemented

Preamble.

Reads as `0b0000`.

Access to this field is **RO**.

#### Otherwise

Reserved, RAZ.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0xFF4` from PMU

- When FEAT_DoPD is implemented and !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
