# DBGCLAIMCLR_EL1 — Debug CLAIM Tag Clear Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-dbgclaimclr_el1.html)

Used by software to read the values of the CLAIM tag bits, and to clear CLAIM tag bits to 0.

The architecture does not define any functionality for the CLAIM tag bits.

> CLAIM tags are typically used for communication between the debugger and target software.

Used in conjunction with the [DBGCLAIMSET_EL1](ext-dbgclaimset_el1.md) register.

### Configuration

External register DBGCLAIMCLR_EL1 bits [31:0] are architecturally mapped to AArch64 System register [DBGCLAIMCLR_EL1[31:0]](AArch64-dbgclaimclr_el1.md).

External register DBGCLAIMCLR_EL1 bits [31:0] are architecturally mapped to AArch64 System register [DBGCLAIMSET_EL1[31:0]](AArch64-dbgclaimset_el1.md).

External register DBGCLAIMCLR_EL1 bits [31:0] are architecturally mapped to AArch32 System register [DBGCLAIMCLR[31:0]](AArch32-dbgclaimclr.md).

External register DBGCLAIMCLR_EL1 bits [31:0] are architecturally mapped to AArch32 System register [DBGCLAIMSET[31:0]](AArch32-dbgclaimset.md).

External register DBGCLAIMCLR_EL1 bits [31:0] are architecturally mapped to External register [DBGCLAIMSET_EL1[31:0]](ext-dbgclaimset_el1.md).

DBGCLAIMCLR_EL1 is in the Core power domain.

An implementation must include eight CLAIM tag bits.

### Attributes

DBGCLAIMCLR_EL1 is a 32-bit register.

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

Claim Tag Clear. Indicates the current status of Claim Tag bit \<m\>, and is used to clear Claim Tag bit \<m\> to 0.

| CLAIM\<m\> | Meaning |
| --- | --- |
| 0b0 | On a read: Claim Tag bit \<m\> is not set.<br>On a write: Ignored. |
| 0b1 | On a read: Claim Tag bit \<m\> is set.<br>On a write: Clear Claim tag bit \<m\> to 0. |

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

Access to this field is **W1C**.

## Accessing DBGCLAIMCLR_EL1

#### DBGCLAIMCLR_EL1 can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| Debug | `0xFA4` | DBGCLAIMCLR_EL1 |

Accessible as follows:

- When DoubleLockStatus(), or !IsCorePowered(), or OSLockStatus(), accesses to this register generate an error response.
- When SoftwareLockStatus(addrdesc), accesses to this register are **RO**.
- Otherwise, accesses to this register are **RW**.
