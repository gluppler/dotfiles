# CTIPIDR0 — CTI Peripheral Identification Register 0

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-ctipidr0.html)

Provides information to identify a CTI component.

For more information, see 'About the Peripheral identification scheme'.

### Configuration

CTIPIDR0 is in the Debug power domain.

This register is present only when FEAT_CTI_PIDR is implemented. Otherwise, direct accesses to CTIPIDR0 are **RES0**.

### Attributes

CTIPIDR0 is a 32-bit register.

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
  - [CTIPIDR1](ext-ctipidr1.md).PART_1 contains part number bits [11:8].
  - [CTIPIDR0](ext-ctipidr0.md).PART_0 contains part number bits [7:0].
- For a component with a 16-bit part number:
  - [CTIPIDR1](ext-ctipidr1.md).PART_1 contains part number bits [15:12].
  - [CTIPIDR0](ext-ctipidr0.md).PART_0 contains part number bits [11:4].
  - [CTIPIDR2](ext-ctipidr2.md).REVISION contains part number bits [3:0].

When a 12-bit part number is used, [CTIPIDR2](ext-ctipidr2.md).REVISION indicates revision information.

The choice of using a 12-bit part number or 16-bit part number is specific to the designer of the component.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

## Accessing CTIPIDR0

#### CTIPIDR0 can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| CTI | `0xFE0` | CTIPIDR0 |

Accesses to this register are **RO**.
