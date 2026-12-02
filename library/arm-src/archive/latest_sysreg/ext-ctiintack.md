# CTIINTACK — CTI Output Trigger Acknowledge register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-ctiintack.html)

Can be used to deactivate the output triggers.

### Configuration

CTIINTACK is in the Debug power domain.

### Attributes

CTIINTACK is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | ACK31 |
| `[30]` | ACK30 |
| `[29]` | ACK29 |
| `[28]` | ACK28 |
| `[27]` | ACK27 |
| `[26]` | ACK26 |
| `[25]` | ACK25 |
| `[24]` | ACK24 |
| `[23]` | ACK23 |
| `[22]` | ACK22 |
| `[21]` | ACK21 |
| `[20]` | ACK20 |
| `[19]` | ACK19 |
| `[18]` | ACK18 |
| `[17]` | ACK17 |
| `[16]` | ACK16 |
| `[15]` | ACK15 |
| `[14]` | ACK14 |
| `[13]` | ACK13 |
| `[12]` | ACK12 |
| `[11]` | ACK11 |
| `[10]` | ACK10 |
| `[9]` | ACK9 |
| `[8]` | ACK8 |
| `[7]` | ACK7 |
| `[6]` | ACK6 |
| `[5]` | ACK5 |
| `[4]` | ACK4 |
| `[3]` | ACK3 |
| `[2]` | ACK2 |
| `[1]` | ACK1 |
| `[0]` | ACK0 |

#### ACK<n>, bit [n], for n = 31 to 0

Acknowledge for output trigger \<n\>.

If any of the following is true, writes to ACK\<n\> are ignored:

- n >= [CTIDEVID](ext-ctidevid.md).NUMTRIG, the number of implemented triggers.
- Output trigger n is not active.
- The channel mapping function output, as controlled by [CTIOUTEN\<n\>](ext-ctioutenn.md), is still active.

Otherwise, if any of the following are true, ACK\<n\> is **RES0**:

- Output trigger n is not implemented.
- Output trigger n is not connected.
- Output trigger n is self-acknowledging and does not require software acknowledge.

Otherwise, the behavior on writes to ACK\<n\> is as follows:

| ACK\<n\> | Meaning |
| --- | --- |
| 0b0 | No effect |
| 0b1 | Deactivate the trigger. |

Accessing this field has the following behavior:

- When n >= UInt(CTIDEVID.NUMTRIG), access to this field is **RAZ/WI**.
- Otherwise, access to this field is **WO/UNKNOWN**.

## Accessing CTIINTACK

A debugger must read [CTITRIGOUTSTATUS](ext-ctitrigoutstatus.md) to confirm that the output trigger has been acknowledged before generating any event that must be ordered after the write to CTIINTACK, such as a write to CTIAPPPULSE to activate another trigger.

#### CTIINTACK can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| CTI | `0x010` | CTIINTACK |

Accessible as follows:

- When SoftwareLockStatus(addrdesc), accesses to this register are **WI**.
- Otherwise, accesses to this register are **WO**.
