# CTILAR — CTI Lock Access Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-ctilar.html)

Allows or disallows access to the CTI registers through a memory-mapped interface.

The optional Software Lock provides a lock to prevent memory-mapped writes to the Cross-Trigger Interface registers. Use of this lock mechanism reduces the risk of accidental damage to the contents of the Cross-Trigger Interface registers. It does not, and cannot, prevent all accidental or malicious damage.

### Configuration

CTILAR is in the Debug power domain.

If FEAT_Debugv8p4 is implemented, the Software Lock is not implemented.

Software uses CTILAR to set or clear the lock, and [CTILSR](ext-ctilsr.md) to check the current status of the lock.

### Attributes

CTILAR is a 32-bit register.

## Field descriptions

### When CTI Software Lock is implemented:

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

## Accessing CTILAR

#### CTILAR can be accessed through the memory-mapped interfaces

| Component | Offset | Instance |
| --- | --- | --- |
| CTI | `0xFB0` | CTILAR |

Accesses to this register are **WO**.
