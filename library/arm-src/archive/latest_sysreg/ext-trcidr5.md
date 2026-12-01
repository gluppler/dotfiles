# TRCIDR5 — Trace ID Register 5

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-trcidr5.html)

Returns the tracing capabilities of the trace unit.

### Configuration

External register TRCIDR5 bits [31:0] are architecturally mapped to AArch64 System register [TRCIDR5[31:0]](AArch64-trcidr5.md).

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCIDR5 are **RES0**.

### Attributes

TRCIDR5 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | OE |
| `[30:28]` | NUMCNTR |
| `[27:25]` | NUMSEQSTATE |
| `[24]` | RES0 |
| `[23]` | LPOVERRIDE |
| `[22]` | ATBTRIG |
| `[21:16]` | TRACEIDSIZE |
| `[15:12]` | RES0 |
| `[11:9]` | NUMEXTINSEL |
| `[8:0]` | NUMEXTIN |

#### OE, bit [31]

Indicates support for the ETE Trace Output Enable.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| OE | Meaning |
| --- | --- |
| 0b0 | ETE Trace Output Enable is not implemented. |
| 0b1 | ETE Trace Output Enable is implemented. |

When FEAT_ETEv1p3 is implemented and when any **IMPLEMENTATION DEFINED** trace output interface is implemented, this field is 1.

Access to this field is **RO**.

#### NUMCNTR, bits [30:28]

Indicates the number of Counters that are available for tracing.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| NUMCNTR | Meaning |
| --- | --- |
| 0b000..0b100 | The number of Counters implemented. |

All other values are reserved.

If [TRCIDR4](ext-trcidr4.md).NUMRSPAIR == `0b0000` then this field is `0b000`.

The parameter NUM_TRACE_COUNTERS is derived from this value.

Access to this field is **RO**.

#### NUMSEQSTATE, bits [27:25]

Indicates if the Sequencer is implemented and the number of Sequencer states that are implemented.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| NUMSEQSTATE | Meaning |
| --- | --- |
| 0b000 | The Sequencer is not implemented. |
| 0b100 | Four Sequencer states are implemented. |

All other values are reserved.

If [TRCIDR4](ext-trcidr4.md).NUMRSPAIR == `0b0000` then this field is `0b000`.

Access to this field is **RO**.

#### Bit [24]

Reserved, **RES0**.

#### LPOVERRIDE, bit [23]

Indicates support for Low-power Override Mode.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| LPOVERRIDE | Meaning |
| --- | --- |
| 0b0 | The trace unit does not support Low-power Override Mode. |
| 0b1 | The trace unit supports Low-power Override Mode. |

Access to this field is **RO**.

#### ATBTRIG, bit [22]

Indicates if the implementation can support ATB triggers.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| ATBTRIG | Meaning |
| --- | --- |
| 0b0 | The implementation does not support ATB triggers. |
| 0b1 | The implementation supports ATB triggers. |

If [TRCIDR4](ext-trcidr4.md).NUMRSPAIR == `0b0000` then this field is 0.

Access to this field is **RO**.

#### TRACEIDSIZE, bits [21:16]

Indicates the trace ID width.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| TRACEIDSIZE | Meaning |
| --- | --- |
| 0b000000 | The external trace interface is not implemented. |
| 0b000111 | The implementation supports a 7-bit trace ID. |

All other values are reserved.

> AMBA ATB requires a 7-bit trace ID width.

Access to this field is **RO**.

#### Bits [15:12]

Reserved, **RES0**.

#### NUMEXTINSEL, bits [11:9]

Indicates how many External Input Selector resources are implemented.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| NUMEXTINSEL | Meaning |
| --- | --- |
| 0b000..0b100 | The number of External Input Selector resources implemented. |

All other values are reserved.

The parameter NUM_TRACE_EXTERNAL_INPUT_SELECTOR_RESOURCES is derived from this value.

Access to this field is **RO**.

#### NUMEXTIN, bits [8:0]

Indicates how many External Inputs are implemented.

| NUMEXTIN | Meaning |
| --- | --- |
| 0b111111111 | Unified PMU event selection. |

All other values are reserved.

Access to this field is **RO**.

## Accessing TRCIDR5

#### TRCIDR5 can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| ETE | `0x1F4` | TRCIDR5 |

Accessible as follows:

- When OSLockStatus() or !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
