# CTICHOUTSTATUS — CTI Channel Out Status register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-ctichoutstatus.html)

Provides the status of the ECT channel outputs from the CTI.

### Configuration

CTICHOUTSTATUS is in the Debug power domain.

### Attributes

CTICHOUTSTATUS is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | CHOUT31 |
| `[30]` | CHOUT30 |
| `[29]` | CHOUT29 |
| `[28]` | CHOUT28 |
| `[27]` | CHOUT27 |
| `[26]` | CHOUT26 |
| `[25]` | CHOUT25 |
| `[24]` | CHOUT24 |
| `[23]` | CHOUT23 |
| `[22]` | CHOUT22 |
| `[21]` | CHOUT21 |
| `[20]` | CHOUT20 |
| `[19]` | CHOUT19 |
| `[18]` | CHOUT18 |
| `[17]` | CHOUT17 |
| `[16]` | CHOUT16 |
| `[15]` | CHOUT15 |
| `[14]` | CHOUT14 |
| `[13]` | CHOUT13 |
| `[12]` | CHOUT12 |
| `[11]` | CHOUT11 |
| `[10]` | CHOUT10 |
| `[9]` | CHOUT9 |
| `[8]` | CHOUT8 |
| `[7]` | CHOUT7 |
| `[6]` | CHOUT6 |
| `[5]` | CHOUT5 |
| `[4]` | CHOUT4 |
| `[3]` | CHOUT3 |
| `[2]` | CHOUT2 |
| `[1]` | CHOUT1 |
| `[0]` | CHOUT0 |

#### CHOUT<n>, bit [n], for n = 31 to 0

Output channel \<n\> status.

| CHOUT\<n\> | Meaning |
| --- | --- |
| 0b0 | Output channel \<n\> is inactive. |
| 0b1 | Output channel \<n\> is active. |

If the ECT channels do not support multicycle events, then it is **IMPLEMENTATION DEFINED** whether an output channel can be observed as active.

> The value in CTICHOUTSTATUS is after gating by the channel gate. For more information, see [CTIGATE](ext-ctigate.md).

Accessing this field has the following behavior:

- When n >= UInt(CTIDEVID.NUMCHAN), access to this field is **RAZ/WI**.
- Otherwise, access to this field is **RO**.

## Accessing CTICHOUTSTATUS

#### CTICHOUTSTATUS can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| CTI | `0x13C` | CTICHOUTSTATUS |

Accesses to this register are **RO**.
