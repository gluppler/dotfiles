# TRCTRACEIDR — Trace ID Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-trctraceidr.html)

Sets the trace ID for instruction trace.

### Configuration

External register TRCTRACEIDR bits [31:0] are architecturally mapped to AArch64 System register [TRCTRACEIDR[31:0]](AArch64-trctraceidr.md).

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCTRACEIDR are **RES0**.

### Attributes

TRCTRACEIDR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:7]` | RES0 |
| `[6:0]` | TRACEID |

#### Bits [31:7]

Reserved, **RES0**.

#### TRACEID, bits [6:0]

Trace ID field. Sets the trace ID value for instruction trace. The width of the field is indicated by the value of [TRCIDR5](ext-trcidr5.md).TRACEIDSIZE. Unimplemented bits are **RES0**.

If an implementation supports AMBA ATB, then:

- The width of the field is 7 bits.
- Writing a reserved trace ID value does not affect behavior of the trace unit but it might cause **UNPREDICTABLE** behavior of the trace capture infrastructure.

See the AMBA ATB Protocol Specification for information about which ATID values are reserved.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

## Accessing TRCTRACEIDR

Must be programmed if implemented.

If the trace unit is not in the Idle state it is **CONSTRAINED UNPREDICTABLE** whether writes to this register are ignored.

#### TRCTRACEIDR can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| ETE | `0x040` | TRCTRACEIDR |

Accessible as follows:

- When OSLockStatus(), or !IsTraceCorePowered(), or !AllowExternalTraceAccess(addrdesc), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RW**.
