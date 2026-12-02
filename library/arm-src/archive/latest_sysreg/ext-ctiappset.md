# CTIAPPSET — CTI Application Trigger Set register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-ctiappset.html)

Sets the application triggers.

### Configuration

External register CTIAPPSET bits [31:0] are architecturally mapped to External register [CTIAPPCLEAR[31:0]](ext-ctiappclear.md).

CTIAPPSET is in the Debug power domain.

### Attributes

CTIAPPSET is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | APPSET31 |
| `[30]` | APPSET30 |
| `[29]` | APPSET29 |
| `[28]` | APPSET28 |
| `[27]` | APPSET27 |
| `[26]` | APPSET26 |
| `[25]` | APPSET25 |
| `[24]` | APPSET24 |
| `[23]` | APPSET23 |
| `[22]` | APPSET22 |
| `[21]` | APPSET21 |
| `[20]` | APPSET20 |
| `[19]` | APPSET19 |
| `[18]` | APPSET18 |
| `[17]` | APPSET17 |
| `[16]` | APPSET16 |
| `[15]` | APPSET15 |
| `[14]` | APPSET14 |
| `[13]` | APPSET13 |
| `[12]` | APPSET12 |
| `[11]` | APPSET11 |
| `[10]` | APPSET10 |
| `[9]` | APPSET9 |
| `[8]` | APPSET8 |
| `[7]` | APPSET7 |
| `[6]` | APPSET6 |
| `[5]` | APPSET5 |
| `[4]` | APPSET4 |
| `[3]` | APPSET3 |
| `[2]` | APPSET2 |
| `[1]` | APPSET1 |
| `[0]` | APPSET0 |

#### APPSET<x>, bit [x], for x = 31 to 0

Application trigger \<x\> enable.

| APPSET\<x\> | Meaning |
| --- | --- |
| 0b0 | Reading this means the application trigger is inactive. Writing this has no effect. |
| 0b1 | Reading this means the application trigger is active. Writing this sets the corresponding application trigger to 1 and generates a channel event. |

If the ECT does not support multicycle channel events, use of CTIAPPSET is deprecated and the debugger must only use [CTIAPPPULSE](ext-ctiapppulse.md).

The reset behavior of this field is:

- On an External debug reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- When x >= UInt(CTIDEVID.NUMCHAN), access to this field is **RAZ/WI**.
- Otherwise, access to this field is **W1S**.

## Accessing CTIAPPSET

#### CTIAPPSET can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| CTI | `0x014` | CTIAPPSET |

Accessible as follows:

- When SoftwareLockStatus(addrdesc), accesses to this register are **RO**.
- Otherwise, accesses to this register are **RW**.
