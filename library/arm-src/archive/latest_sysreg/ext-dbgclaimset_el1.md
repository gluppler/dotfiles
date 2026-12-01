# DBGCLAIMSET_EL1 — Debug CLAIM Tag Set Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-dbgclaimset_el1.html)

Used by software to set the CLAIM tag bits to 1.

The architecture does not define any functionality for the CLAIM tag bits.

> CLAIM tags are typically used for communication between the debugger and target software.

Used in conjunction with the [DBGCLAIMCLR_EL1](ext-dbgclaimclr_el1.md) register.

### Configuration

External register DBGCLAIMSET_EL1 bits [31:0] are architecturally mapped to AArch64 System register [DBGCLAIMSET_EL1[31:0]](AArch64-dbgclaimset_el1.md).

External register DBGCLAIMSET_EL1 bits [31:0] are architecturally mapped to AArch64 System register [DBGCLAIMCLR_EL1[31:0]](AArch64-dbgclaimclr_el1.md).

External register DBGCLAIMSET_EL1 bits [31:0] are architecturally mapped to AArch32 System register [DBGCLAIMSET[31:0]](AArch32-dbgclaimset.md).

External register DBGCLAIMSET_EL1 bits [31:0] are architecturally mapped to AArch32 System register [DBGCLAIMCLR[31:0]](AArch32-dbgclaimclr.md).

External register DBGCLAIMSET_EL1 bits [31:0] are architecturally mapped to External register [DBGCLAIMCLR_EL1[31:0]](ext-dbgclaimclr_el1.md).

DBGCLAIMSET_EL1 is in the Core power domain.

An implementation must include eight CLAIM tag bits.

### Attributes

DBGCLAIMSET_EL1 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:8]` | RAZ/WI |
| `[7]` | CLAIM7 |
| `[6]` | CLAIM6 |
| `[5]` | CLAIM5 |
| `[4]` | CLAIM4 |
| `[3]` | CLAIM3 |
| `[2]` | CLAIM2 |
| `[1]` | CLAIM1 |
| `[0]` | CLAIM0 |

#### Bits [31:8]

Reserved, RAZ/WI.

#### CLAIM<m>, bit [m], for m = 7 to 0

Claim Tag Set. Used to set Claim Tag bit \<m\> to 1.

| CLAIM\<m\> | Meaning |
| --- | --- |
| 0b0 | On a write: Ignored. |
| 0b1 | On a write: Set Claim Tag bit \<m\> to 1. |

Access to this field is **RAO/W1S**.

## Accessing DBGCLAIMSET_EL1

#### DBGCLAIMSET_EL1 can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| Debug | `0xFA0` | DBGCLAIMSET_EL1 |

Accessible as follows:

- When DoubleLockStatus(), or !IsCorePowered(), or OSLockStatus(), accesses to this register generate an error response.
- When SoftwareLockStatus(addrdesc), accesses to this register are **RO**.
- Otherwise, accesses to this register are **RW**.
