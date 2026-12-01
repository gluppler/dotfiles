# CNTTIDR — Counter-timer Timer ID Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-cnttidr.html)

Indicates the implemented timers in the physical address space, and their features. For each value of N from 0 to 7 it indicates whether:

- Frame CNTBaseN is a view of an implemented timer.
- Frame CNTBaseN has a second view, CNTEL0BaseN.
- Frame CNTBaseN has a virtual timer capability.

### Configuration

It is **IMPLEMENTATION DEFINED** whether CNTTIDR is implemented in the Core power domain or in the Debug power domain.

For more information, see 'Power and reset domains for the system level implementation of the Generic Timer'.

### Attributes

CNTTIDR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:28]` | Frame7 |
| `[27:24]` | Frame6 |
| `[23:20]` | Frame5 |
| `[19:16]` | Frame4 |
| `[15:12]` | Frame3 |
| `[11:8]` | Frame2 |
| `[7:4]` | Frame1 |
| `[3:0]` | Frame0 |

#### Frame<n>, bits [4n+3:4n], for n = 7 to 0

A 4-bit field indicating the features of frame CNTBase\<n\>.

Bit[3] of the field is **RES0**.

Bit[2], the FEL0 subfield, indicates whether frame CNTBase\<n\> has a second view, CNTEL0Base\<n\>. The possible values of this bit are:

| Bit[2] | Meaning |
| --- | --- |
| `0b0` | Frame\<n\> does not have a second view. The [CNTEL0ACR](ext-cntel0acr.md) register in the first view of the frame is **RES0**. |
| `0b1` | Frame\<n\> has a second view, CNTEL0Base\<n\>. |

If bit[0] is 0, bit[2] is **RES0**.

Bit[1], the FVI subfield, indicates whether both:

- Frame CNTBase\<n\> implements the virtual timer registers [CNTV_CVAL](ext-cntv_cval.md), [CNTV_TVAL](ext-cntv_tval.md), and [CNTV_CTL](ext-cntv_ctl.md).
- This CNTCTLBase frame implements the virtual timer offset register [CNTVOFF\<n\>](ext-cntvoffn.md).

The possible values of bit[1] are:

| Bit[1] | Meaning |
| --- | --- |
| `0b0` | Frame\<n\> does not have virtual capability. The virtual time and offset registers are **RES0**. |
| `0b1` | Frame\<n\> has virtual capability. The virtual time and offset registers are implemented. |

If bit[0] is 0, bit[1] is **RES0**.

Bit[0], the FI subfield, indicates whether frame CNTBase\<n\> is implemented. The possible values of this bit are:

| Bit[0] | Meaning |
| --- | --- |
| `0b0` | Frame\<n\> is not implemented. All registers associated with the frame are **RES0**. |
| `0b1` | Frame\<n\> is implemented. |

## Accessing CNTTIDR

In a system that supports the Realm Management Extension, it is **IMPLEMENTATION DEFINED** whether Root and Realm accesses to this register are permitted. If not permitted, this register behaves as **RES0** for Root and Realm accesses.

In a system that recognizes two Security states, this register is accessible by both Secure and Non-secure accesses.

#### CNTTIDR can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| Timer | CNTCTLBase | `0x008` | CNTTIDR |

Accesses to this register are **RO**.
