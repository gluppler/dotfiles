# DBGWVR<n>_EL1, n = 0 - 63 — Debug Watchpoint Value Registers

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-dbgwvrn_el1.html)

Holds a data address value for use in watchpoint matching. Forms watchpoint n together with control register [DBGWCR\<n\>_EL1](ext-dbgwcrn_el1.md).

### Configuration

External register DBGWVR\<n\>_EL1 bits [63:0] are architecturally mapped to AArch64 System register [DBGWVR\<n\>_EL1[63:0]](AArch64-dbgwvrn_el1.md).

External register DBGWVR\<n\>_EL1 bits [31:0] are architecturally mapped to AArch32 System register [DBGWVR\<n\>[31:0]](AArch32-dbgwvrn.md).

DBGWVR\<n\>_EL1 is in the Core power domain.

If watchpoint n is not implemented, then accesses to this register are:

- When `IsCorePowered()` && !`DoubleLockStatus()` && !`OSLockStatus()` && `AllowExternalDebugAccess()`, **RES0**.
- Otherwise, a **CONSTRAINED UNPREDICTABLE** choice of **RES0** or ERROR.

### Attributes

DBGWVR\<n\>_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:57]` | RESS[14:8] |
| `[56:53]` | Bits[56:53] |
| `[52:49]` | Bits[52:49] |
| `[48:2]` | VA[48:2] |
| `[1:0]` | RES0 |

#### RESS[14:8], bits [63:57]

Reserved, Sign extended. Hardware and software must treat this field as **RES0** if the most significant bit of VA is 0 or **RES0**, and as **RES1** if the most significant bit of VA is 1.

Hardware always ignores the value of these bits and it is **IMPLEMENTATION DEFINED** whether:

- The bits are hardwired to a copy of the most significant bit of VA, meaning writes to these bits are ignored, and reads to the bits always return the hardwired value.
- The value in those bits can be written, and reads will return the last value written. The value held in those bits is ignored by hardware.

#### Bits[56:53] when FEAT_LVA3 is implemented

##### VA[56:53], bits [3:0] of bits [56:53]

Extension to VA[48:2]. For more information, see VA[48:2].

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

##### RESS[7:4], bits [3:0] of bits [56:53]

Extension to RESS[14:8]. For more information, see RESS[14:8].

#### Bits[52:49] when FEAT_LVA is implemented

##### VA[52:49], bits [3:0] of bits [52:49]

Extension to VA[48:2]. For more information, see VA[48:2].

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

##### RESS[3:0], bits [3:0] of bits [52:49]

Extension to RESS[14:8]. For more information, see RESS[14:8].

#### VA[48:2], bits [48:2]

Bits[48:2] of the address value for comparison.

When FEAT_LVA3 is implemented, (VA[56:53]:VA[52:49]) forms the upper part of the address value. If FEAT_LVA3 is not implemented, bits VA[56:53] are part of the RESS field.

When FEAT_LVA is implemented, VA[52:49] forms the upper part of the address value. If FEAT_LVA is not implemented, bits [52:49] are part of the RESS field.

Arm deprecates setting [DBGWVR\<n\>_EL1](ext-dbgwvrn_el1.md)[2] == 1.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [1:0]

Reserved, **RES0**.

## Accessing DBGWVR<n>_EL1

#### DBGWVR<n>_EL1 can be accessed through the external debug interface

| Component | Offset | Instance | Range |
| --- | --- | --- | --- |
| Debug | `0x800` + (16 * n) | DBGWVR\<n\>_EL1 | 63:0 |

Accessible as follows:

- When DoubleLockStatus(), or !IsCorePowered(), or OSLockStatus(), or !AllowExternalDebugAccess(addrdesc), accesses to this register generate an error response.
- When SoftwareLockStatus(addrdesc), accesses to this register are **RO**.
- Otherwise, accesses to this register are **RW**.
