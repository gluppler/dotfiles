# ERRPIDR0 — Peripheral Identification Register 0

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-errpidr0.html)

Provides discovery information about the component.

### Configuration

Implementation of this register is **OPTIONAL**.

ERRPIDR0 is implemented only as part of a memory-mapped group of error records.

### Attributes

ERRPIDR0 is a 32-bit register.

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
  - [ERRPIDR1](ext-errpidr1.md).PART_1 contains part number bits [11:8].
  - [ERRPIDR0](ext-errpidr0.md).PART_0 contains part number bits [7:0].
- For a component with a 16-bit part number:
  - [ERRPIDR1](ext-errpidr1.md).PART_1 contains part number bits [15:12].
  - [ERRPIDR0](ext-errpidr0.md).PART_0 contains part number bits [11:4].
  - [ERRPIDR2](ext-errpidr2.md).REVISION contains part number bits [3:0].

When a 12-bit part number is used, [ERRPIDR2](ext-errpidr2.md).REVISION indicates revision information.

The choice of using a 12-bit part number or 16-bit part number is specific to the designer of the component.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

## Accessing ERRPIDR0

This section shows the offset of ERRPIDR0 when FEAT_RASSA_4KB_GRP is implemented. If FEAT_RASSA_16KB_GRP or FEAT_RASSA_64KB_GRP is implemented, see RAS memory-mapped error record groups for the offset of ERRPIDR0.

#### ERRPIDR0 can be accessed through the memory-mapped interfaces

| Component | Offset | Instance |
| --- | --- | --- |
| RAS | `0xFE0` | ERRPIDR0 |

Accesses to this register are **RO**.
