# OSLAR_EL1 — OS Lock Access Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-oslar_el1.html)

Used to lock or unlock the OS Lock.

### Configuration

External register OSLAR_EL1 bits [31:0] are architecturally mapped to AArch64 System register [OSLAR_EL1[31:0]](AArch64-oslar_el1.md).

OSLAR_EL1 is in the Core power domain.

The OS Lock can also be locked or unlocked using [DBGOSLAR](AArch32-dbgoslar.md).

If FEAT_Debugv8p2 is not implemented, it is **IMPLEMENTATION DEFINED** whether external debug accesses to OSLAR_EL1 are ignored and return an error when `AllowExternalDebugAccess()` returns FALSE for the access.

If FEAT_Debugv8p2 is implemented, external debug accesses to OSLAR_EL1 are ignored and return an error when `AllowExternalDebugAccess()` returns FALSE for the access.

### Attributes

OSLAR_EL1 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:1]` | RES0 |
| `[0]` | OSLK |

#### Bits [31:1]

Reserved, **RES0**.

#### OSLK, bit [0]

On writes to OSLAR_EL1, bit[0] is copied to the OS Lock.

Use [EDPRSR](ext-edprsr.md).OSLK to check the current status of the lock.

## Accessing OSLAR_EL1

#### OSLAR_EL1 can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| Debug | `0x300` | OSLAR_EL1 |

Accessible as follows:

- When DoubleLockStatus(), or !IsCorePowered(), or (!AllowExternalDebugAccess(addrdesc) and FEAT_Debugv8p2 is implemented), accesses to this register generate an error response.
- When AllowExternalDebugAccess(addrdesc) and SoftwareLockStatus(addrdesc), accesses to this register are **WI**.
- When AllowExternalDebugAccess(addrdesc) and !SoftwareLockStatus(addrdesc), accesses to this register are **WO**.
- Otherwise, accesses to this register are **IMPDEF**.
