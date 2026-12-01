# CTICLAIMSET — CTI CLAIM Tag Set register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-cticlaimset.html)

Used by software to set CLAIM bits to 1.

### Configuration

External register CTICLAIMSET bits [31:0] are architecturally mapped to External register [CTICLAIMCLR[31:0]](ext-cticlaimclr.md).

CTICLAIMSET is in the Debug power domain.

Implementation of this register is **OPTIONAL**.

### Attributes

CTICLAIMSET is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | CLAIM31 |
| `[30]` | CLAIM30 |
| `[29]` | CLAIM29 |
| `[28]` | CLAIM28 |
| `[27]` | CLAIM27 |
| `[26]` | CLAIM26 |
| `[25]` | CLAIM25 |
| `[24]` | CLAIM24 |
| `[23]` | CLAIM23 |
| `[22]` | CLAIM22 |
| `[21]` | CLAIM21 |
| `[20]` | CLAIM20 |
| `[19]` | CLAIM19 |
| `[18]` | CLAIM18 |
| `[17]` | CLAIM17 |
| `[16]` | CLAIM16 |
| `[15]` | CLAIM15 |
| `[14]` | CLAIM14 |
| `[13]` | CLAIM13 |
| `[12]` | CLAIM12 |
| `[11]` | CLAIM11 |
| `[10]` | CLAIM10 |
| `[9]` | CLAIM9 |
| `[8]` | CLAIM8 |
| `[7]` | CLAIM7 |
| `[6]` | CLAIM6 |
| `[5]` | CLAIM5 |
| `[4]` | CLAIM4 |
| `[3]` | CLAIM3 |
| `[2]` | CLAIM2 |
| `[1]` | CLAIM1 |
| `[0]` | CLAIM0 |

#### CLAIM<m>, bit [m], for m = 31 to 0

Claim Tag Set. Indicates whether Claim Tag bit \<m\> is implemented, and is used to set Claim Tag bit \<m\> to 1.

| CLAIM\<m\> | Meaning |
| --- | --- |
| 0b0 | On a read: Claim Tag bit \<m\> is not implemented.<br>On a write: Ignored. |
| 0b1 | On a read: Claim Tag bit \<m\> is implemented.<br>On a write: Set Claim Tag bit \<m\> to 1. |

An External Debug reset clears the CLAIM tag bits to 0.

Accessing this field has the following behavior:

- When m >= NUM_CTI_CLAIM_TAGS, access to this field is **RAZ/WI**.
- Otherwise, access to this field is **RAO/W1S**.

## Accessing CTICLAIMSET

#### CTICLAIMSET can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| CTI | `0xFA0` | CTICLAIMSET |

Accessible as follows:

- When SoftwareLockStatus(addrdesc), accesses to this register are **RO**.
- Otherwise, accesses to this register are **RW**.
