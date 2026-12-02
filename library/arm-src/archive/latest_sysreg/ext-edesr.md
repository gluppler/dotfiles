# EDESR — External Debug Event Status Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-edesr.html)

Indicates the status of internally pending Halting debug events.

### Configuration

EDESR is in the Core power domain.

### Attributes

EDESR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:4]` | RES0 |
| `[3]` | EC |
| `[2]` | SS |
| `[1]` | RC |
| `[0]` | OSUC |

#### Bits [31:4]

Reserved, **RES0**.

#### EC, bit [3] when FEAT_Debugv8p8 is implemented

Exception Catch debug event pending.

| EC | Meaning |
| --- | --- |
| 0b0 | Exception Catch debug event is not pending. |
| 0b1 | Exception Catch debug event is pending. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Access to this field is **W1C**.

#### Otherwise

Reserved, **RES0**.

#### SS, bit [2] when FEAT_DoPD is implemented

Halting step debug event pending. Possible values of this field are:

| SS | Meaning |
| --- | --- |
| 0b0 | Reading this means that a Halting step debug event is not pending. Writing this means no action. |
| 0b1 | Reading this means that a Halting step debug event is pending. Writing this clears the pending Halting step debug event. |

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

#### Otherwise

Halting step debug event pending. Possible values of this field are:

| SS | Meaning |
| --- | --- |
| 0b0 | Reading this means that a Halting step debug event is not pending. Writing this means no action. |
| 0b1 | Reading this means that a Halting step debug event is pending. Writing this clears the pending Halting step debug event. |

The reset behavior of this field is:

- On a Warm reset, this field resets to the value in [EDECR](ext-edecr.md).SS.

#### RC, bit [1]

Reset Catch debug event pending. Possible values of this field are:

| RC | Meaning |
| --- | --- |
| 0b0 | Reading this means that a Reset Catch debug event is not pending. Writing this means no action. |
| 0b1 | Reading this means that a Reset Catch debug event is pending. Writing this clears the pending Reset Catch debug event. |

The reset behavior of this field is:

- On a Warm reset:
  - When FEAT_DoPD is implemented, this field resets to the value in [CTIDEVCTL](ext-ctidevctl.md).RCE.
  - When FEAT_DoPD is not implemented, this field resets to the value in [EDECR](ext-edecr.md).RCE.

#### OSUC, bit [0]

OS Unlock Catch debug event pending. Possible values of this field are:

| OSUC | Meaning |
| --- | --- |
| 0b0 | Reading this means that an OS Unlock Catch debug event is not pending. Writing this means no action. |
| 0b1 | Reading this means that an OS Unlock Catch debug event is pending. Writing this clears the pending OS Unlock Catch debug event. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

## Accessing EDESR

If a request to clear a pending Halting debug event is received at or about the time when halting becomes allowed, it is **CONSTRAINED UNPREDICTABLE** whether the event is taken.

If Core power is removed while a Halting debug event is pending, it is lost. However, it might become pending again when the Core is powered back on and Cold reset.

#### EDESR can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| Debug | `0x020` | EDESR |

Accessible as follows:

- When DoubleLockStatus() or !IsCorePowered(), accesses to this register generate an error response.
- When SoftwareLockStatus(addrdesc), accesses to this register are **RO**.
- Otherwise, accesses to this register are **RW**.
