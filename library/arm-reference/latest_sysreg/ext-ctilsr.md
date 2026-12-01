# CTILSR — CTI Lock Status Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-ctilsr.html)

Indicates the current status of the Software Lock for CTI registers.

The optional Software Lock provides a lock to prevent memory-mapped writes to the Cross-Trigger Interface registers. Use of this lock mechanism reduces the risk of accidental damage to the contents of the Cross-Trigger Interface registers. It does not, and cannot, prevent all accidental or malicious damage.

### Configuration

CTILSR is in the Debug power domain.

If FEAT_Debugv8p4 is implemented, the Software Lock is not implemented.

Software uses [CTILAR](ext-ctilar.md) to set or clear the lock, and CTILSR to check the current status of the lock.

### Attributes

CTILSR is a 32-bit register.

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

#### SLK, bit [1] when CTI Software Lock is implemented

Software Lock status for this component. For an access to LSR that is not a memory-mapped access, or when the Software Lock is not implemented, this field is **RES0**.

For memory-mapped accesses when the Software Lock is implemented, possible values of this field are:

| SLK | Meaning |
| --- | --- |
| 0b0 | Lock clear. Writes are permitted to this component's registers. |
| 0b1 | Lock set. Writes to this component's registers are ignored, and reads have no side effects. |

The reset behavior of this field is:

- On an External debug reset, this field resets to `'1'`.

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

## Accessing CTILSR

#### CTILSR can be accessed through the memory-mapped interfaces

| Component | Offset | Instance |
| --- | --- | --- |
| CTI | `0xFB4` | CTILSR |

Accesses to this register are **RO**.
