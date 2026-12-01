# TRCVMIDCCTLR0 — Trace Virtual Context Identifier Comparator Control Register 0

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-trcvmidcctlr0.html)

Virtual Context Identifier Comparator mask values for the [TRCVMIDCVR\<n\>](ext-trcvmidcvrn.md) registers, where n=0-3.

### Configuration

External register TRCVMIDCCTLR0 bits [31:0] are architecturally mapped to AArch64 System register [TRCVMIDCCTLR0[31:0]](AArch64-trcvmidcctlr0.md).

This register is present only when FEAT_ETE is implemented, FEAT_TRC_EXT is implemented, UInt(TRCIDR4.NUMVMIDC) > 0x0, and UInt(TRCIDR2.VMIDSIZE) > 0. Otherwise, direct accesses to TRCVMIDCCTLR0 are **RES0**.

### Attributes

TRCVMIDCCTLR0 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | COMP3[7] |
| `[30]` | COMP3[6] |
| `[29]` | COMP3[5] |
| `[28]` | COMP3[4] |
| `[27]` | COMP3[3] |
| `[26]` | COMP3[2] |
| `[25]` | COMP3[1] |
| `[24]` | COMP3[0] |
| `[23]` | COMP2[7] |
| `[22]` | COMP2[6] |
| `[21]` | COMP2[5] |
| `[20]` | COMP2[4] |
| `[19]` | COMP2[3] |
| `[18]` | COMP2[2] |
| `[17]` | COMP2[1] |
| `[16]` | COMP2[0] |
| `[15]` | COMP1[7] |
| `[14]` | COMP1[6] |
| `[13]` | COMP1[5] |
| `[12]` | COMP1[4] |
| `[11]` | COMP1[3] |
| `[10]` | COMP1[2] |
| `[9]` | COMP1[1] |
| `[8]` | COMP1[0] |
| `[7]` | COMP0[7] |
| `[6]` | COMP0[6] |
| `[5]` | COMP0[5] |
| `[4]` | COMP0[4] |
| `[3]` | COMP0[3] |
| `[2]` | COMP0[2] |
| `[1]` | COMP0[1] |
| `[0]` | COMP0[0] |

#### COMP3[<m>], bit [m+24], for m = 7 to 0 when UInt(TRCIDR4.NUMVMIDC) > 3

TRCVMIDCVR3 mask control. Specifies the mask value that the trace unit applies to TRCVMIDCVR3. Each bit in this field corresponds to a byte in TRCVMIDCVR3.

| COMP3[\<m\>] | Meaning |
| --- | --- |
| 0b0 | The trace unit includes TRCVMIDCVR3[(m×8+7):(m×8)] when it performs the Virtual context identifier comparison. |
| 0b1 | The trace unit ignores TRCVMIDCVR3[(m×8+7):(m×8)] when it performs the Virtual context identifier comparison. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- When m >= UInt(TRCIDR2.VMIDSIZE), access to this field is ****RES0****.
- Otherwise, access to this field is **RW**.

#### Otherwise

Reserved, **RES0**.

#### COMP2[<m>], bit [m+16], for m = 7 to 0 when UInt(TRCIDR4.NUMVMIDC) > 2

TRCVMIDCVR2 mask control. Specifies the mask value that the trace unit applies to TRCVMIDCVR2. Each bit in this field corresponds to a byte in TRCVMIDCVR2.

| COMP2[\<m\>] | Meaning |
| --- | --- |
| 0b0 | The trace unit includes TRCVMIDCVR2[(m×8+7):(m×8)] when it performs the Virtual context identifier comparison. |
| 0b1 | The trace unit ignores TRCVMIDCVR2[(m×8+7):(m×8)] when it performs the Virtual context identifier comparison. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- When m >= UInt(TRCIDR2.VMIDSIZE), access to this field is ****RES0****.
- Otherwise, access to this field is **RW**.

#### Otherwise

Reserved, **RES0**.

#### COMP1[<m>], bit [m+8], for m = 7 to 0 when UInt(TRCIDR4.NUMVMIDC) > 1

TRCVMIDCVR1 mask control. Specifies the mask value that the trace unit applies to TRCVMIDCVR1. Each bit in this field corresponds to a byte in TRCVMIDCVR1.

| COMP1[\<m\>] | Meaning |
| --- | --- |
| 0b0 | The trace unit includes TRCVMIDCVR1[(m×8+7):(m×8)] when it performs the Virtual context identifier comparison. |
| 0b1 | The trace unit ignores TRCVMIDCVR1[(m×8+7):(m×8)] when it performs the Virtual context identifier comparison. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- When m >= UInt(TRCIDR2.VMIDSIZE), access to this field is ****RES0****.
- Otherwise, access to this field is **RW**.

#### Otherwise

Reserved, **RES0**.

#### COMP0[<m>], bit [m], for m = 7 to 0 when UInt(TRCIDR4.NUMVMIDC) > 0

TRCVMIDCVR0 mask control. Specifies the mask value that the trace unit applies to TRCVMIDCVR0. Each bit in this field corresponds to a byte in TRCVMIDCVR0.

| COMP0[\<m\>] | Meaning |
| --- | --- |
| 0b0 | The trace unit includes TRCVMIDCVR0[(m×8+7):(m×8)] when it performs the Virtual context identifier comparison. |
| 0b1 | The trace unit ignores TRCVMIDCVR0[(m×8+7):(m×8)] when it performs the Virtual context identifier comparison. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- When m >= UInt(TRCIDR2.VMIDSIZE), access to this field is ****RES0****.
- Otherwise, access to this field is **RW**.

#### Otherwise

Reserved, **RES0**.

## Accessing TRCVMIDCCTLR0

If software uses the [TRCVMIDCVR\<n\>](ext-trcvmidcvrn.md) registers, where n=0-3, then it must program this register.

If software sets a mask bit to 1 then it must program the relevant byte in [TRCVMIDCVR\<n\>](ext-trcvmidcvrn.md) to `0x00`.

If any bit is 1 and the relevant byte in [TRCVMIDCVR\<n\>](ext-trcvmidcvrn.md) is not `0x00`, the behavior of the Virtual Context Identifier Comparator is **CONSTRAINED UNPREDICTABLE**. In this scenario the comparator might match unexpectedly or might not match.

If the trace unit is not in the Idle state it is **CONSTRAINED UNPREDICTABLE** whether writes to this register are ignored.

#### TRCVMIDCCTLR0 can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| ETE | `0x688` | TRCVMIDCCTLR0 |

Accessible as follows:

- When OSLockStatus(), or !AllowExternalTraceAccess(addrdesc), or !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RW**.
