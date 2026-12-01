# CNTCV — Counter Count Value register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-cntcv.html)

Indicates the current count value.

### Configuration

It is **IMPLEMENTATION DEFINED** whether CNTCV is implemented in the Core power domain or in the Debug power domain.

For more information, see 'Power and reset domains for the system level implementation of the Generic Timer'.

### Attributes

CNTCV is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:0]` | CountValue |

#### CountValue, bits [63:0]

Indicates the counter value.

The reset behavior of this field is:

- On a Timer reset, this field resets to an architecturally **UNKNOWN** value.

## Accessing CNTCV

| Frame | Accessibility |
| --- | --- |
| CNTControlBase | RW |
| CNTReadBase | RO |

A write to CNTCV must be visible in the [CNTPCT](ext-cntpct.md) register of each running processor in a finite time.

For the instance of the register in the CNTControlBase frame:

- In a system that supports the Realm Management Extension, this register is implemented only in the Root physical address space.
- In a system that supports Secure and Non-secure physical address spaces, this register is implemented only in the Secure physical address space.
- If the counter is enabled, the effect of writing to the register is **UNKNOWN**.

For the instance of the register in the CNTReadBase frame, this register is accessible in all physical address spaces.

In an implementation that supports 64-bit atomic memory accesses, this register must be accessible using a 64-bit atomic access.

#### CNTCV can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance | Range |
| --- | --- | --- | --- | --- |
| Timer | CNTControlBase | `0x008` | CNTCV | 63:0 |

Accesses to this register are **RW**.

| Component | Frame | Offset | Instance | Range |
| --- | --- | --- | --- | --- |
| Timer | CNTReadBase | `0x000` | CNTCV | 63:0 |

Accesses to this register are **RO**.
