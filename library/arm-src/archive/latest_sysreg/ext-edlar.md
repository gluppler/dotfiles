# EDLAR — External Debug Lock Access Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-edlar.html)

Allows or disallows access to the external debug registers through a memory-mapped interface.

The optional Software Lock provides a lock to prevent memory-mapped writes to the debug registers. Use of this lock mechanism reduces the risk of accidental damage to the contents of the debug registers. It does not, and cannot, prevent all accidental or malicious damage.

### Configuration

When FEAT_DoPD is implemented, EDLAR is in the Core power domain. Otherwise, EDLAR is in the Debug power domain.

If FEAT_DoPD is implemented, Software Lock is not implemented by the architecturally-defined debug components of the PE.

Software uses EDLAR to set or clear the lock, and [EDLSR](ext-edlsr.md) to check the current status of the lock.

### Attributes

EDLAR is a 32-bit register.

## Field descriptions

### When Debug Software Lock is implemented:

| Bits | Field |
| --- | --- |
| `[31:0]` | KEY |

#### KEY, bits [31:0]

Lock Access control. Writing the key value `0xC5ACCE55` to this field unlocks the lock, enabling write accesses to this component's registers through a memory-mapped interface.

Writing any other value to this register locks the lock, disabling write accesses to this component's registers through a memory mapped interface.

### Otherwise:

| Bits | Field |
| --- | --- |
| `[31:0]` | RES0 |

Otherwise

#### Bits [31:0]

Reserved, **RES0**.

## Accessing EDLAR

#### EDLAR can be accessed through the memory-mapped interfaces

| Component | Offset | Instance |
| --- | --- | --- |
| Debug | `0xFB0` | EDLAR |

Accessible as follows:

- When FEAT_DoPD is implemented and !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **WO**.
