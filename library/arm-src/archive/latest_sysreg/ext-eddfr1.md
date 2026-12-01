# EDDFR1 — External Debug Feature Register 1

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-eddfr1.html)

Provides top-level information about the debug system in AArch64.

### Configuration

There are no configuration notes.

### Attributes

EDDFR1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:56]` | ABL_CMPs |
| `[55:52]` | DPFZS |
| `[51:48]` | EBEP |
| `[47:44]` | ITE |
| `[43:40]` | ABLE |
| `[39:36]` | PMICNTR |
| `[35:32]` | SPMU |
| `[31:24]` | CTX_CMPs |
| `[23:16]` | WRPs |
| `[15:8]` | BRPs |
| `[7:0]` | SYSPMUID |

#### ABL_CMPs, bits [63:56] when FEAT_ABLE is implemented

Number of breakpoints that support address linking, minus 1.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| ABL_CMPs | Meaning |
| --- | --- |
| 0x00..0x3F | Number of breakpoints that support address linking minus 1. |

All other values are reserved.

The number of breakpoints that support address linking is never more than either the number of breakpoints or the number of watchpoints.

In an implementation that supports AArch64, this field has the same value as [ID_AA64DFR1_EL1](AArch64-id_aa64dfr1_el1.md).ABL_CMPs.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### DPFZS, bits [55:52]

This field either has the same value as [ID_AA64DFR1_EL1](AArch64-id_aa64dfr1_el1.md).DPFZS or reads as zero.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### EBEP, bits [51:48]

This field either has the same value as [ID_AA64DFR1_EL1](AArch64-id_aa64dfr1_el1.md).EBEP or reads as zero.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### ITE, bits [47:44]

This field either has the same value as [ID_AA64DFR1_EL1](AArch64-id_aa64dfr1_el1.md).ITE or reads as zero.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### ABLE, bits [43:40]

Address Breakpoint Linking Extension.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| ABLE | Meaning |
| --- | --- |
| 0b0000 | Address Breakpoint Linking Extension not implemented. |
| 0b0001 | Address Breakpoint Linking Extension implemented. |

All other values are reserved.

FEAT_ABLE implements the functionality identified by the value `0b0001`.

In an implementation that supports AArch64, this field has the same value as [ID_AA64DFR1_EL1](AArch64-id_aa64dfr1_el1.md).ABLE.

Access to this field is **RO**.

#### PMICNTR, bits [39:36]

This field either has the same value as [ID_AA64DFR1_EL1](AArch64-id_aa64dfr1_el1.md).PMICNTR or reads as zero.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### SPMU, bits [35:32]

This field either has the same value as [ID_AA64DFR1_EL1](AArch64-id_aa64dfr1_el1.md).SPMU or reads as zero.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### CTX_CMPs, bits [31:24]

Context-aware breakpoints.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| CTX_CMPs | Meaning |
| --- | --- |
| 0x00 | [EDDFR](ext-eddfr.md).CTX_CMPs is the number of context-aware breakpoints, minus 1. |
| 0x01..0x3F | Number of context-aware breakpoints minus 1. |

All other values are reserved.

The value of this field is never greater than EDDFR1.BRPs.

In an implementation that supports AArch64, this field has the same value as [ID_AA64DFR1_EL1](AArch64-id_aa64dfr1_el1.md).CTX_CMPs.

Access to this field is **RO**.

#### WRPs, bits [23:16]

Watchpoints.

| WRPs | Meaning |
| --- | --- |
| 0x00 | [EDDFR](ext-eddfr.md).WRPs is the number of watchpoints, minus 1. |
| 0x01..0x3F | Number of watchpoints minus 1. |

All other values are reserved.

In an implementation that supports AArch64, this field has the same value as [ID_AA64DFR1_EL1](AArch64-id_aa64dfr1_el1.md).WRPs.

#### BRPs, bits [15:8]

Breakpoints.

| BRPs | Meaning |
| --- | --- |
| 0x00 | [EDDFR](ext-eddfr.md).BRPs is the number of breakpoints, minus 1. |
| 0x01..0x3F | Number of breakpoints minus 1. |

All other values are reserved.

In an implementation that supports AArch64, this field has the same value as [ID_AA64DFR1_EL1](AArch64-id_aa64dfr1_el1.md).BRPs.

#### SYSPMUID, bits [7:0]

This field either has the same value as [ID_AA64DFR1_EL1](AArch64-id_aa64dfr1_el1.md).SYSPMUID or reads as zero.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

## Accessing EDDFR1

#### EDDFR1 can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| Debug | `0xD48` | EDDFR1 |

Accessible as follows:

- When IsCorePowered(), !DoubleLockStatus(), and (!IsZero(EDDFR1()) or !OSLockStatus()), accesses to this register are **RO**.
- When FEAT_DoPD is implemented and !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **IMPDEF**.
