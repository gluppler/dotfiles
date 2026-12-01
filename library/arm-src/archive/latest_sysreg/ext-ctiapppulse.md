# CTIAPPPULSE — CTI Application Pulse register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-ctiapppulse.html)

Causes event pulses to be generated on ECT channels.

### Configuration

CTIAPPPULSE is in the Debug power domain.

### Attributes

CTIAPPPULSE is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | APPPULSE31 |
| `[30]` | APPPULSE30 |
| `[29]` | APPPULSE29 |
| `[28]` | APPPULSE28 |
| `[27]` | APPPULSE27 |
| `[26]` | APPPULSE26 |
| `[25]` | APPPULSE25 |
| `[24]` | APPPULSE24 |
| `[23]` | APPPULSE23 |
| `[22]` | APPPULSE22 |
| `[21]` | APPPULSE21 |
| `[20]` | APPPULSE20 |
| `[19]` | APPPULSE19 |
| `[18]` | APPPULSE18 |
| `[17]` | APPPULSE17 |
| `[16]` | APPPULSE16 |
| `[15]` | APPPULSE15 |
| `[14]` | APPPULSE14 |
| `[13]` | APPPULSE13 |
| `[12]` | APPPULSE12 |
| `[11]` | APPPULSE11 |
| `[10]` | APPPULSE10 |
| `[9]` | APPPULSE9 |
| `[8]` | APPPULSE8 |
| `[7]` | APPPULSE7 |
| `[6]` | APPPULSE6 |
| `[5]` | APPPULSE5 |
| `[4]` | APPPULSE4 |
| `[3]` | APPPULSE3 |
| `[2]` | APPPULSE2 |
| `[1]` | APPPULSE1 |
| `[0]` | APPPULSE0 |

#### APPPULSE<x>, bit [x], for x = 31 to 0

Generate event pulse on ECT channel \<x\>.

| APPPULSE\<x\> | Meaning |
| --- | --- |
| 0b0 | No effect. |
| 0b1 | Channel \<x\> event pulse generated. |

> - The CTIAPPPULSE operation does not affect the state of the application trigger. If the channel is active, either because of an earlier event or from the application trigger, then the value written to CTIAPPPULSE might have no effect.
> - Multiple pulse events that occur close together might be merged into a single pulse event.

Accessing this field has the following behavior:

- When x >= UInt(CTIDEVID.NUMCHAN), access to this field is **RAZ/WI**.
- Otherwise, access to this field is **WO/UNKNOWN**.

## Accessing CTIAPPPULSE

It is **CONSTRAINED UNPREDICTABLE** whether a write to CTIAPPPULSE generates an event on a channel if CTICONTROL.GLBEN is 0.

#### CTIAPPPULSE can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| CTI | `0x01C` | CTIAPPPULSE |

Accessible as follows:

- When SoftwareLockStatus(addrdesc), accesses to this register are **WI**.
- Otherwise, accesses to this register are **WO**.
