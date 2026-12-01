# GICD_PIDR0 — Distributor Peripheral Identification Register 0

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicd_pidr0.html)

Provides information to identify an external Distributor component.

### Configuration

This register is present only when FEAT_GICD_PIDR is implemented. Otherwise, direct accesses to GICD_PIDR0 are **RES0**.

A copy of this register is provided for each Distributor.

### Attributes

GICD_PIDR0 is a 32-bit register.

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
  - [GICD_PIDR1](ext-gicd_pidr1.md).PART_1 contains part number bits [11:8].
  - [GICD_PIDR0](ext-gicd_pidr0.md).PART_0 contains part number bits [7:0].
- For a component with a 16-bit part number:
  - [GICD_PIDR1](ext-gicd_pidr1.md).PART_1 contains part number bits [15:12].
  - [GICD_PIDR0](ext-gicd_pidr0.md).PART_0 contains part number bits [11:4].
  - [GICD_PIDR2](ext-gicd_pidr2.md).REVISION contains part number bits [3:0].

When a 12-bit part number is used, [GICD_PIDR2](ext-gicd_pidr2.md).REVISION indicates revision information.

The choice of using a 12-bit part number or 16-bit part number is specific to the designer of the component.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

## Accessing GICD_PIDR0

#### GICD_PIDR0 can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| GIC Distributor | Dist_base | `0xFFE0` | GICD_PIDR0 |

Accesses to this register are **RO**.
