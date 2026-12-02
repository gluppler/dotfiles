# EDDFR — External Debug Feature Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-eddfr.html)

Provides top-level information about the debug system.

> Debuggers must use [EDDEVARCH](ext-eddevarch.md) to determine the Debug architecture version.

For general information about the interpretation of the ID registers, see 'Principles of the ID scheme for fields in ID registers'.

### Configuration

There are no configuration notes.

### Attributes

EDDFR is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:60]` | UNKNOWN |
| `[59:56]` | ExtTrcBuff |
| `[55:48]` | UNKNOWN |
| `[47:44]` | TraceBuffer |
| `[43:40]` | TraceFilt |
| `[39:32]` | UNKNOWN |
| `[31:28]` | CTX_CMPs |
| `[27:24]` | RES0 |
| `[23:20]` | WRPs |
| `[19:16]` | PMSS |
| `[15:12]` | BRPs |
| `[11:8]` | PMUVer |
| `[7:4]` | TraceVer |
| `[3:0]` | UNKNOWN |

#### Bits [63:60]

Reserved, **UNKNOWN**.

#### ExtTrcBuff, bits [59:56]

Trace Buffer External Mode Extension.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| ExtTrcBuff | Meaning |
| --- | --- |
| 0b0000 | Trace Buffer Extension not implemented or Trace Buffer External Mode not implemented. |
| 0b0001 | Trace Buffer Extension implemented and Trace Buffer External Mode implemented. |

All other values are reserved.

If FEAT_TRBE is not implemented, the only permitted value is `0b0000`.

FEAT_TRBE_EXT implements the functionality identified by the value `0b0001`.

In an implementation that supports AArch64, this field has the same value as [ID_AA64DFR0_EL1](AArch64-id_aa64dfr0_el1.md).ExtTrcBuff.

Access to this field is **RO**.

#### Bits [55:48]

Reserved, **UNKNOWN**.

#### TraceBuffer, bits [47:44] when FEAT_TRBE_EXT is implemented

Trace Buffer Extension.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| TraceBuffer | Meaning |
| --- | --- |
| 0b0000 | Trace Buffer Extension not implemented. |
| 0b0001 | Trace Buffer Extension implemented. |
| 0b0010 | As `0b0001`, and adds:<br>• If EL2 and FEAT_FGT are implemented, a fine-grained trap on the `TSB CSYNC` instruction.<br>• If EL2 is implemented, an EL2 control to override [TRBLIMITR_EL1](AArch64-trblimitr_el1.md).nVM.<br>• The TRBE Profiling exception extension, FEAT_TRBE_EXC. |

All other values are reserved.

FEAT_TRBE implements the functionality identified by the value `0b0001`.

FEAT_TRBEv1p1 implements the functionality identified by the value `0b0010`.

In any Armv9 implementation, if FEAT_ETE is implemented, the value `0b0000` is not permitted.

From Armv9.6, if FEAT_TRBE is implemented, the value `0b0001` is not permitted.

Access to this field is **RO**.

#### Otherwise

Reserved, **UNKNOWN**.

#### TraceFilt, bits [43:40]

Armv8.4 Self-hosted Trace Extension version.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| TraceFilt | Meaning |
| --- | --- |
| 0b0000 | Armv8.4 Self-hosted Trace Extension not implemented. |
| 0b0001 | Armv8.4 Self-hosted Trace Extension implemented. |

All other values are reserved.

FEAT_TRF implements the functionality identified by the value `0b0001`.

From Armv8.4, if FEAT_ETMv4 is implemented, the value `0b0000` is not permitted.

If FEAT_ETE is implemented, the value `0b0000` is not permitted.

Access to this field is **RO**.

#### Bits [39:32]

Reserved, **UNKNOWN**.

#### CTX_CMPs, bits [31:28]

Number of context-aware breakpoints, minus 1.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| CTX_CMPs | Meaning |
| --- | --- |
| 0b0000..0b1111 | The number of context-aware breakpoints, minus 1. |

The value of this field is never greater than EDDFR.BRPs.

In an implementation that supports AArch64, this field has the same value as [ID_AA64DFR0_EL1](AArch64-id_aa64dfr0_el1.md).CTX_CMPs.

If FEAT_Debugv8p9 is implemented and 16 or more context-aware breakpoints are implemented, then this field reads as `0b1111` and [EDDFR1](ext-eddfr1.md).CTX_CMPs indicates the number of context-aware breakpoints.

> If AArch32 is supported at EL1, then the PE does not implement more than 16 breakpoints.

Access to this field is **RO**.

#### Bits [27:24]

Reserved, **RES0**.

#### WRPs, bits [23:20]

Number of watchpoints, minus 1.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| WRPs | Meaning |
| --- | --- |
| 0b0001..0b1111 | The number of watchpoints, minus 1. |

In an implementation that supports AArch64, this field has the same value as [ID_AA64DFR0_EL1](AArch64-id_aa64dfr0_el1.md).WRPs.

If FEAT_Debugv8p9 is implemented and 16 or more watchpoints are implemented, then this field reads as `0b1111` and [EDDFR1](ext-eddfr1.md).WRPs indicates the number of watchpoints.

> If AArch32 is supported at EL1, then the PE does not implement more than 16 watchpoints.

The value `0b0000` is reserved.

Access to this field is **RO**.

#### PMSS, bits [19:16]

This field either has the same value as [ID_AA64DFR0_EL1](AArch64-id_aa64dfr0_el1.md).PMSS or reads as zero.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### BRPs, bits [15:12]

Number of breakpoints, minus 1.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| BRPs | Meaning |
| --- | --- |
| 0b0001..0b1111 | The number of breakpoints, minus 1. |

In an implementation that supports AArch64, this field has the same value as [ID_AA64DFR0_EL1](AArch64-id_aa64dfr0_el1.md).BRPs.

If FEAT_Debugv8p9 is implemented and 16 or more breakpoints are implemented, then this field reads as `0b1111` and [EDDFR1](ext-eddfr1.md).BRPs indicates the number of breakpoints.

> If AArch32 is supported at EL1, then the PE does not implement more than 16 breakpoints.

The value `0b0000` is reserved.

Access to this field is **RO**.

#### PMUVer, bits [11:8]

Performance Monitors Extension version.

This field does not follow the standard ID scheme, but uses the alternative ID scheme described in 'Alternative ID scheme used for the Performance Monitors Extension version'

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| PMUVer | Meaning |
| --- | --- |
| 0b0000 | Performance Monitors Extension not implemented. |
| 0b0001 | Performance Monitors Extension, PMUv3 implemented. |
| 0b0100 | PMUv3 for Armv8.1. As `0b0001`, and adds support for:<br>• Extended 16-bit [PMEVTYPER\<n\>_EL0](pmu.pmevtypern_el0.md).evtCount field.<br>• If EL2 is implemented, the [MDCR_EL2](AArch64-mdcr_el2.md).HPMD control. |
| 0b0101 | PMUv3 for Armv8.4. As `0b0100`, and adds support for the [PMMIR_EL1](AArch64-pmmir_el1.md) register. |
| 0b0110 | PMUv3 for Armv8.5. As `0b0101`, and adds support for:<br>• 64-bit event counters.<br>• If EL2 is implemented, the [MDCR_EL2](AArch64-mdcr_el2.md).HCCD control.<br>• If EL3 is implemented, the [MDCR_EL3](AArch64-mdcr_el3.md).SCCD control. |
| 0b0111 | PMUv3 for Armv8.7. As `0b0110`, and adds support for:<br>• The [PMCR_EL0](pmu.pmcr_el0.md).FZO and, if EL2 is implemented, [MDCR_EL2](AArch64-mdcr_el2.md).HPMFZO controls.<br>• If EL3 is implemented, the [MDCR_EL3](AArch64-mdcr_el3.md).{MPMX,MCCD} controls. |
| 0b1000 | PMUv3 for Armv8.8. As `0b0111`, and:<br>• Extends the Common event number space to include `0x0040` to `0x00BF` and `0x4040` to `0x40BF`.<br>• Removes the **CONSTRAINED UNPREDICTABLE** behaviors if a reserved or unimplemented PMU event number is selected. |
| 0b1001 | PMUv3 for Armv8.9. As `0b1000`, and:<br>• Updates the definitions of existing PMU events.<br>• Adds support for the [PMUSERENR_EL0](AArch64-pmuserenr_el0.md).UEN control and the PMUACR_EL1 register.<br>• Adds support for the [EDECR](ext-edecr.md).PME control. |
| 0b1111 | **IMPLEMENTATION DEFINED** form of performance monitors supported, PMUv3 not supported. Arm does not recommend this value for new implementations. |

All other values are reserved.

FEAT_PMUv3 implements the functionality identified by the value `0b0001`.

FEAT_PMUv3p1 implements the functionality identified by the value `0b0100`.

FEAT_PMUv3p4 implements the functionality identified by the value `0b0101`.

FEAT_PMUv3p5 implements the functionality identified by the value `0b0110`.

FEAT_PMUv3p7 implements the functionality identified by the value `0b0111`.

FEAT_PMUv3p8 implements the functionality identified by the value `0b1000`.

FEAT_PMUv3p9 implements the functionality identified by the value `0b1001`.

From Armv8.1, if FEAT_PMUv3 is implemented, the value `0b0001` is not permitted.

From Armv8.4, if FEAT_PMUv3 is implemented, the value `0b0100` is not permitted.

From Armv8.5, if FEAT_PMUv3 is implemented, the value `0b0101` is not permitted.

From Armv8.7, if FEAT_PMUv3 is implemented, the value `0b0110` is not permitted.

From Armv8.8, if FEAT_PMUv3 is implemented, the value `0b0111` is not permitted.

From Armv8.9, if FEAT_PMUv3 is implemented, the value `0b1000` is not permitted.

In an implementation that supports AArch64, this field has the same value as [ID_AA64DFR0_EL1](AArch64-id_aa64dfr0_el1.md).PMUVer.

Access to this field is **RO**.

#### TraceVer, bits [7:4]

Trace support. Indicates whether System register interface to a trace unit is implemented.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| TraceVer | Meaning |
| --- | --- |
| 0b0000 | Trace unit System registers not implemented. |
| 0b0001 | Trace unit System registers implemented. |

All other values are reserved.

A value of `0b0000` only indicates that no System register interface to a trace unit is implemented. A trace unit might nevertheless be implemented without a System register interface.

In an implementation that supports AArch64, this field returns the value of [ID_AA64DFR0_EL1](AArch64-id_aa64dfr0_el1.md).TraceVer.

Access to this field is **RO**.

#### Bits [3:0]

Reserved, **UNKNOWN**.

## Accessing EDDFR

#### EDDFR can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| Debug | `0xD28` | EDDFR |

Accessible as follows:

- When IsCorePowered() and !DoubleLockStatus(), accesses to this register are **RO**.
- When FEAT_DoPD is implemented and !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **IMPDEF**.
