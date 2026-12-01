# EDPRCR — External Debug Power/Reset Control Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-edprcr.html)

Controls the PE functionality related to powerup, reset, and powerdown.

### Configuration

External register EDPRCR bit [0] is architecturally mapped to AArch64 System register [DBGPRCR_EL1[0]](AArch64-dbgprcr_el1.md).

External register EDPRCR bit [0] is architecturally mapped to AArch32 System register [DBGPRCR[0]](AArch32-dbgprcr.md).

When FEAT_DoPD is implemented, EDPRCR is in the Core power domain. Otherwise, EDPRCR contains fields that are in the Core power domain and fields that are in the Debug power domain.

### Attributes

EDPRCR is a 32-bit register.

## Field descriptions

### When FEAT_DoPD is implemented:

| Bits | Field |
| --- | --- |
| `[31:2]` | RES0 |
| `[1]` | CWRR |
| `[0]` | CORENPDRQ |

#### Bits [31:2]

Reserved, **RES0**.

#### CWRR, bit [1] when FEAT_RME is implemented

Access to this field is **RAZ/WI**.

#### Otherwise

Warm reset request.

The extent of the reset is **IMPLEMENTATION DEFINED**, but must be one of:

- The request is ignored.
- Only this PE is Warm reset.
- This PE and other components of the system, possibly including other PEs, are Warm reset.

Arm deprecates use of this bit, and recommends that implementations ignore the request.

| CWRR | Meaning |
| --- | --- |
| 0b0 | No action. |
| 0b1 | Request Warm reset. |

This field is in the Core power domain

In an implementation that includes the recommended external debug interface, this bit drives the `DBGRSTREQ` signal.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Accessing this field has the following behavior:

- Access to this field is **RAZ/WI** if any of the following are true:
  - OSLockStatus().
  - SoftwareLockStatus(addrdesc).
- Access to this field is **RAZ/WI** if all the following are true:
  - !ExternalSecureInvasiveDebugEnabled().
  - FEAT_Secure is implemented.
- Access to this field is **RAZ/WI** if all the following are true:
  - !ExternalInvasiveDebugEnabled().
  - FEAT_Secure is not implemented.
- Otherwise, access to this field is **WO/RAZ**.

#### CORENPDRQ, bit [0]

Core no powerdown request. Requests emulation of powerdown.

This request is typically passed to an external power controller. This means that whether a request causes power up is dependent on the **IMPLEMENTATION DEFINED** nature of the system. The power controller must not allow the Core power domain to switch off while this bit is 1.

| CORENPDRQ | Meaning |
| --- | --- |
| 0b0 | If the system responds to a powerdown request, it powers down Core power domain. |
| 0b1 | If the system responds to a powerdown request, it does not powerdown the Core power domain, but instead emulates a powerdown of that domain. |

When this bit reads as **UNKNOWN**, the PE ignores writes to this bit.

This field is in the Core power domain, and permitted accesses to this field map to the [DBGPRCR](AArch32-dbgprcr.md).CORENPDRQ and [DBGPRCR_EL1](AArch64-dbgprcr_el1.md).CORENPDRQ fields.

In an implementation that includes the recommended external debug interface, this bit drives the `DBGNOPWRDWN` signal.

It is **IMPLEMENTATION DEFINED** whether this bit is reset to the Cold reset value on exit from an **IMPLEMENTATION DEFINED** software-visible retention state. For more information about retention states, see 'Core power domain power states'.

> Writes to this bit are not prohibited by the **IMPLEMENTATION DEFINED** authentication interface. This means that a debugger can request emulation of powerdown regardless of whether invasive debug is permitted.

On a Cold reset, if the powerup request is implemented and the powerup request has been asserted, this field is an **IMPLEMENTATION DEFINED** choice of 0 or 1. If the powerup request is not asserted, this field is set to 0.

Accessing this field has the following behavior:

- When OSLockStatus(), access to this field is **UNKNOWN/WI**.
- When SoftwareLockStatus(addrdesc), access to this field is **RO**.
- Otherwise, access to this field is **RW**.

### Otherwise:

| Bits | Field |
| --- | --- |
| `[31:4]` | RES0 |
| `[3]` | COREPURQ |
| `[2]` | RES0 |
| `[1]` | CWRR |
| `[0]` | CORENPDRQ |

#### Bits [31:4]

Reserved, **RES0**.

#### COREPURQ, bit [3]

Core powerup request. Allows a debugger to request that the power controller power up the core, enabling access to the debug register in the Core power domain, and that the power controller emulates powerdown.

This request is typically passed to an external power controller. This means that whether a request causes power up is dependent on the **IMPLEMENTATION DEFINED** nature of the system. The power controller must not allow the Core power domain to switch off while this bit is 1.

| COREPURQ | Meaning |
| --- | --- |
| 0b0 | Do not request power up of the Core power domain. |
| 0b1 | Request power up of the Core power domain, and emulation of powerdown. |

In an implementation that includes the recommended external debug interface, this bit drives the `DBGPWRUPREQ` signal.

This field is in the Debug power domain and can be read and written when the Core power domain is powered off.

> Writes to this bit are not prohibited by the **IMPLEMENTATION DEFINED** authentication interface. This means that a debugger can request emulation of powerdown regardless of whether invasive debug is permitted.

The reset behavior of this field is:

- On an External debug reset, this field resets to `'0'`.

Accessing this field has the following behavior:

- When SoftwareLockStatus(addrdesc), access to this field is **RO**.
- Otherwise, access to this field is **RW**.

#### Bit [2]

Reserved, **RES0**.

#### CWRR, bit [1] when FEAT_RME is implemented

Access to this field is **RAZ/WI**.

#### Otherwise

Warm reset request.

The extent of the reset is **IMPLEMENTATION DEFINED**, but must be one of:

- The request is ignored.
- Only this PE is Warm reset.
- This PE and other components of the system, possibly including other PEs, are Warm reset.

Arm deprecates use of this bit, and recommends that implementations ignore the request.

| CWRR | Meaning |
| --- | --- |
| 0b0 | No action. |
| 0b1 | Request Warm reset. |

This field is in the Core power domain

In an implementation that includes the recommended external debug interface, this bit drives the `DBGRSTREQ` signal.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Accessing this field has the following behavior:

- Access to this field is **RAZ/WI** if any of the following are true:
  - !IsCorePowered().
  - DoubleLockStatus().
  - OSLockStatus().
  - SoftwareLockStatus(addrdesc).
- Access to this field is **RAZ/WI** if all the following are true:
  - FEAT_Secure is implemented.
  - !ExternalSecureInvasiveDebugEnabled().
- Access to this field is **RAZ/WI** if all the following are true:
  - FEAT_Secure is not implemented.
  - !ExternalInvasiveDebugEnabled().
- Otherwise, access to this field is **WO/RAZ**.

#### CORENPDRQ, bit [0]

Core no powerdown request. Requests emulation of powerdown.

This request is typically passed to an external power controller. This means that whether a request causes power up is dependent on the **IMPLEMENTATION DEFINED** nature of the system. The power controller must not allow the Core power domain to switch off while this bit is 1.

| CORENPDRQ | Meaning |
| --- | --- |
| 0b0 | If the system responds to a powerdown request, it powers down Core power domain. |
| 0b1 | If the system responds to a powerdown request, it does not powerdown the Core power domain, but instead emulates a powerdown of that domain. |

When this bit reads as **UNKNOWN**, the PE ignores writes to this bit.

This field is in the Core power domain, and permitted accesses to this field map to the [DBGPRCR](AArch32-dbgprcr.md).CORENPDRQ and [DBGPRCR_EL1](AArch64-dbgprcr_el1.md).CORENPDRQ fields.

In an implementation that includes the recommended external debug interface, this bit drives the `DBGNOPWRDWN` signal.

It is **IMPLEMENTATION DEFINED** whether this bit is reset to the value of [EDPRCR](ext-edprcr.md).COREPURQ on exit from an **IMPLEMENTATION DEFINED** software-visible retention state. For more information about retention states, see 'Core power domain power states'.

> Writes to this bit are not prohibited by the **IMPLEMENTATION DEFINED** authentication interface. This means that a debugger can request emulation of powerdown regardless of whether invasive debug is permitted.

The reset behavior of this field is:

- On a Cold reset, this field resets to the value in [EDPRCR](ext-edprcr.md).COREPURQ.

Accessing this field has the following behavior:

- Access to this field is **UNKNOWN/WI** if any of the following are true:
  - !IsCorePowered().
  - DoubleLockStatus().
  - OSLockStatus().
- When SoftwareLockStatus(addrdesc), access to this field is **RO**.
- Otherwise, access to this field is **RW**.

## Accessing EDPRCR

On permitted accesses to the register, other access controls affect the behavior of some fields. See the field descriptions for more information.

#### EDPRCR can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| Debug | `0x310` | EDPRCR |

Accessible as follows:

- When FEAT_DoPD is implemented and !IsCorePowered(), accesses to this register generate an error response.
- When SoftwareLockStatus(addrdesc), accesses to this register are **RO**.
- Otherwise, accesses to this register are **RW**.
