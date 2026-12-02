# CTIDEVCTL — CTI Device Control register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-ctidevctl.html)

Provides target-specific device controls

### Configuration

CTIDEVCTL is in the Debug power domain.

This register is present only when FEAT_DoPD is implemented. Otherwise, direct accesses to CTIDEVCTL are **RES0**.

### Attributes

CTIDEVCTL is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:2]` | RES0 |
| `[1]` | RCE |
| `[0]` | OSUCE |

#### Bits [31:2]

Reserved, **RES0**.

#### RCE, bit [1]

Reset Catch Enable.

| RCE | Meaning |
| --- | --- |
| 0b0 | Reset Catch debug event disabled. |
| 0b1 | Reset Catch debug event enabled. |

The reset behavior of this field is:

- On an External debug reset, this field resets to `'0'`.

#### OSUCE, bit [0]

OS Unlock Catch Enable

| OSUCE | Meaning |
| --- | --- |
| 0b0 | OS Unlock Catch debug event disabled. |
| 0b1 | OS Unlock Catch debug event enabled. |

The reset behavior of this field is:

- On an External debug reset, this field resets to `'0'`.

## Accessing CTIDEVCTL

#### CTIDEVCTL can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| CTI | `0x150` | CTIDEVCTL |

Accessible as follows:

- When SoftwareLockStatus(addrdesc), accesses to this register are **RO**.
- Otherwise, accesses to this register are **RW**.
