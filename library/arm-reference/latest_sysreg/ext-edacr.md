# EDACR — External Debug Auxiliary Control Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-edacr.html)

Allows implementations to support **IMPLEMENTATION DEFINED** controls.

### Configuration

When FEAT_DoPD is implemented, EDACR is in the Core power domain. Otherwise, it is **IMPLEMENTATION DEFINED** whether EDACR is implemented in the Core power domain or in the Debug power domain.

Implementation of this register is **OPTIONAL**.

If this register is implemented, [EDDEVID](ext-eddevid.md).AuxRegs == `0b0001`.

If FEAT_DoPD is implemented, any mechanism to preserve control bits in EDACR over power down is optional and **IMPLEMENTATION DEFINED**.

If FEAT_DoPD is not implemented and EDACR contains any control bits that must be preserved over power down, then these bits must be accessible by the external debug interface when the OS Lock is locked, [OSLSR_EL1](AArch64-oslsr_el1.md).OSLK == 1, and when the Core is powered off.

Changing this register from its reset value causes **IMPLEMENTATION DEFINED** behavior, including possible deviation from the architecturally-defined behavior.

### Attributes

EDACR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:0]` | IMPLEMENTATION DEFINED |

#### IMPLEMENTATION DEFINED, bits [31:0]

**IMPLEMENTATION DEFINED**.

The following resets apply:

- If the register is implemented in the Core power domain:
  - On a Cold reset, this field resets to an architecturally **UNKNOWN** value.
  - On an External debug reset, the value of this field is unchanged.
  - On a Warm reset, the value of this field is unchanged.
- If the register is implemented in the External debug power domain:
  - On a Cold reset, the value of this field is unchanged.
  - On an External debug reset, this field resets to an architecturally **UNKNOWN** value.
  - On a Warm reset, the value of this field is unchanged.

## Accessing EDACR

#### EDACR can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| Debug | `0x094` | EDACR |

Accessible as follows:

- When DoubleLockStatus(), or !IsCorePowered(), or OSLockStatus(), accesses to this register are **IMPDEF**.
- When SoftwareLockStatus(addrdesc), accesses to this register are **RO**.
- Otherwise, accesses to this register are **RW**.
