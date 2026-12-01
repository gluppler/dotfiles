# CNTSCR — Counter Scale Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-cntscr.html)

Enables the counter, controls the counter effective frequency setting, and controls counter behavior during debug.

### Configuration

It is **IMPLEMENTATION DEFINED** whether CNTSCR is implemented in the Core power domain or in the Debug power domain.

This register is present only when FEAT_CNTSC is implemented. Otherwise, direct accesses to CNTSCR are **RES0**.

For more information, see 'Power and reset domains for the system level implementation of the Generic Timer'.

### Attributes

CNTSCR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:0]` | ScaleVal |

#### ScaleVal, bits [31:0]

Scale Value

When counter scaling is enabled, ScaleVal is the average amount added to the counter value for one period of the frequency of the Generic counter as described in the [CNTFRQ](ext-cntfrq.md) register.

The actual rate of update of the counter value is determined by the counter resolution.

ScaleVal is expressed as an unsigned fixed point number with an 8-bit integer value and a 24-bit fractional value.

CNTSCR.ScaleVal can only be changed when [CNTCR](ext-cntcr.md).EN == 0. If the value of this field is changed when [CNTCR](ext-cntcr.md).EN == 1:

- The counter value becomes **UNKNOWN**.
- The counter value remains **UNKNOWN** on future ticks of the clock.

The reset behavior of this field is:

- On a Timer reset, this field resets to an architecturally **UNKNOWN** value.

## Accessing CNTSCR

In a system that supports the Realm Management Extension, the CNTControlBase frame, which includes this register, is implemented only in the Root physical address space.

In a system that supports Secure and Non-secure physical address spaces, the CNTControlBase frame, which includes this register, is implemented only in the Secure physical address space.

#### CNTSCR can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| Timer | CNTControlBase | `0x10` | CNTSCR |

Accesses to this register are **RW**.
