# CTICLAIMCLR — CTI CLAIM Tag Clear register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-cticlaimclr.html)

Used by software to read the values of the CLAIM bits, and to clear CLAIM tag bits to 0.

### Configuration

External register CTICLAIMCLR bits [31:0] are architecturally mapped to External register [CTICLAIMSET[31:0]](ext-cticlaimset.md).

CTICLAIMCLR is in the Debug power domain.

Implementation of this register is **OPTIONAL**.

### Attributes

CTICLAIMCLR is a 32-bit register.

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

Claim Tag Clear. Indicates the current status of Claim Tag bit \<m\>, and is used to clear Claim Tag bit \<m\> to 0.

| CLAIM\<m\> | Meaning |
| --- | --- |
| 0b0 | On a read: Claim Tag bit \<m\> is not set.<br>On a write: Ignored. |
| 0b1 | On a read: Claim Tag bit \<m\> is set.<br>On a write: Clear Claim tag bit \<m\> to 0. |

The number of Claim Tag bits implemented is indicated in [CTICLAIMSET](ext-cticlaimset.md).

An External Debug reset clears the CLAIM tag bits to 0.

Accessing this field has the following behavior:

- When m >= NUM_CTI_CLAIM_TAGS, access to this field is **RAZ/WI**.
- Otherwise, access to this field is **W1C**.

## Accessing CTICLAIMCLR

#### CTICLAIMCLR can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| CTI | `0xFA4` | CTICLAIMCLR |

Accessible as follows:

- When SoftwareLockStatus(addrdesc), accesses to this register are **RO**.
- Otherwise, accesses to this register are **RW**.
