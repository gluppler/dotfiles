# PMPIDR0 — Performance Monitors Peripheral Identification Register 0

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/pmu.pmpidr0.html)

Provides information to identify a Performance Monitor component.

For more information, see 'About the Peripheral identification scheme'.

### Configuration

This register is present only when FEAT_PMUv3_EXT is implemented and FEAT_PMU_PIDR is implemented. Otherwise, direct accesses to PMPIDR0 are **RES0**.

If FEAT_DoPD is implemented, this register is in the Core power domain. If FEAT_DoPD is not implemented, this register is in the Debug power domain.

### Attributes

PMPIDR0 is a 32-bit register.

This register is part of the [PMU](pmu.md) block.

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
  - [PMPIDR1](pmu.pmpidr1.md).PART_1 contains part number bits [11:8].
  - [PMPIDR0](pmu.pmpidr0.md).PART_0 contains part number bits [7:0].
- For a component with a 16-bit part number:
  - [PMPIDR1](pmu.pmpidr1.md).PART_1 contains part number bits [15:12].
  - [PMPIDR0](pmu.pmpidr0.md).PART_0 contains part number bits [11:4].
  - [PMPIDR2](pmu.pmpidr2.md).REVISION contains part number bits [3:0].

When a 12-bit part number is used, [PMPIDR2](pmu.pmpidr2.md).REVISION indicates revision information.

The choice of using a 12-bit part number or 16-bit part number is specific to the designer of the component.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0xFE0` from PMU

- When FEAT_DoPD is implemented and !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
