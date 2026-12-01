# CTIDEVID — CTI Device ID register 0

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-ctidevid.html)

Describes the CTI component to the debugger.

### Configuration

CTIDEVID is in the Debug power domain.

### Attributes

CTIDEVID is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:26]` | RES0 |
| `[25:24]` | INOUT |
| `[23:22]` | RES0 |
| `[21:16]` | NUMCHAN |
| `[15:14]` | RES0 |
| `[13:8]` | NUMTRIG |
| `[7:5]` | RES0 |
| `[4:0]` | EXTMUXNUM |

#### Bits [31:26]

Reserved, **RES0**.

#### INOUT, bits [25:24]

Input/output options. Indicates presence of the input gate. If the CTM is not implemented or CTIv2 is not implemented, this field is RAZ.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| INOUT | Meaning |
| --- | --- |
| 0b00 | [CTIGATE](ext-ctigate.md) does not mask propagation of input events from external channels. |
| 0b01 | [CTIGATE](ext-ctigate.md) masks propagation of input events from external channels. |

All other values are reserved.

Access to this field is **RO**.

#### Bits [23:22]

Reserved, **RES0**.

#### NUMCHAN, bits [21:16]

Number of ECT channels implemented. For Armv8, valid values are:

- `0b000011` 3 channels (0..2) implemented.
- `0b000100` 4 channels (0..3) implemented.
- `0b000101` 5 channels (0..4) implemented.
- `0b000110` 6 channels (0..5) implemented.

and so on up to `0b100000`, 32 channels (0..31) implemented.

All other values are reserved.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Bits [15:14]

Reserved, **RES0**.

#### NUMTRIG, bits [13:8]

Upper bound for number of triggers. The indices of all implemented input and output triggers are less than this value.

There is no guarantee that all of the input and output triggers, including the highest numbered, are connected to any components, or that the implementation of input and output triggers is symmetrical.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Bits [7:5]

Reserved, **RES0**.

#### EXTMUXNUM, bits [4:0]

Number of multiplexers available on triggers. This value is used in conjunction with External Control register, [ASICCTL](ext-asicctl.md).

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

## Accessing CTIDEVID

#### CTIDEVID can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| CTI | `0xFC8` | CTIDEVID |

Accesses to this register are **RO**.
