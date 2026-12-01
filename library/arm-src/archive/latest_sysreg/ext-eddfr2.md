# EDDFR2 — External Debug Feature Register 2

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-eddfr2.html)

Provides top-level information about the debug system in AArch64.

### Configuration

There are no configuration notes.

### Attributes

EDDFR2 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:28]` | RES0 |
| `[27:24]` | TRBE_EXC |
| `[23:20]` | SPE_nVM |
| `[19:16]` | SPE_EXC |
| `[15:8]` | RES0 |
| `[7:4]` | BWE |
| `[3:0]` | STEP |

#### Bits [63:28]

Reserved, **RES0**.

#### TRBE_EXC, bits [27:24]

This field either has the same value as [ID_AA64DFR2_EL1](AArch64-id_aa64dfr2_el1.md).TRBE_EXC or reads as zero.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### SPE_nVM, bits [23:20]

This field either has the same value as [ID_AA64DFR2_EL1](AArch64-id_aa64dfr2_el1.md).SPE_nVM or reads as zero.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### SPE_EXC, bits [19:16]

This field either has the same value as [ID_AA64DFR2_EL1](AArch64-id_aa64dfr2_el1.md).SPE_EXC or reads as zero.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Bits [15:8]

Reserved, **RES0**.

#### BWE, bits [7:4]

Breakpoints and watchpoint enhancements.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| BWE | Meaning |
| --- | --- |
| 0b0000 | This field does not indicate whether [DBGBCR\<n\>_EL1](AArch64-dbgbcrn_el1.md).MASK and address mismatch breakpoints are implemented. |
| 0b0001 | [DBGBCR\<n\>_EL1](AArch64-dbgbcrn_el1.md).MASK and address mismatch breakpoints are implemented. |
| 0b0010 | As `0b0001`, and address mismatch watchpoints are implemented. |

All other values are reserved.

FEAT_BWE implements the functionality identified by the value `0b0001`.

FEAT_BWE2 implements the functionality identified by the value `0b0010`.

From Armv9.5, the value `0b0001` is not permitted.

In an implementation that supports AArch64, this field has the same value as [ID_AA64DFR2_EL1](AArch64-id_aa64dfr2_el1.md).BWE.

Access to this field is **RO**.

#### STEP, bits [3:0]

This field either has the same value as [ID_AA64DFR2_EL1](AArch64-id_aa64dfr2_el1.md).STEP or reads as zero.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

## Accessing EDDFR2

#### EDDFR2 can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| Debug | `0xD50` | EDDFR2 |

Accessible as follows:

- When IsCorePowered(), !DoubleLockStatus(), and (!IsZero(EDDFR2()) or !OSLockStatus()), accesses to this register are **RO**.
- When FEAT_DoPD is implemented and !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **IMPDEF**.
