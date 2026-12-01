# CTIAPPCLEAR — CTI Application Trigger Clear register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-ctiappclear.html)

Clears the application triggers.

### Configuration

External register CTIAPPCLEAR bits [31:0] are architecturally mapped to External register [CTIAPPSET[31:0]](ext-ctiappset.md).

CTIAPPCLEAR is in the Debug power domain.

### Attributes

CTIAPPCLEAR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | APPCLEAR31 |
| `[30]` | APPCLEAR30 |
| `[29]` | APPCLEAR29 |
| `[28]` | APPCLEAR28 |
| `[27]` | APPCLEAR27 |
| `[26]` | APPCLEAR26 |
| `[25]` | APPCLEAR25 |
| `[24]` | APPCLEAR24 |
| `[23]` | APPCLEAR23 |
| `[22]` | APPCLEAR22 |
| `[21]` | APPCLEAR21 |
| `[20]` | APPCLEAR20 |
| `[19]` | APPCLEAR19 |
| `[18]` | APPCLEAR18 |
| `[17]` | APPCLEAR17 |
| `[16]` | APPCLEAR16 |
| `[15]` | APPCLEAR15 |
| `[14]` | APPCLEAR14 |
| `[13]` | APPCLEAR13 |
| `[12]` | APPCLEAR12 |
| `[11]` | APPCLEAR11 |
| `[10]` | APPCLEAR10 |
| `[9]` | APPCLEAR9 |
| `[8]` | APPCLEAR8 |
| `[7]` | APPCLEAR7 |
| `[6]` | APPCLEAR6 |
| `[5]` | APPCLEAR5 |
| `[4]` | APPCLEAR4 |
| `[3]` | APPCLEAR3 |
| `[2]` | APPCLEAR2 |
| `[1]` | APPCLEAR1 |
| `[0]` | APPCLEAR0 |

#### APPCLEAR<x>, bit [x], for x = 31 to 0

Application trigger \<x\> disable.

Writing to this bit has the following effect:

| APPCLEAR\<x\> | Meaning |
| --- | --- |
| 0b0 | No effect. |
| 0b1 | Clear corresponding application trigger to 0 and clear the corresponding channel event. |

If the ECT does not support multicycle channel events, use of CTIAPPCLEAR is deprecated and the debugger must only use [CTIAPPPULSE](ext-ctiapppulse.md).

Accessing this field has the following behavior:

- When x >= UInt(CTIDEVID.NUMCHAN), access to this field is **RAZ/WI**.
- Otherwise, access to this field is **RAZ/W1C**.

## Accessing CTIAPPCLEAR

#### CTIAPPCLEAR can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| CTI | `0x018` | CTIAPPCLEAR |

Accessible as follows:

- When SoftwareLockStatus(addrdesc), accesses to this register are **WI**.
- Otherwise, accesses to this register are **WO**.
