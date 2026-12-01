# PMDEVARCH — Performance Monitors Device Architecture register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/pmu.pmdevarch.html)

Identifies the programmers' model architecture of the Performance Monitor component.

### Configuration

This register is present only when FEAT_PMUv3_EXT is implemented. Otherwise, direct accesses to PMDEVARCH are **RES0**.

If FEAT_DoPD is implemented, this register is in the Core power domain. If FEAT_DoPD is not implemented, this register is in the Debug power domain.

### Attributes

PMDEVARCH is a 32-bit register.

This register is part of the [PMU](pmu.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:21]` | ARCHITECT |
| `[20]` | PRESENT |
| `[19:16]` | REVISION |
| `[15:12]` | ARCHVER |
| `[11:0]` | ARCHPART |

#### ARCHITECT, bits [31:21]

Defines the architect of the component. For Performance Monitors, this is Arm Limited.

Bits [31:28] are the JEP106 continuation code, `0b0100`.

Bits [27:21] are the JEP106 identification code, `0b0111011`.

Reads as `0b01000111011`.

Access to this field is **RO**.

#### PRESENT, bit [20]

DEVARCH presence. Indicates that the PMDEVARCH register provides architecture information.

Reads as `0b1`.

Access to this field is **RO**.

#### REVISION, bits [19:16]

Defines the architecture revision. For architectures defined by Arm this is the minor revision.

For Performance Monitors, the revision defined by Armv8 is `0x0`.

All other values are reserved.

Reads as `0b0000`.

Access to this field is **RO**.

#### ARCHVER, bits [15:12] when UInt(PMU.PMDEVARCH.ARCHPART) == 0xA16 or UInt(PMU.PMDEVARCH.ARCHPART) == 0xA26

Architecture Version. Defines the architecture version of the component.

| ARCHVER | Meaning |
| --- | --- |
| 0b0010 | Performance Monitors Extension version 3, PMUv3. |

All other values are reserved.

PMDEVARCH.ARCHVER and PMDEVARCH.ARCHPART are also defined as a single field, PMDEVARCH.ARCHID, so that PMDEVARCH.ARCHVER is PMDEVARCH.ARCHID[15:12].

Access to this field is **RO**.

#### Otherwise

Architecture Version. Defines the architecture version of the component.

| ARCHVER | Meaning |
| --- | --- |
| 0b0000 | PC Sample-based Profiling version 2, FEAT_PCSRv8p2. |

All other values are reserved.

PMDEVARCH.ARCHVER and PMDEVARCH.ARCHPART are also defined as a single field, PMDEVARCH.ARCHID, so that PMDEVARCH.ARCHVER is PMDEVARCH.ARCHID[15:12].

#### ARCHPART, bits [11:0]

Architecture Part. Defines the architecture of the component.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| ARCHPART | Meaning |
| --- | --- |
| 0xA10 | PC Sample-based Profiling, including the 32-bit programmers' model extension. |
| 0xA16 | Armv8-A PE performance monitors, including the 32-bit programmers' model extension. |
| 0xA20 | PC Sample-based Profiling, including the 64-bit programmers' model extension. |
| 0xA26 | Armv8-A PE performance monitors, including the 64-bit programmers' model extension. |

FEAT_PMUv3_EXT32 implements the functionality described by the values `0xA10` and `0xA16`.

FEAT_PMUv3_EXT64 implements the functionality described by the values `0xA20` and `0xA26`.

The values `0xA10` and `0xA20` indicate that FEAT_PCSRv8p2 is implemented but the Performance Monitors Extension is not implemented.

PMDEVARCH.ARCHVER and PMDEVARCH.ARCHPART are also defined as a single field, PMDEVARCH.ARCHID, so that PMDEVARCH.ARCHPART is PMDEVARCH.ARCHID[11:0].

Access to this field is **RO**.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0xFBC` from PMU

- When FEAT_DoPD is implemented and !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
