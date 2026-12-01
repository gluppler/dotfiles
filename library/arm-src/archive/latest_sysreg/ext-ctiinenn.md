# CTIINEN<n>, n = 0 - 31 — CTI Input Trigger to Output Channel Enable registers

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-ctiinenn.html)

Enables the signaling of an event on output channels when input trigger event n is received by the CTI.

### Configuration

CTIINEN\<n\> is in the Debug power domain.

If input trigger n is not implemented or not connected, CTIINEN\<n\> is **RES0**.

### Attributes

CTIINEN\<n\> is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | INEN31 |
| `[30]` | INEN30 |
| `[29]` | INEN29 |
| `[28]` | INEN28 |
| `[27]` | INEN27 |
| `[26]` | INEN26 |
| `[25]` | INEN25 |
| `[24]` | INEN24 |
| `[23]` | INEN23 |
| `[22]` | INEN22 |
| `[21]` | INEN21 |
| `[20]` | INEN20 |
| `[19]` | INEN19 |
| `[18]` | INEN18 |
| `[17]` | INEN17 |
| `[16]` | INEN16 |
| `[15]` | INEN15 |
| `[14]` | INEN14 |
| `[13]` | INEN13 |
| `[12]` | INEN12 |
| `[11]` | INEN11 |
| `[10]` | INEN10 |
| `[9]` | INEN9 |
| `[8]` | INEN8 |
| `[7]` | INEN7 |
| `[6]` | INEN6 |
| `[5]` | INEN5 |
| `[4]` | INEN4 |
| `[3]` | INEN3 |
| `[2]` | INEN2 |
| `[1]` | INEN1 |
| `[0]` | INEN0 |

#### INEN<x>, bit [x], for x = 31 to 0

Input trigger \<n\> to output channel \<x\> enable.

| INEN\<x\> | Meaning |
| --- | --- |
| 0b0 | Input trigger \<n\> will not generate an event on output channel \<x\>. |
| 0b1 | Input trigger \<n\> will generate an event on output channel \<x\>. |

The reset behavior of this field is:

- On an External debug reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- When x >= UInt(CTIDEVID.NUMCHAN), access to this field is **RAZ/WI**.
- Otherwise, access to this field is **RW**.

## Accessing CTIINEN<n>

#### CTIINEN<n> can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| CTI | `0x020` + (4 * n) | CTIINEN\<n\> |

Accessible as follows:

- When SoftwareLockStatus(addrdesc), accesses to this register are **RO**.
- Otherwise, accesses to this register are **RW**.
