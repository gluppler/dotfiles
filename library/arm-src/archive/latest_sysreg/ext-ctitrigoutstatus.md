# CTITRIGOUTSTATUS — CTI Trigger Out Status register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-ctitrigoutstatus.html)

Provides the raw status of the trigger outputs, after processing by any **IMPLEMENTATION DEFINED** trigger interface logic. For output triggers that are self-acknowledging, this is only meaningful if the CTI implements multicycle channel events.

### Configuration

CTITRIGOUTSTATUS is in the Debug power domain.

### Attributes

CTITRIGOUTSTATUS is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | TROUT31 |
| `[30]` | TROUT30 |
| `[29]` | TROUT29 |
| `[28]` | TROUT28 |
| `[27]` | TROUT27 |
| `[26]` | TROUT26 |
| `[25]` | TROUT25 |
| `[24]` | TROUT24 |
| `[23]` | TROUT23 |
| `[22]` | TROUT22 |
| `[21]` | TROUT21 |
| `[20]` | TROUT20 |
| `[19]` | TROUT19 |
| `[18]` | TROUT18 |
| `[17]` | TROUT17 |
| `[16]` | TROUT16 |
| `[15]` | TROUT15 |
| `[14]` | TROUT14 |
| `[13]` | TROUT13 |
| `[12]` | TROUT12 |
| `[11]` | TROUT11 |
| `[10]` | TROUT10 |
| `[9]` | TROUT9 |
| `[8]` | TROUT8 |
| `[7]` | TROUT7 |
| `[6]` | TROUT6 |
| `[5]` | TROUT5 |
| `[4]` | TROUT4 |
| `[3]` | TROUT3 |
| `[2]` | TROUT2 |
| `[1]` | TROUT1 |
| `[0]` | TROUT0 |

#### TROUT<n>, bit [n], for n = 31 to 0

Trigger output \<n\> status.

If n is less than [CTIDEVID](ext-ctidevid.md).NUMTRIG, and output trigger \<n\> is implemented and connected, and either the trigger is not self-acknowledging or the CTI implements multicycle channel events, then permitted values for TROUT\<n\> are:

| TROUT\<n\> | Meaning |
| --- | --- |
| 0b0 | Output trigger n is inactive. |
| 0b1 | Output trigger n is active. |

Otherwise when n is less than [CTIDEVID](ext-ctidevid.md).NUMTRIG, it is **IMPLEMENTATION DEFINED** whether TROUT\<n\> behaves as described here or is RAZ.

Accessing this field has the following behavior:

- When n >= UInt(CTIDEVID.NUMTRIG), access to this field is **RAZ/WI**.
- Access to this field is **RAZ/WI** if all the following are true:
  - Output trigger \<n\> is not implemented or not connected or (Output trigger \<n\> is self-acknowledging and CTI does not implement multicycle channel events).
  - an implementation implements TROUT\<n\>.
- Otherwise, access to this field is **RO**.

## Accessing CTITRIGOUTSTATUS

#### CTITRIGOUTSTATUS can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| CTI | `0x134` | CTITRIGOUTSTATUS |

Accesses to this register are **RO**.
