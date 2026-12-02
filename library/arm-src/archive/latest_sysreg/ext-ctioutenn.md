# CTIOUTEN<n>, n = 0 - 31 — CTI Input Channel to Output Trigger Enable registers

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-ctioutenn.html)

Defines which input channels generate output trigger n.

### Configuration

CTIOUTEN\<n\> is in the Debug power domain.

If output trigger n is not implemented or not connected, CTIOUTEN\<n\> is **RES0**.

### Attributes

CTIOUTEN\<n\> is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | OUTEN31 |
| `[30]` | OUTEN30 |
| `[29]` | OUTEN29 |
| `[28]` | OUTEN28 |
| `[27]` | OUTEN27 |
| `[26]` | OUTEN26 |
| `[25]` | OUTEN25 |
| `[24]` | OUTEN24 |
| `[23]` | OUTEN23 |
| `[22]` | OUTEN22 |
| `[21]` | OUTEN21 |
| `[20]` | OUTEN20 |
| `[19]` | OUTEN19 |
| `[18]` | OUTEN18 |
| `[17]` | OUTEN17 |
| `[16]` | OUTEN16 |
| `[15]` | OUTEN15 |
| `[14]` | OUTEN14 |
| `[13]` | OUTEN13 |
| `[12]` | OUTEN12 |
| `[11]` | OUTEN11 |
| `[10]` | OUTEN10 |
| `[9]` | OUTEN9 |
| `[8]` | OUTEN8 |
| `[7]` | OUTEN7 |
| `[6]` | OUTEN6 |
| `[5]` | OUTEN5 |
| `[4]` | OUTEN4 |
| `[3]` | OUTEN3 |
| `[2]` | OUTEN2 |
| `[1]` | OUTEN1 |
| `[0]` | OUTEN0 |

#### OUTEN<x>, bit [x], for x = 31 to 0

Input channel \<x\> to output trigger \<n\> enable.

| OUTEN\<x\> | Meaning |
| --- | --- |
| 0b0 | An event on input channel \<x\> will not cause output trigger \<n\> to be asserted. |
| 0b1 | An event on input channel \<x\> will cause output trigger \<n\> to be asserted. |

The reset behavior of this field is:

- On an External debug reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- When x >= UInt(CTIDEVID.NUMCHAN), access to this field is **RAZ/WI**.
- Otherwise, access to this field is **RW**.

## Accessing CTIOUTEN<n>

#### CTIOUTEN<n> can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| CTI | `0x0A0` + (4 * n) | CTIOUTEN\<n\> |

Accessible as follows:

- When SoftwareLockStatus(addrdesc), accesses to this register are **RO**.
- Otherwise, accesses to this register are **RW**.
