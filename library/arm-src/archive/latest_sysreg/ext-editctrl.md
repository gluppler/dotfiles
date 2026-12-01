# EDITCTRL — External Debug Integration mode Control register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-editctrl.html)

Enables the external debug to switch from its default mode into integration mode, where test software can control directly the inputs and outputs of the PE, for integration testing or topology detection.

### Configuration

The power domain of EDITCTRL is **IMPLEMENTATION DEFINED**.

Implementation of this register is **OPTIONAL**.

### Attributes

EDITCTRL is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:1]` | RES0 |
| `[0]` | IME |

#### Bits [31:1]

Reserved, **RES0**.

#### IME, bit [0]

Integration mode enable. When IME == 1, the device reverts to an integration mode to enable integration testing or topology detection.

| IME | Meaning |
| --- | --- |
| 0b0 | Normal operation. |
| 0b1 | Integration mode enabled. |

The integration mode behavior is **IMPLEMENTATION DEFINED**.

The following resets apply:

- Whichever power domain the register is implemented in, this field resets to 0.
- Otherwise, the value of this field is unchanged.

## Accessing EDITCTRL

#### EDITCTRL can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| Debug | `0xF00` | EDITCTRL |

Accessible as follows:

- When DoubleLockStatus(), or !IsCorePowered(), or OSLockStatus(), accesses to this register are **IMPDEF**.
- When SoftwareLockStatus(addrdesc), accesses to this register are **RO**.
- Otherwise, accesses to this register are **RW**.
