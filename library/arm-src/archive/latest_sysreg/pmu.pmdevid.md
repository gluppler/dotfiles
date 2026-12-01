# PMDEVID — Performance Monitors Device ID register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/pmu.pmdevid.html)

Provides information about features of the Performance Monitors implementation.

### Configuration

This register is present only when (Armv8.2 or FEAT_PCSRv8p2 is implemented) and FEAT_PMUv3_EXT is implemented. Otherwise, direct accesses to PMDEVID are **RES0**.

If FEAT_DoPD is implemented, this register is in the Core power domain. If FEAT_DoPD is not implemented, this register is in the Debug power domain.

### Attributes

PMDEVID is a 32-bit register.

This register is part of the [PMU](pmu.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:12]` | RES0 |
| `[11:8]` | EXTPMN |
| `[7:4]` | PMSS |
| `[3:0]` | PCSample |

#### Bits [31:12]

Reserved, **RES0**.

#### EXTPMN, bits [11:8]

Reserving PMU event counters for external agents.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| EXTPMN | Meaning |
| --- | --- |
| 0b0000 | PMUv3 Extension for reserving PMU event counters for external agents not implemented. |
| 0b0001 | PMUv3 Extension for reserving PMU event counters for external agents implemented. |

All other values are reserved.

FEAT_PMUv3_EXTPMN implements the functionality identified by the value `0b0001`.

Access to this field is **RO**.

#### PMSS, bits [7:4]

PMU Snapshot extension.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| PMSS | Meaning |
| --- | --- |
| 0b0000 | PMU snapshot extension not implemented. |
| 0b0001 | PMU snapshot extension implemented. |

All other values are reserved.

FEAT_PMUv3_SS implements the functionality identified by the value `0b0001`.

Access to this field is **RO**.

#### PCSample, bits [3:0]

Indicates the level of PC Sample-based Profiling support using Performance Monitors registers.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| PCSample | Meaning |
| --- | --- |
| 0b0000 | PC Sample-based Profiling Extension is not implemented in the Performance Monitors register space. |
| 0b0001 | PC Sample-based Profiling Extension is implemented in the Performance Monitors register space. |
| 0b0010 | As `0b0001`, and adds support for [PMPCSCTL](pmu.pmpcsctl.md). |

All other values are reserved.

FEAT_PCSRv8p2 implements the functionality identified by the value `0b0001`.

FEAT_PCSRv8p9 implements the functionality identified by the value `0b0010`.

If FEAT_PCSRv8p2 is not implemented, then the only permitted value is `0b0000`.

From Armv8.2, when FEAT_PCSRv8p2 is implemented, the value `0b0000` is not permitted.

From Armv8.9, when FEAT_PCSRv8p9 is implemented, the value `0b0001` is not permitted.

Access to this field is **RO**.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0xFC8` from PMU

- When FEAT_DoPD is implemented and !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
