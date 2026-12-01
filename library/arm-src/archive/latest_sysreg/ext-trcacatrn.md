# TRCACATR<n>, n = 0 - 15 — Trace Address Comparator Access Type Register <n>

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-trcacatrn.html)

Defines the type of access for the corresponding [TRCACVR\<n\>](ext-trcacvrn.md) Register. This register configures the context type, Exception levels, alignment, masking that is applied by the Address Comparator, and how the Address Comparator behaves when it is one half of an Address Range Comparator.

### Configuration

External register TRCACATR\<n\> bits [63:0] are architecturally mapped to AArch64 System register [TRCACATR\<n\>[63:0]](AArch64-trcacatrn.md).

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCACATR\<n\> are **RES0**.

### Attributes

TRCACATR\<n\> is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:19]` | RES0 |
| `[18]` | EXLEVEL_RL_EL2 |
| `[17]` | EXLEVEL_RL_EL1 |
| `[16]` | EXLEVEL_RL_EL0 |
| `[15]` | RES0 |
| `[14]` | EXLEVEL_NS_EL2 |
| `[13]` | EXLEVEL_NS_EL1 |
| `[12]` | EXLEVEL_NS_EL0 |
| `[11]` | EXLEVEL_S_EL3 |
| `[10]` | EXLEVEL_S_EL2 |
| `[9]` | EXLEVEL_S_EL1 |
| `[8]` | EXLEVEL_S_EL0 |
| `[7]` | RES0 |
| `[6:4]` | CONTEXT |
| `[3:2]` | CONTEXTTYPE |
| `[1:0]` | RES0 |

#### Bits [63:19]

Reserved, **RES0**.

#### EXLEVEL_RL_EL2, bit [18] when FEAT_RME is implemented

Realm EL2 address comparison control. Controls whether a comparison can occur at EL2 in Realm state.

| EXLEVEL_RL_EL2 | Meaning |
| --- | --- |
| 0b0 | When [TRCACATR\<n\>](ext-trcacatrn.md).EXLEVEL_NS_EL2 is 0 the Address Comparator performs comparisons in Realm EL2.<br>When [TRCACATR\<n\>](ext-trcacatrn.md).EXLEVEL_NS_EL2 is 1 the Address Comparator does not perform comparisons in Realm EL2. |
| 0b1 | When [TRCACATR\<n\>](ext-trcacatrn.md).EXLEVEL_NS_EL2 is 0 the Address Comparator does not perform comparisons in Realm EL2.<br>When [TRCACATR\<n\>](ext-trcacatrn.md).EXLEVEL_NS_EL2 is 1 the Address Comparator performs comparisons in Realm EL2. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EXLEVEL_RL_EL1, bit [17] when FEAT_RME is implemented

Realm EL1 address comparison control. Controls whether a comparison can occur at EL1 in Realm state.

| EXLEVEL_RL_EL1 | Meaning |
| --- | --- |
| 0b0 | When [TRCACATR\<n\>](ext-trcacatrn.md).EXLEVEL_NS_EL1 is 0 the Address Comparator performs comparisons in Realm EL1.<br>When [TRCACATR\<n\>](ext-trcacatrn.md).EXLEVEL_NS_EL1 is 1 the Address Comparator does not perform comparisons in Realm EL1. |
| 0b1 | When [TRCACATR\<n\>](ext-trcacatrn.md).EXLEVEL_NS_EL1 is 0 the Address Comparator does not perform comparisons in Realm EL1.<br>When [TRCACATR\<n\>](ext-trcacatrn.md).EXLEVEL_NS_EL1 is 1 the Address Comparator performs comparisons in Realm EL1. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EXLEVEL_RL_EL0, bit [16] when FEAT_RME is implemented

Realm EL0 address comparison control. Controls whether a comparison can occur at EL0 in Realm state.

| EXLEVEL_RL_EL0 | Meaning |
| --- | --- |
| 0b0 | When [TRCACATR\<n\>](ext-trcacatrn.md).EXLEVEL_NS_EL0 is 0 the Address Comparator performs comparisons in Realm EL0.<br>When [TRCACATR\<n\>](ext-trcacatrn.md).EXLEVEL_NS_EL0 is 1 the Address Comparator does not perform comparisons in Realm EL0. |
| 0b1 | When [TRCACATR\<n\>](ext-trcacatrn.md).EXLEVEL_NS_EL0 is 0 the Address Comparator does not perform comparisons in Realm EL0.<br>When [TRCACATR\<n\>](ext-trcacatrn.md).EXLEVEL_NS_EL0 is 1 the Address Comparator performs comparisons in Realm EL0. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bit [15]

Reserved, **RES0**.

#### EXLEVEL_NS_EL2, bit [14] when Non-secure EL2 is implemented

Non-secure EL2 address comparison control. Controls whether a comparison can occur at EL2 in Non-secure state.

| EXLEVEL_NS_EL2 | Meaning |
| --- | --- |
| 0b0 | The Address Comparator performs comparisons in Non-secure EL2. |
| 0b1 | The Address Comparator does not perform comparisons in Non-secure EL2. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EXLEVEL_NS_EL1, bit [13] when Non-secure EL1 is implemented

Non-secure EL1 address comparison control. Controls whether a comparison can occur at EL1 in Non-secure state.

| EXLEVEL_NS_EL1 | Meaning |
| --- | --- |
| 0b0 | The Address Comparator performs comparisons in Non-secure EL1. |
| 0b1 | The Address Comparator does not perform comparisons in Non-secure EL1. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EXLEVEL_NS_EL0, bit [12] when Non-secure EL0 is implemented

Non-secure EL0 address comparison control. Controls whether a comparison can occur at EL0 in Non-secure state.

| EXLEVEL_NS_EL0 | Meaning |
| --- | --- |
| 0b0 | The Address Comparator performs comparisons in Non-secure EL0. |
| 0b1 | The Address Comparator does not perform comparisons in Non-secure EL0. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EXLEVEL_S_EL3, bit [11] when EL3 is implemented

EL3 address comparison control. Controls whether a comparison can occur at EL3.

| EXLEVEL_S_EL3 | Meaning |
| --- | --- |
| 0b0 | The Address Comparator performs comparisons at EL3. |
| 0b1 | The Address Comparator does not perform comparisons at EL3. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EXLEVEL_S_EL2, bit [10] when Secure EL2 is implemented

Secure EL2 address comparison control. Controls whether a comparison can occur at EL2 in Secure state.

| EXLEVEL_S_EL2 | Meaning |
| --- | --- |
| 0b0 | The Address Comparator performs comparisons in Secure EL2. |
| 0b1 | The Address Comparator does not perform comparisons in Secure EL2. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EXLEVEL_S_EL1, bit [9] when Secure EL1 is implemented

Secure EL1 address comparison control. Controls whether a comparison can occur at EL1 in Secure state.

| EXLEVEL_S_EL1 | Meaning |
| --- | --- |
| 0b0 | The Address Comparator performs comparisons in Secure EL1. |
| 0b1 | The Address Comparator does not perform comparisons in Secure EL1. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EXLEVEL_S_EL0, bit [8] when Secure EL0 is implemented

Secure EL0 address comparison control. Controls whether a comparison can occur at EL0 in Secure state.

| EXLEVEL_S_EL0 | Meaning |
| --- | --- |
| 0b0 | The Address Comparator performs comparisons in Secure EL0. |
| 0b1 | The Address Comparator does not perform comparisons in Secure EL0. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bit [7]

Reserved, **RES0**.

#### CONTEXT, bits [6:4] when TRCIDR4.NUMCIDC != '0000' or TRCIDR4.NUMVMIDC != '0000'

Selects a Context Identifier Comparator or Virtual Context Identifier Comparator:

| CONTEXT | Meaning | Applies when |
| --- | --- | --- |
| 0b000 | Comparator 0. |  |
| 0b001 | Comparator 1. | When UInt(TRCIDR4.NUMCIDC) > 1 or UInt(TRCIDR4.NUMVMIDC) > 1 |
| 0b010 | Comparator 2. | When UInt(TRCIDR4.NUMCIDC) > 2 or UInt(TRCIDR4.NUMVMIDC) > 2 |
| 0b011 | Comparator 3. | When UInt(TRCIDR4.NUMCIDC) > 3 or UInt(TRCIDR4.NUMVMIDC) > 3 |
| 0b100 | Comparator 4. | When UInt(TRCIDR4.NUMCIDC) > 4 or UInt(TRCIDR4.NUMVMIDC) > 4 |
| 0b101 | Comparator 5. | When UInt(TRCIDR4.NUMCIDC) > 5 or UInt(TRCIDR4.NUMVMIDC) > 5 |
| 0b110 | Comparator 6. | When UInt(TRCIDR4.NUMCIDC) > 6 or UInt(TRCIDR4.NUMVMIDC) > 6 |
| 0b111 | Comparator 7. | When UInt(TRCIDR4.NUMCIDC) > 7 or UInt(TRCIDR4.NUMVMIDC) > 7 |

The width of this field is dependent on the maximum number of Context Identifier Comparators or Virtual Context Identifier Comparators implemented. Unimplemented bits are **RES0**.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### CONTEXTTYPE, bits [3:2] when TRCIDR4.NUMCIDC != '0000' or TRCIDR4.NUMVMIDC != '0000'

Controls whether the Address Comparator is dependent on a Context Identifier Comparator, a Virtual Context Identifier Comparator, or both comparisons.

| CONTEXTTYPE | Meaning | Applies when |
| --- | --- | --- |
| 0b00 | The Address Comparator is not dependent on the Context Identifier Comparators or Virtual Context Identifier Comparators. |  |
| 0b01 | The Address Comparator is dependent on the Context Identifier Comparator that [TRCACATR\<n\>](ext-trcacatrn.md).CONTEXT specifies. The Address Comparator signals a match only if both the Context Identifier Comparator and the address comparison match. | When TRCIDR4.NUMCIDC != '0000' |
| 0b10 | The Address Comparator is dependent on the Virtual Context Identifier Comparator that [TRCACATR\<n\>](ext-trcacatrn.md).CONTEXT specifies. The Address Comparator signals a match only if both the Virtual Context Identifier Comparator and the address comparison match. | When TRCIDR4.NUMVMIDC != '0000' |
| 0b11 | The Address Comparator is dependent on the Context Identifier Comparator and Virtual Context Identifier Comparator that [TRCACATR\<n\>](ext-trcacatrn.md).CONTEXT specifies. The Address Comparator signals a match only if the Context Identifier Comparator, the Virtual Context Identifier Comparator, and address comparison all match. | When TRCIDR4.NUMCIDC != '0000' and TRCIDR4.NUMVMIDC != '0000' |

If [TRCIDR4](ext-trcidr4.md).NUMCIDC == `0b0000`, then bit [2] is **RES0**.

If [TRCIDR4](ext-trcidr4.md).NUMVMIDC == `0b0000`, then bit [3] is **RES0**.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [1:0]

Reserved, **RES0**.

## Accessing TRCACATR<n>

Must be programmed if any of the following are true:

- [TRCBBCTLR](ext-trcbbctlr.md).RANGE[n/2] == 1.
- [TRCRSCTLR\<a\>](ext-trcrsctlrn.md).GROUP == `0b0100` and [TRCRSCTLR\<a\>](ext-trcrsctlrn.md).SAC[n] == 1.
- [TRCRSCTLR\<a\>](ext-trcrsctlrn.md).GROUP == `0b0101` and [TRCRSCTLR\<a\>](ext-trcrsctlrn.md).ARC[n/2] == 1.
- [TRCVIIECTLR](ext-trcviiectlr.md).EXCLUDE[n/2] == 1.
- [TRCVIIECTLR](ext-trcviiectlr.md).INCLUDE[n/2] == 1.
- [TRCVISSCTLR](ext-trcvissctlr.md).START[n] == 1.
- [TRCVISSCTLR](ext-trcvissctlr.md).STOP[n] == 1.
- TRCSSCCR<>.ARC[n/2] == 1.
- TRCSSCCR<>.SAC[n] == 1.
- [TRCQCTLR](ext-trcqctlr.md).RANGE[n/2] == 1.

If the trace unit is not in the Idle state it is **CONSTRAINED UNPREDICTABLE** whether writes to this register are ignored.

#### TRCACATR<n> can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| ETE | `0x480` + (8 * n) | TRCACATR\<n\> |

Accessible as follows:

- When OSLockStatus(), or !AllowExternalTraceAccess(addrdesc), or !IsTraceCorePowered(), accesses to this register generate an error response.
- When n >= NUM_TRACE_ADDRESS_COMPARATOR_PAIRS * 2, accesses to this register are **RES0**.
- Otherwise, accesses to this register are **RW**.
