# DBGBCR<n>_EL1, n = 0 - 63 — Debug Breakpoint Control Registers

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-dbgbcrn_el1.html)

Holds control information for a breakpoint. Forms breakpoint n together with value register [DBGBVR\<n\>_EL1](ext-dbgbvrn_el1.md).

### Configuration

External register DBGBCR\<n\>_EL1 bits [31:0] are architecturally mapped to AArch64 System register [DBGBCR\<n\>_EL1[31:0]](AArch64-dbgbcrn_el1.md).

External register DBGBCR\<n\>_EL1 bits [63:32] are architecturally mapped to AArch64 System register [DBGBCR\<n\>_EL1[63:32]](AArch64-dbgbcrn_el1.md) when FEAT_Debugv8p9 is implemented.

External register DBGBCR\<n\>_EL1 bits [31:0] are architecturally mapped to AArch32 System register [DBGBCR\<n\>[31:0]](AArch32-dbgbcrn.md).

DBGBCR\<n\>_EL1 is in the Core power domain.

If breakpoint n is not implemented, then accesses to this register are:

- **RES0** when `IsCorePowered()` && !`DoubleLockStatus()` && !`OSLockStatus()` && `AllowExternalDebugAccess()`.
- A **CONSTRAINED UNPREDICTABLE** choice of **RES0** or ERROR otherwise.

### Attributes

DBGBCR\<n\>_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:30]` | LBNX |
| `[29]` | SSCE |
| `[28:24]` | MASK |
| `[23:20]` | BT |
| `[19:16]` | LBN |
| `[15:14]` | SSC |
| `[13]` | HMC |
| `[12:9]` | RES0 |
| `[8:5]` | BAS |
| `[4]` | RES0 |
| `[3]` | BT2 |
| `[2:1]` | PMC |
| `[0]` | E |

When the E field is zero, all the other fields in the register are ignored.

#### Bits [63:32]

Reserved, **RES0**.

#### LBNX, bits [31:30] when FEAT_Debugv8p9 is implemented

Linked Breakpoint Number.

For Linked address matching breakpoints, with DBGBCR\<n\>_EL1.LBN, specifies the index of the breakpoint linked to.

For all other breakpoint types, this field is ignored and reads of the register return an **UNKNOWN** value.

This field extends DBGBCR\<n\>_EL1.LBN to support up to 64 implemented breakpoints.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### SSCE, bit [29] when FEAT_RME is implemented

Security State Control Extended.

The fields that indicate when the breakpoint can be generated are: HMC, PMC, SSC, and SSCE. These fields must be considered in combination, and the values that are permitted for these fields are constrained.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### MASK, bits [28:24] when FEAT_BWE is implemented

Address Mask. Only address ranges up to 2GB can be watched using a single mask.

| MASK | Meaning |
| --- | --- |
| 0b00000 | No mask. |
| 0b00011..0b11111 | Number of address bits masked. |

All other values are reserved.

Indicates the number of masked address bits, from `0b00011` masking 3 address bits (`0x00000007` mask for address) to `0b11111` masking 31 address bits (`0x7FFFFFFF` mask for address).

If any of the following apply, then the behavior of the breakpoint is **CONSTRAINED UNPREDICTABLE**:

- DBGBCR\<n\>_EL1.MASK is a reserved value.
- DBGBCR\<n\>_EL1.MASK is zero, DBGBCR\<n\>_EL1.{BT2, BT} is {0, `0b010x`} (address mismatch breakpoint without linking enabled), and AArch32 is not supported at EL1.
- DBGBCR\<n\>_EL1.MASK is a valid nonzero value and any of the following apply:
  - DBGBCR\<n\>_EL1.BAS is not `0b1111`, and AArch32 is supported at EL0.
  - [DBGBVR\<n\>_EL1](ext-dbgbvrn_el1.md)[(MASK-1):0] is nonzero.
  - DBGBCR\<n\>_EL1.{BT2, BT} is {0, `0b0x1x`} or {0, `0b1xxx`} (Context matching breakpoint).

When any of these conditions apply, the breakpoint behaves as if one of the following:

- DBGBCR\<n\>_EL1.MASK has been programmed with a defined value, which might be `0b00000` (no mask), other than for a direct read of DBGBCR\<n\>_EL1.
- The breakpoint is disabled.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### BT, bits [23:20]

Breakpoint Type.

With DBGBCR\<n\>_EL1.BT2 when implemented, specifies breakpoint type.

| BT | Meaning | Applies when |
| --- | --- | --- |
| 0b0000 | Unlinked instruction address match. [DBGBVR\<n\>_EL1](ext-dbgbvrn_el1.md) is the address of an instruction. |  |
| 0b0001 | Linked instruction address match. As `0b0000`, but linked to a breakpoint that has linking enabled. |  |
| 0b0010 | Unlinked Context ID match. If the Effective value of [HCR_EL2](AArch64-hcr_el2.md).E2H is 1 and either the PE is executing at EL0 with [HCR_EL2](AArch64-hcr_el2.md).TGE set to 1 or the PE is executing at EL2, then [DBGBVR\<n\>_EL1](ext-dbgbvrn_el1.md).ContextID is compared against [CONTEXTIDR_EL2](AArch64-contextidr_el2.md). Otherwise, [DBGBVR\<n\>_EL1](ext-dbgbvrn_el1.md).ContextID is compared against [CONTEXTIDR_EL1](AArch64-contextidr_el1.md). | When breakpoint n is context-aware |
| 0b0011 | As `0b0010`, with linking enabled. | When breakpoint n is context-aware |
| 0b0100 | Unlinked instruction address mismatch. [DBGBVR\<n\>_EL1](ext-dbgbvrn_el1.md) is the address of an instruction. | When FEAT_BWE is implemented or EL1 is using AArch32 |
| 0b0101 | Linked instruction address mismatch. As `0b0100`, but linked to a breakpoint that has linking enabled. | When FEAT_BWE is implemented or EL1 is using AArch32 |
| 0b0110 | Unlinked [CONTEXTIDR_EL1](AArch64-contextidr_el1.md) match. [DBGBVR\<n\>_EL1](ext-dbgbvrn_el1.md).ContextID is a Context ID compared against [CONTEXTIDR_EL1](AArch64-contextidr_el1.md). | When EL2 is implemented, FEAT_Debugv8p1 is implemented, and breakpoint n is context-aware |
| 0b0111 | As `0b0110`, with linking enabled. | When EL2 is implemented, FEAT_Debugv8p1 is implemented, and breakpoint n is context-aware |
| 0b1000 | Unlinked VMID match. [DBGBVR\<n\>_EL1](ext-dbgbvrn_el1.md).VMID is a VMID compared against [VTTBR_EL2](AArch64-vttbr_el2.md).VMID. | When EL2 is implemented and breakpoint n is context-aware |
| 0b1001 | As `0b1000`, with linking enabled. | When EL2 is implemented and breakpoint n is context-aware |
| 0b1010 | Unlinked VMID and Context ID match. [DBGBVR\<n\>_EL1](ext-dbgbvrn_el1.md).ContextID is a Context ID compared against [CONTEXTIDR_EL1](AArch64-contextidr_el1.md), and [DBGBVR\<n\>_EL1](ext-dbgbvrn_el1.md).VMID is a VMID compared against [VTTBR_EL2](AArch64-vttbr_el2.md).VMID. | When EL2 is implemented and breakpoint n is context-aware |
| 0b1011 | As `0b1010`, with linking enabled. | When EL2 is implemented and breakpoint n is context-aware |
| 0b1100 | Unlinked [CONTEXTIDR_EL2](AArch64-contextidr_el2.md) match. [DBGBVR\<n\>_EL1](ext-dbgbvrn_el1.md).ContextID2 is a Context ID compared against [CONTEXTIDR_EL2](AArch64-contextidr_el2.md). | When EL2 is implemented, FEAT_Debugv8p1 is implemented, and breakpoint n is context-aware |
| 0b1101 | As `0b1100`, with linking enabled. | When EL2 is implemented, FEAT_Debugv8p1 is implemented, and breakpoint n is context-aware |
| 0b1110 | Unlinked Full Context ID match. [DBGBVR\<n\>_EL1](ext-dbgbvrn_el1.md).ContextID is compared against [CONTEXTIDR_EL1](AArch64-contextidr_el1.md), and [DBGBVR\<n\>_EL1](ext-dbgbvrn_el1.md).ContextID2 is compared against [CONTEXTIDR_EL2](AArch64-contextidr_el2.md). | When EL2 is implemented, FEAT_Debugv8p1 is implemented, and breakpoint n is context-aware |
| 0b1111 | As `0b1110`, with linking enabled. | When EL2 is implemented, FEAT_Debugv8p1 is implemented, and breakpoint n is context-aware |

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### LBN, bits [19:16]

Linked Breakpoint Number.

For Linked address matching breakpoints, with DBGBCR\<n\>_EL1.LBNX when implemented, specifies the index of the breakpoint linked to.

For all other breakpoint types, this field is ignored and reads of the register return an **UNKNOWN** value.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### SSC, bits [15:14]

Security state control. Determines the Security states under which a Breakpoint debug event for breakpoint n is generated. This field must be interpreted along with the HMC and PMC fields, and there are constraints on the permitted values of the {HMC, SSC, PMC} fields. For more information, including the effect of programming the fields to a reserved set of values, see 'Reserved DBGBCR\<n\>_EL1.{SSC, HMC, PMC} values'.

For more information on the operation of the SSC, HMC, and PMC fields, see 'Execution conditions for which a breakpoint generates Breakpoint exceptions'.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### HMC, bit [13]

Higher mode control. Determines the debug perspective for deciding when a Breakpoint debug event for breakpoint n is generated. This field must be interpreted along with the SSC and PMC fields, and there are constraints on the permitted values of the {HMC, SSC, PMC} fields. For more information see [DBGBCR\<n\>_EL1](ext-dbgbcrn_el1.md).SSC description.

For more information on the operation of the SSC, HMC, and PMC fields, see 'Execution conditions for which a breakpoint generates Breakpoint exceptions'.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [12:9]

Reserved, **RES0**.

#### BAS, bits [8:5] when FEAT_AA32 is implemented

Byte address select. Defines which halfwords an address-matching breakpoint matches, regardless of the instruction set and Execution state.

The permitted values depend on the breakpoint type.

For Address match breakpoints in either AArch32 or AArch64 state, the permitted values are:

| BAS | Match instruction at | Constraint for debuggers |
| --- | --- | --- |
| `0b0011` | [DBGBVR\<n\>_EL1](AArch64-dbgbvrn_el1.md) | Use for T32 instructions. |
| `0b1100` | [DBGBVR\<n\>_EL1](AArch64-dbgbvrn_el1.md) + 2 | Use for T32 instructions. |
| `0b1111` | [DBGBVR\<n\>_EL1](AArch64-dbgbvrn_el1.md) | Use for A64 and A32 instructions. |

All other values are reserved.

For more information, see 'Using the BAS field in Address Match breakpoints'.

For Address mismatch breakpoints in an AArch32 stage 1 translation regime, the permitted values are:

| BAS | Match instruction at | Constraint for debuggers |
| --- | --- | --- |
| `0b0000` | - | Use for a match anywhere breakpoint. |
| `0b0011` | [DBGBVR\<n\>_EL1](ext-dbgbvrn_el1.md) | Use for stepping T32 instructions. |
| `0b1100` | [DBGBVR\<n\>_EL1](ext-dbgbvrn_el1.md) + 2 | Use for stepping T32 instructions. |
| `0b1111` | [DBGBVR\<n\>_EL1](ext-dbgbvrn_el1.md) | Use for stepping A64 and A32 instructions. |

All other values are reserved.

For more information, see 'Using the BAS field in Address Match breakpoints'.

For Context matching breakpoints, this field is **RES1** and ignored.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES1**.

#### Bit [4]

Reserved, **RES0**.

#### BT2, bit [3] when FEAT_ABLE is implemented and breakpoint n supports address breakpoint linking

Breakpoint Type 2. With DBGBCR\<n\>_EL1.BT, specifies breakpoint type.

| BT2 | Meaning |
| --- | --- |
| 0b0 | As DBGBCR\<n\>_EL1.BT. |
| 0b1 | As DBGBCR\<n\>_EL1.BT, but with linking enabled.<br>This value is only defined for the following DBGBCR\<n\>_EL1.BT values:<br>`0b0000`, `0b0001`, `0b0100`, and `0b0101`.<br>All other values are reserved. |

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### PMC, bits [2:1]

Privilege mode control. Determines the Exception level or levels at which a Breakpoint debug event for breakpoint n is generated. This field must be interpreted along with the SSC and HMC fields, and there are constraints on the permitted values of the {HMC, SSC, PMC} fields. For more information see the [DBGBCR\<n\>_EL1](ext-dbgbcrn_el1.md).SSC description.

For more information on the operation of the SSC, HMC, and PMC fields, see 'Execution conditions for which a breakpoint generates Breakpoint exceptions'.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### E, bit [0]

Enable breakpoint n.

| E | Meaning |
| --- | --- |
| 0b0 | Breakpoint n disabled. |
| 0b1 | Breakpoint n enabled. |

This field is ignored by the PE and treated as zero when all of the following are true:

- Any of the following are true:
  - `HaltOnBreakpointOrWatchpoint()` is FALSE and the Effective value of [MDSCR_EL1](AArch64-mdscr_el1.md).EMBWE is 0.
  - `HaltOnBreakpointOrWatchpoint()` is TRUE and the Effective value of [EDSCR2](ext-edscr2.md).EHBWE is 0.
- FEAT_Debugv8p9 is implemented.
- n >= 16.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

## Accessing DBGBCR<n>_EL1

When FEAT_Debugv8p9 is not implemented, this register is 32-bits wide and offset `0x40C` + (16 * n) is reserved.

#### DBGBCR<n>_EL1 can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| Debug | `0x408` + (16 * n) | DBGBCR\<n\>_EL1 |

Accessible as follows:

- When DoubleLockStatus(), or !IsCorePowered(), or OSLockStatus(), or !AllowExternalDebugAccess(addrdesc), accesses to this register generate an error response.
- When SoftwareLockStatus(addrdesc), accesses to this register are **RO**.
- Otherwise, accesses to this register are **RW**.
