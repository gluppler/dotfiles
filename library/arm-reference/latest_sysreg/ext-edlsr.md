# EDLSR — External Debug Lock Status Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-edlsr.html)

Indicates the current status of the software lock for external debug registers.

The optional Software Lock provides a lock to prevent memory-mapped writes to the debug registers. Use of this lock mechanism reduces the risk of accidental damage to the contents of the debug registers. It does not, and cannot, prevent all accidental or malicious damage.

### Configuration

When FEAT_DoPD is implemented, EDLSR is in the Core power domain. Otherwise, EDLSR is in the Debug power domain.

If FEAT_DoPD is implemented, Software Lock is not implemented by the architecturally-defined debug components of the PE.

Software uses [EDLAR](ext-edlar.md) to set or clear the lock, and EDLSR to check the current status of the lock.

### Attributes

EDLSR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:3]` | RES0 |
| `[2]` | nTT |
| `[1]` | SLK |
| `[0]` | SLI |

#### Bits [31:3]

Reserved, **RES0**.

#### nTT, bit [2]

Not thirty-two bit access required. RAZ.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### SLK, bit [1] when Debug Software Lock is implemented

Software Lock status for this component. For an access to LSR that is not a memory-mapped access, or when Software Lock is not implemented, this field is **RES0**.

For memory-mapped accesses when Software Lock is implemented, possible values of this field are:

| SLK | Meaning |
| --- | --- |
| 0b0 | Lock clear. Writes are permitted to this component's registers. |
| 0b1 | Lock set. Writes to this component's registers are ignored, and reads have no side effects. |

The reset behavior of this field is:

- On a Cold reset, when FEAT_DoPD is implemented, this field resets to `'1'`.
- On an External debug reset, when FEAT_DoPD is not implemented, this field resets to `'1'`.

#### Otherwise

Reserved, RAZ.

#### SLI, bit [0]

Software Lock implemented. For an access to LSR that is not a memory-mapped access, this field is RAZ.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SLI | Meaning |
| --- | --- |
| 0b0 | Software Lock not implemented or not memory-mapped access. |
| 0b1 | Software Lock implemented and memory-mapped access. |

Access to this field is **RO**.

## Accessing EDLSR

#### EDLSR can be accessed through the memory-mapped interfaces

| Component | Offset | Instance |
| --- | --- | --- |
| Debug | `0xFB4` | EDLSR |

Accessible as follows:

- When FEAT_DoPD is implemented and !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
