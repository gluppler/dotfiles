# CNTVCT — Counter-timer Virtual Count

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-cntvct.html)

Holds the 64-bit virtual count value.

### Configuration

It is **IMPLEMENTATION DEFINED** whether CNTVCT is implemented in the Core power domain or in the Debug power domain.

For more information, see 'Power and reset domains for the system level implementation of the Generic Timer'.

### Attributes

CNTVCT is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:0]` | VirtualCount |

#### VirtualCount, bits [63:0]

Virtual count value.

The reset behavior of this field is:

- On a Timer reset, this field resets to an architecturally **UNKNOWN** value.

## Accessing CNTVCT

CNTVCT can be implemented in any implemented CNTBaseN frame, and in the corresponding CNTEL0BaseN frame, as a RO register.

'CNTCTLBase status and control fields for the CNTBaseN and CNTEL0BaseN frames' describes the status fields that identify whether a CNTBaseN frame is implemented, and for an implemented frame:

- Whether the CNTBaseN frame has virtual timer capability.
- Whether the corresponding CNTEL0BaseN frame is implemented.
- For an implementation that supports the Realm Management Extension, whether the CNTBaseN frame, and any corresponding CNTEL0BaseN frame, is accessible by Root and Realm accesses.
- For an implementation that recognizes two Security states, whether the CNTBaseN frame, and any corresponding CNTEL0BaseN frame, is accessible by Non-secure accesses. The CNTBaseN frame is always accessible by Secure accesses.

For an implemented CNTBaseN frame:

- CNTVCT is accessible in that frame, as a RO register, if the value of [CNTACR\<n\>](ext-cntacrn.md).RVCT is 1.
- Otherwise, the CNTVCT address in that frame is RAZ/WI.

For an implemented CNTEL0BaseN frame:

- CNTVCT is accessible in that frame if both:
  - CNTVCT is accessible in the corresponding CNTBaseN frame.
  - The value of [CNTEL0ACR](ext-cntel0acr.md).EL0VCTEN is 1.
- Otherwise, the CNTVCT address in that frame is RAZ/WI.

If the implementation supports 64-bit atomic accesses, then the CNTVCT register must be accessible as an atomic 64-bit value.

#### CNTVCT can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance | Range |
| --- | --- | --- | --- | --- |
| Timer | CNTBaseN | `0x008` | CNTVCT | 31:0 |

Accesses to this register are **RO**.

| Component | Frame | Offset | Instance | Range |
| --- | --- | --- | --- | --- |
| Timer | CNTBaseN | `0x00C` | CNTVCT | 63:32 |

Accesses to this register are **RO**.

| Component | Frame | Offset | Instance | Range |
| --- | --- | --- | --- | --- |
| Timer | CNTEL0BaseN | `0x008` | CNTVCT | 31:0 |

Accesses to this register are **RO**.

| Component | Frame | Offset | Instance | Range |
| --- | --- | --- | --- | --- |
| Timer | CNTEL0BaseN | `0x00C` | CNTVCT | 63:32 |

Accesses to this register are **RO**.
