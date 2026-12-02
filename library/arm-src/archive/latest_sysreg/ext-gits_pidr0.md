# GITS_PIDR0 — ITS Peripheral Identification Register 0

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gits_pidr0.html)

Provides information to identify an external ITS component.

### Configuration

This register is present only when FEAT_GITS_PIDR is implemented. Otherwise, direct accesses to GITS_PIDR0 are **RES0**.

A copy of this register is provided for each ITS.

### Attributes

GITS_PIDR0 is a 32-bit register.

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
  - [GITS_PIDR1](ext-gits_pidr1.md).PART_1 contains part number bits [11:8].
  - [GITS_PIDR0](ext-gits_pidr0.md).PART_0 contains part number bits [7:0].
- For a component with a 16-bit part number:
  - [GITS_PIDR1](ext-gits_pidr1.md).PART_1 contains part number bits [15:12].
  - [GITS_PIDR0](ext-gits_pidr0.md).PART_0 contains part number bits [11:4].
  - [GITS_PIDR2](ext-gits_pidr2.md).REVISION contains part number bits [3:0].

When a 12-bit part number is used, [GITS_PIDR2](ext-gits_pidr2.md).REVISION indicates revision information.

The choice of using a 12-bit part number or 16-bit part number is specific to the designer of the component.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

## Accessing GITS_PIDR0

#### GITS_PIDR0 can be accessed through the memory-mapped interfaces

| Component | Offset | Instance |
| --- | --- | --- |
| GIC ITS control | `0xFFE0` | GITS_PIDR0 |

Accesses to this register are **RO**.
