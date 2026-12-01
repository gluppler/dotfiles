# TRBPIDR0 — Peripheral Identification Register 0

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-trbpidr0.html)

Provides discovery information about the component.

For additional information, see the CoreSight Architecture Specification.

### Configuration

TRBPIDR0 is in the Core power domain.

This register is present only when FEAT_TRBE_EXT is implemented. Otherwise, direct accesses to TRBPIDR0 are **RES0**.

### Attributes

TRBPIDR0 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:8]` | RES0 |
| `[7:0]` | PART_0 |

#### Bits [31:8]

Reserved, **RES0**.

#### PART_0, bits [7:0]

Part number, which is selected by the designer of the component and stored as follows:

- For a component with a 12-bit part number:
  - [TRBPIDR1](ext-trbpidr1.md).PART_1 contains part number bits [11:8].
  - [TRBPIDR0](ext-trbpidr0.md).PART_0 contains part number bits [7:0].
- For a component with a 16-bit part number:
  - [TRBPIDR1](ext-trbpidr1.md).PART_1 contains part number bits [15:12].
  - [TRBPIDR0](ext-trbpidr0.md).PART_0 contains part number bits [11:4].
  - [TRBPIDR2](ext-trbpidr2.md).REVISION contains part number bits [3:0].

When a 12-bit part number is used, [TRBPIDR2](ext-trbpidr2.md).REVISION indicates revision information.

The choice of using a 12-bit part number or 16-bit part number is specific to the designer of the component.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

## Accessing TRBPIDR0

#### TRBPIDR0 can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| TRBE | `0xFE0` | TRBPIDR0 |

Accessible as follows:

- When DoubleLockStatus() or !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
