# ERR<n>ADDR, n = 0 - 65534 — Error Record <n> Address Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-errnaddr.html)

If an address is associated with a detected error, then it is written to ERR\<n\>ADDR when the error is recorded. It is **IMPLEMENTATION DEFINED** how the recorded address maps to the software-visible physical address. Software might have to reconstruct the actual physical addresses using the identity of the node and knowledge of the system.

### Configuration

This register is present only when error record n is implemented and error record n includes an address associated with an error. Otherwise, direct accesses to ERR\<n\>ADDR are **RES0**.

[ERRFR[FirstRecordOfNode(n)]](ext-errnfr.md) describes the features implemented by the node that owns error record \<n\>. FirstRecordOfNode(n) is the index of the first error record owned by the same node as error record \<n\>. If the node owns a single record then FirstRecordOfNode(n) = n.

### Attributes

ERR\<n\>ADDR is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63]` | NS |
| `[62]` | SI |
| `[61]` | AI |
| `[60]` | VA |
| `[59]` | NSE |
| `[58:56]` | RES0 |
| `[55:0]` | PADDR |

#### NS, bit [63] when FEAT_RME is implemented

Non-secure attribute. With ERR\<n\>ADDR.NSE, indicates the physical address space of the recorded location.

| NS | Meaning |
| --- | --- |
| 0b0 | When ERR\<n\>ADDR.NSE == 0: ERR\<n\>ADDR.PADDR is a Secure address.<br>When ERR\<n\>ADDR.NSE == 1: ERR\<n\>ADDR.PADDR is a Root address. |
| 0b1 | When ERR\<n\>ADDR.NSE == 0: ERR\<n\>ADDR.PADDR is a Non-secure address.<br>When ERR\<n\>ADDR.NSE == 1: ERR\<n\>ADDR.PADDR is a Realm address. |

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Non-secure attribute.

| NS | Meaning |
| --- | --- |
| 0b0 | ERR\<n\>ADDR.PADDR is a Secure address. |
| 0b1 | ERR\<n\>ADDR.PADDR is a Non-secure address. |

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### SI, bit [62] when FEAT_RME is implemented

Secure Incorrect. Indicates whether ERR\<n\>ADDR.{NS, NSE} are valid.

| SI | Meaning |
| --- | --- |
| 0b0 | ERR\<n\>ADDR.{NS, NSE} are correct. That is, they match the software's view of the physical address space for the recorded location. |
| 0b1 | ERR\<n\>ADDR.{NS, NSE} might not be correct, and might not match the software's view of the physical address space for the recorded location. |

It is **IMPLEMENTATION DEFINED** whether this field is read-only or read/write.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Secure Incorrect. Indicates whether ERR\<n\>ADDR.NS is valid.

| SI | Meaning |
| --- | --- |
| 0b0 | ERR\<n\>ADDR.NS is correct. That is, it matches the software's view of the Non-secure attribute for the recorded location. |
| 0b1 | ERR\<n\>ADDR.NS might not be correct, and might not match the software's view of the Non-secure attribute for the recorded location. |

It is **IMPLEMENTATION DEFINED** whether this field is read-only or read/write.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### AI, bit [61]

Address Incorrect. Indicates whether ERR\<n\>ADDR.PADDR is a valid physical address that is known to match the software's view of the physical address for the recorded location.

| AI | Meaning |
| --- | --- |
| 0b0 | ERR\<n\>ADDR.PADDR is a valid physical address. That is, it matches the software's view of the physical address for the recorded location. |
| 0b1 | ERR\<n\>ADDR.PADDR might not be a valid physical address, and might not match the software's view of the physical address for the recorded location. |

It is **IMPLEMENTATION DEFINED** whether this field is read-only or read/write.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### VA, bit [60]

Virtual Address. Indicates whether ERR\<n\>ADDR.PADDR field is a virtual address.

| VA | Meaning |
| --- | --- |
| 0b0 | ERR\<n\>ADDR.PADDR is not a virtual address. |
| 0b1 | ERR\<n\>ADDR.PADDR is a virtual address. |

No context information is provided for the virtual address. When ERR\<n\>ADDR.VA is recorded as 1, ERR\<n\>ADDR.{NS, SI, AI} are recorded as {0, 1, 1} and, if FEAT_RME is implemented, ERR\<n\>ADDR.NSE is recorded as 0.

Support for this field is optional. If this field is not implemented and ERR\<n\>ADDR.PADDR field is a virtual address, then ERR\<n\>ADDR.{NS, SI, AI} read as {0, 1, 1} and, if FEAT_RME is implemented, ERR\<n\>ADDR.NSE reads as 0.

It is **IMPLEMENTATION DEFINED** whether this field is read-only or read/write.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### NSE, bit [59] when FEAT_RME is implemented

Physical Address Space. Together with ERR\<n\>ADDR.NS, indicates the address space for ERR\<n\>ADDR.PADDR.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [58:56]

Reserved, **RES0**.

#### PADDR, bits [55:0]

Physical Address. Address of the recorded location. If the physical address size implemented by this component is smaller than the size of this field, then high-order bits are unimplemented and either **RES0** or have a fixed read-only **IMPLEMENTATION DEFINED** value. Low-order address bits might also be unimplemented and **RES0**, for example, if the physical address is always aligned to the size of a protection granule.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

## Accessing ERR<n>ADDR

#### ERR<n>ADDR can be accessed through the memory-mapped interfaces

| Component | Offset | Instance |
| --- | --- | --- |
| RAS | `0x018` + (64 * n) | ERR\<n\>ADDR |

Accessible as follows:

- When ERR\<n\>STATUS.AV == '0', the node that owns error record n implements the Common Fault Injection Model Extension, and ERRPFGF[FirstRecordOfNode(n)].AV == '1', accesses to this register are **RW**.
- When ERR\<n\>STATUS.AV == '0', accesses to this register are **UNKNOWN/WI**.
- Otherwise, accesses to this register are **RO or RW**.
