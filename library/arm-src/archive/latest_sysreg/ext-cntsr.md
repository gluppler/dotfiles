# CNTSR — Counter Status Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-cntsr.html)

Provides counter resolution status information.

### Configuration

It is **IMPLEMENTATION DEFINED** whether CNTSR is implemented in the Core power domain or in the Debug power domain.

For more information, see 'Power and reset domains for the system level implementation of the Generic Timer'.

### Attributes

CNTSR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:18]` | RES0 |
| `[17:8]` | FCACK |
| `[7:2]` | RES0 |
| `[1]` | DBGH |
| `[0]` | RES0 |

#### Bits [31:18]

Reserved, **RES0**.

#### FCACK, bits [17:8]

Frequency Change Acknowledge. Indicates the currently selected entry in the Frequency modes table, see 'The Frequency modes table'.

The reset behavior of this field is:

- On a Timer reset, this field resets to the expression `0x000000`.

#### Bits [7:2]

Reserved, **RES0**.

#### DBGH, bit [1]

Indicates whether the counter is halted because the Halt-on-debug signal is asserted:

| DBGH | Meaning |
| --- | --- |
| 0b0 | Counter is not halted. |
| 0b1 | Counter is halted. |

The reset behavior of this field is:

- On a Timer reset, this field resets to an architecturally **UNKNOWN** value.

#### Bit [0]

Reserved, **RES0**.

## Accessing CNTSR

In a system that supports the Realm Management Extension, the CNTControlBase frame, which includes this register, is implemented only in the Root physical address space.

In a system that supports Secure and Non-secure physical address spaces, the CNTControlBase frame, which includes this register, is implemented only in the Secure physical address space.

#### CNTSR can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| Timer | CNTControlBase | `0x004` | CNTSR |

Accesses to this register are **RO**.
