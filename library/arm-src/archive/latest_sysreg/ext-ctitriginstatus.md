# CTITRIGINSTATUS — CTI Trigger In Status register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-ctitriginstatus.html)

Provides the status of the trigger inputs.

### Configuration

CTITRIGINSTATUS is in the Debug power domain.

### Attributes

CTITRIGINSTATUS is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | TRIN31 |
| `[30]` | TRIN30 |
| `[29]` | TRIN29 |
| `[28]` | TRIN28 |
| `[27]` | TRIN27 |
| `[26]` | TRIN26 |
| `[25]` | TRIN25 |
| `[24]` | TRIN24 |
| `[23]` | TRIN23 |
| `[22]` | TRIN22 |
| `[21]` | TRIN21 |
| `[20]` | TRIN20 |
| `[19]` | TRIN19 |
| `[18]` | TRIN18 |
| `[17]` | TRIN17 |
| `[16]` | TRIN16 |
| `[15]` | TRIN15 |
| `[14]` | TRIN14 |
| `[13]` | TRIN13 |
| `[12]` | TRIN12 |
| `[11]` | TRIN11 |
| `[10]` | TRIN10 |
| `[9]` | TRIN9 |
| `[8]` | TRIN8 |
| `[7]` | TRIN7 |
| `[6]` | TRIN6 |
| `[5]` | TRIN5 |
| `[4]` | TRIN4 |
| `[3]` | TRIN3 |
| `[2]` | TRIN2 |
| `[1]` | TRIN1 |
| `[0]` | TRIN0 |

#### TRIN<n>, bit [n], for n = 31 to 0

Trigger input \<n\> status.

| TRIN\<n\> | Meaning |
| --- | --- |
| 0b0 | Input trigger n is inactive. |
| 0b1 | Input trigger n is active. |

Not implemented and not-connected input triggers are always inactive.

It is **IMPLEMENTATION DEFINED** whether an input trigger that does not support multicycle events can be observed as active.

Accessing this field has the following behavior:

- When n >= UInt(CTIDEVID.NUMTRIG), access to this field is **RAZ/WI**.
- Otherwise, access to this field is **RO**.

## Accessing CTITRIGINSTATUS

#### CTITRIGINSTATUS can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| CTI | `0x130` | CTITRIGINSTATUS |

Accesses to this register are **RO**.
