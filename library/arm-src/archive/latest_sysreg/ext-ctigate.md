# CTIGATE — CTI Channel Gate Enable register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-ctigate.html)

Determines whether events on channels propagate through the CTM to other ECT components, or from the CTM into the CTI.

### Configuration

CTIGATE is in the Debug power domain.

### Attributes

CTIGATE is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | GATE31 |
| `[30]` | GATE30 |
| `[29]` | GATE29 |
| `[28]` | GATE28 |
| `[27]` | GATE27 |
| `[26]` | GATE26 |
| `[25]` | GATE25 |
| `[24]` | GATE24 |
| `[23]` | GATE23 |
| `[22]` | GATE22 |
| `[21]` | GATE21 |
| `[20]` | GATE20 |
| `[19]` | GATE19 |
| `[18]` | GATE18 |
| `[17]` | GATE17 |
| `[16]` | GATE16 |
| `[15]` | GATE15 |
| `[14]` | GATE14 |
| `[13]` | GATE13 |
| `[12]` | GATE12 |
| `[11]` | GATE11 |
| `[10]` | GATE10 |
| `[9]` | GATE9 |
| `[8]` | GATE8 |
| `[7]` | GATE7 |
| `[6]` | GATE6 |
| `[5]` | GATE5 |
| `[4]` | GATE4 |
| `[3]` | GATE3 |
| `[2]` | GATE2 |
| `[1]` | GATE1 |
| `[0]` | GATE0 |

#### GATE<x>, bit [x], for x = 31 to 0

Channel \<x\> gate enable.

| GATE\<x\> | Meaning |
| --- | --- |
| 0b0 | Disable output and, if [CTIDEVID](ext-ctidevid.md).INOUT == `0b01`, input channel \<x\> propagation. |
| 0b1 | Enable output and, if [CTIDEVID](ext-ctidevid.md).INOUT == `0b01`, input channel \<x\> propagation. |

If GATE\<x\> is set to 0, no new events will be propagated to the ECT, and if the ECT supports multicycle channel events any existing output channel events will be terminated.

The reset behavior of this field is:

- On an External debug reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- When x >= UInt(CTIDEVID.NUMCHAN), access to this field is **RAZ/WI**.
- Otherwise, access to this field is **RW**.

## Accessing CTIGATE

#### CTIGATE can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| CTI | `0x140` | CTIGATE |

Accessible as follows:

- When SoftwareLockStatus(addrdesc), accesses to this register are **RO**.
- Otherwise, accesses to this register are **RW**.
