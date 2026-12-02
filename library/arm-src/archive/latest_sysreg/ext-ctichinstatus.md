# CTICHINSTATUS — CTI Channel In Status register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-ctichinstatus.html)

Provides the raw status of the ECT channel inputs to the CTI.

### Configuration

CTICHINSTATUS is in the Debug power domain.

### Attributes

CTICHINSTATUS is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | CHIN31 |
| `[30]` | CHIN30 |
| `[29]` | CHIN29 |
| `[28]` | CHIN28 |
| `[27]` | CHIN27 |
| `[26]` | CHIN26 |
| `[25]` | CHIN25 |
| `[24]` | CHIN24 |
| `[23]` | CHIN23 |
| `[22]` | CHIN22 |
| `[21]` | CHIN21 |
| `[20]` | CHIN20 |
| `[19]` | CHIN19 |
| `[18]` | CHIN18 |
| `[17]` | CHIN17 |
| `[16]` | CHIN16 |
| `[15]` | CHIN15 |
| `[14]` | CHIN14 |
| `[13]` | CHIN13 |
| `[12]` | CHIN12 |
| `[11]` | CHIN11 |
| `[10]` | CHIN10 |
| `[9]` | CHIN9 |
| `[8]` | CHIN8 |
| `[7]` | CHIN7 |
| `[6]` | CHIN6 |
| `[5]` | CHIN5 |
| `[4]` | CHIN4 |
| `[3]` | CHIN3 |
| `[2]` | CHIN2 |
| `[1]` | CHIN1 |
| `[0]` | CHIN0 |

#### CHIN<n>, bit [n], for n = 31 to 0

Input channel \<n\> status.

| CHIN\<n\> | Meaning |
| --- | --- |
| 0b0 | Input channel \<n\> is inactive. |
| 0b1 | Input channel \<n\> is active. |

If the ECT channels do not support multicycle events, then it is **IMPLEMENTATION DEFINED** whether an input channel can be observed as active.

Accessing this field has the following behavior:

- When n >= UInt(CTIDEVID.NUMCHAN), access to this field is **RAZ/WI**.
- Otherwise, access to this field is **RO**.

## Accessing CTICHINSTATUS

#### CTICHINSTATUS can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| CTI | `0x138` | CTICHINSTATUS |

Accesses to this register are **RO**.
