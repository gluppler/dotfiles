# TRBDEVID1 — Device Configuration Register 1

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-trbdevid1.html)

Provides discovery information for the component.

For additional information, see the CoreSight Architecture Specification.

### Configuration

TRBDEVID1 is in the Core power domain.

This register is present only when FEAT_TRBE_EXT is implemented. Otherwise, direct accesses to TRBDEVID1 are **RES0**.

### Attributes

TRBDEVID1 is a 32-bit register.

## Field descriptions

### MPAMv2 variant when FEAT_MPAMv2 is implemented:

| Bits | Field |
| --- | --- |
| `[31:16]` | PMG_MAX |
| `[15:0]` | PARTID_MAX |

#### PMG_MAX, bits [31:16] (MPAMv2 variant) when FEAT_TRBE_MPAM is implemented

Largest permitted PMG value. The [TRBMPAM_EL1](ext-trbmpam_el1.md).PMG field must implement at least enough bits to represent TRBDEVID1.PMG_MAX.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### PARTID_MAX, bits [15:0] when FEAT_TRBE_MPAM is implemented

Largest permitted PARTID value. The [TRBMPAM_EL1](ext-trbmpam_el1.md).PARTID field must implement at least enough bits to represent TRBDEVID1.PARTID_MAX.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

### MPAMv0or1px variant otherwise:

| Bits | Field |
| --- | --- |
| `[31:24]` | RES0 |
| `[23:16]` | PMG_MAX |
| `[15:0]` | PARTID_MAX |

#### Bits [31:24]

Reserved, **RES0**.

#### PMG_MAX, bits [23:16] (MPAMv0or1px variant) when FEAT_TRBE_MPAM is implemented

Largest permitted PMG value. The [TRBMPAM_EL1](ext-trbmpam_el1.md).PMG field must implement at least enough bits to represent TRBDEVID1.PMG_MAX.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### PARTID_MAX, bits [15:0] when FEAT_TRBE_MPAM is implemented

Largest permitted PARTID value. The [TRBMPAM_EL1](ext-trbmpam_el1.md).PARTID field must implement at least enough bits to represent TRBDEVID1.PARTID_MAX.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

## Accessing TRBDEVID1

#### TRBDEVID1 can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| TRBE | `0xFC4` | TRBDEVID1 |

Accessible as follows:

- When DoubleLockStatus() or !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
