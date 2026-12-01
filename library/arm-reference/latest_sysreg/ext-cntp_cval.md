# CNTP_CVAL — Counter-timer Physical Timer CompareValue

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-cntp_cval.html)

Holds the 64-bit compare value for the EL1 physical timer.

### Configuration

It is **IMPLEMENTATION DEFINED** whether CNTP_CVAL is implemented in the Core power domain or in the Debug power domain.

For more information, see 'Power and reset domains for the system level implementation of the Generic Timer'.

### Attributes

CNTP_CVAL is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:0]` | CompareValue |

#### CompareValue, bits [63:0]

Holds the EL1 physical timer CompareValue.

When [CNTP_CTL](ext-cntp_ctl.md).ENABLE is 1, the timer condition is met when ([CNTPCT](ext-cntpct.md) - CompareValue) is greater than or equal to zero. This means that CompareValue acts like a 64-bit upcounter timer. When the timer condition is met:

- [CNTP_CTL](ext-cntp_ctl.md).ISTATUS is set to 1.
- An interrupt is generated if [CNTP_CTL](ext-cntp_ctl.md).IMASK is 0.

When [CNTP_CTL](ext-cntp_ctl.md).ENABLE is 0, the timer condition is not met, but [CNTPCT](ext-cntpct.md) continues to count.

The reset behavior of this field is:

- On a Timer reset, this field resets to an architecturally **UNKNOWN** value.

## Accessing CNTP_CVAL

CNTP_CVAL can be implemented in any implemented CNTBaseN frame, and in the corresponding CNTEL0BaseN frame.

'CNTCTLBase status and control fields for the CNTBaseN and CNTEL0BaseN frames' describes the status fields that identify whether a CNTBaseN frame is implemented, and for an implemented frame:

- Whether the CNTBaseN frame has virtual timer capability.
- Whether the corresponding CNTEL0BaseN frame is implemented.
- For an implementation that supports the Realm Management Extension, whether the CNTBaseN frame, and any corresponding CNTEL0BaseN frame, is accessible by Root and Realm accesses.
- For an implementation that recognizes two Security states, whether the CNTBaseN frame, and any corresponding CNTEL0BaseN frame, is accessible by Non-secure accesses. The CNTBaseN frame is always accessible by Secure accesses.

For an implemented CNTBaseN frame:

- CNTP_CVAL is accessible in that frame if the value of [CNTACR\<n\>](ext-cntacrn.md).RWPT is 1.
- Otherwise, the CNTP_CVAL address in that frame is RAZ/WI.

For an implemented CNTEL0BaseN frame:

- CNTP_CVAL is accessible in that frame if both:
  - CNTP_CVAL is accessible in the corresponding CNTBaseN frame:
  - The value of [CNTEL0ACR](ext-cntel0acr.md).EL0PTEN is 1.
- Otherwise, the CNTP_CVAL address in that frame is RAZ/WI.

If the implementation supports 64-bit atomic accesses, then the CNTP_CVAL register must be accessible as an atomic 64-bit value.

#### CNTP_CVAL can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance | Range |
| --- | --- | --- | --- | --- |
| Timer | CNTBaseN | `0x020` | CNTP_CVAL | 31:0 |

Accesses to this register are **RW**.

| Component | Frame | Offset | Instance | Range |
| --- | --- | --- | --- | --- |
| Timer | CNTBaseN | `0x024` | CNTP_CVAL | 63:32 |

Accesses to this register are **RW**.

| Component | Frame | Offset | Instance | Range |
| --- | --- | --- | --- | --- |
| Timer | CNTEL0BaseN | `0x020` | CNTP_CVAL | 31:0 |

Accesses to this register are **RW**.

| Component | Frame | Offset | Instance | Range |
| --- | --- | --- | --- | --- |
| Timer | CNTEL0BaseN | `0x024` | CNTP_CVAL | 63:32 |

Accesses to this register are **RW**.
