# CNTEL0ACR — Counter-timer EL0 Access Control Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-cntel0acr.html)

An implementation of CNTEL0ACR in the frame at CNTBaseN controls whether the [CNTPCT](ext-cntpct.md), [CNTVCT](ext-cntvct.md), [CNTFRQ](ext-cntfrq.md), EL1 Physical Timer, and Virtual Timer registers are visible in the frame at CNTEL0BaseN.

### Configuration

It is **IMPLEMENTATION DEFINED** whether CNTEL0ACR is implemented in the Core power domain or in the Debug power domain.

Implementation of this register is **OPTIONAL**.

For more information, see 'Power and reset domains for the system level implementation of the Generic Timer'.

### Attributes

CNTEL0ACR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:10]` | RES0 |
| `[9]` | EL0PTEN |
| `[8]` | EL0VTEN |
| `[7:2]` | RES0 |
| `[1]` | EL0VCTEN |
| `[0]` | EL0PCTEN |

#### Bits [31:10]

Reserved, **RES0**.

#### EL0PTEN, bit [9]

Second view read/write access control for the EL1 Physical Timer registers. This bit controls whether the [CNTP_CVAL](ext-cntp_cval.md), [CNTP_TVAL](ext-cntp_tval.md), and [CNTP_CTL](ext-cntp_ctl.md) registers in the current CNTBaseN frame are also accessible in the corresponding CNTEL0BaseN frame.

| EL0PTEN | Meaning |
| --- | --- |
| 0b0 | No access. Registers are **RES0** in the second view. |
| 0b1 | Access permitted. If the registers are accessible in the current frame, then they are accessible in the second view. |

The reset behavior of this field is:

- On a Timer reset, this field resets to an architecturally **UNKNOWN** value.

#### EL0VTEN, bit [8]

Second view read/write access control for the Virtual Timer registers. This bit controls whether the [CNTV_CVAL](ext-cntv_cval.md), [CNTV_TVAL](ext-cntv_tval.md), and [CNTV_CTL](ext-cntv_ctl.md) registers in the current CNTBaseN frame are also accessible in the corresponding CNTEL0BaseN frame.

| EL0VTEN | Meaning |
| --- | --- |
| 0b0 | No access. Registers are **RES0** in the second view. |
| 0b1 | Access permitted. If the registers are accessible in the current frame, then they are accessible in the second view. |

The definition of this bit means that, if the Virtual Timer registers are not implemented in the current CNTBaseN frame, then the Virtual Timer register addresses are **RES0** in the corresponding CNTEL0BaseN frame, regardless of the value of this bit.

The reset behavior of this field is:

- On a Timer reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [7:2]

Reserved, **RES0**.

#### EL0VCTEN, bit [1]

Second view read access control for [CNTVCT](ext-cntvct.md) and [CNTFRQ](ext-cntfrq.md).

| EL0VCTEN | Meaning |
| --- | --- |
| 0b0 | [CNTVCT](ext-cntvct.md) is not visible in the second view.<br>If EL0PCTEN is set to 0, [CNTFRQ](ext-cntfrq.md) is not visible in the second view. |
| 0b1 | Access permitted. If [CNTVCT](ext-cntvct.md) and [CNTFRQ](ext-cntfrq.md) are visible in the current frame, then they are visible in the second view. |

The reset behavior of this field is:

- On a Timer reset, this field resets to an architecturally **UNKNOWN** value.

#### EL0PCTEN, bit [0]

Second view read access control for [CNTPCT](ext-cntpct.md) and [CNTFRQ](ext-cntfrq.md).

| EL0PCTEN | Meaning |
| --- | --- |
| 0b0 | [CNTPCT](ext-cntpct.md) is not visible in the second view.<br>If EL0VCTEN is set to 0, [CNTFRQ](ext-cntfrq.md) is not visible in the second view. |
| 0b1 | Access permitted. If [CNTPCT](ext-cntpct.md) and [CNTFRQ](ext-cntfrq.md) are visible in the current frame, then they are visible in the second view. |

The reset behavior of this field is:

- On a Timer reset, this field resets to an architecturally **UNKNOWN** value.

## Accessing CNTEL0ACR

CNTEL0ACR can be implemented in any implemented CNTBaseN frame.

'CNTCTLBase status and control fields for the CNTBaseN and CNTEL0BaseN frames' describes the status fields that identify whether a CNTBaseN frame is implemented, and for an implemented frame:

- Whether the CNTBaseN frame has virtual timer capability.
- Whether the corresponding CNTEL0BaseN frame is implemented.
- For an implementation that supports the Realm Management Extension, whether the CNTBaseN frame, and any corresponding CNTEL0BaseN frame, is accessible by Root and Realm accesses.
- For an implementation that recognizes two Security states, whether the CNTBaseN frame, and any corresponding CNTEL0BaseN frame, is accessible by Non-secure accesses. The CNTBaseN frame is always accessible by Secure accesses.

If CNTEL0ACR is not implemented in an implemented CNTBaseN frame:

- The register location in that frame is RAZ/WI.
- If the corresponding CNTEL0BaseN frame is implemented, the registers [CNTFRQ](ext-cntfrq.md), [CNTP_CTL](ext-cntp_ctl.md), [CNTP_CVAL](ext-cntp_cval.md), [CNTP_TVAL](ext-cntp_tval.md), [CNTPCT](ext-cntpct.md), [CNTV_CTL](ext-cntv_ctl.md), [CNTV_CVAL](ext-cntv_cval.md), [CNTV_TVAL](ext-cntv_tval.md), and [CNTVCT](ext-cntvct.md) are not visible and accesses are RAZ/WI in that frame.

#### CNTEL0ACR can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| Timer | CNTBaseN | `0x014` | CNTEL0ACR |

Accesses to this register are **RW**.
