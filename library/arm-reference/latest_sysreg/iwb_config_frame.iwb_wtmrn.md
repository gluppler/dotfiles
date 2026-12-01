# IWB_WTMR<n>, n = 0 - 2047 — IWB Wire Trigger Mode Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/iwb_config_frame.iwb_wtmrn.html)

IWB Wire Trigger Mode Register. Allows software to configure if the wire signal is level-sensitive or edge-triggered.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented. Otherwise, direct accesses to IWB_WTMR\<n\> are **RES0**.

The number of implemented IWB_WTMR\<n\> registers is IWB_IDR0.IW_RANGE + 1.

### Attributes

IWB_WTMR\<n\> is a 32-bit register.

This register is part of the [IWB_CONFIG_FRAME](iwb_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | TM31 |
| `[30]` | TM30 |
| `[29]` | TM29 |
| `[28]` | TM28 |
| `[27]` | TM27 |
| `[26]` | TM26 |
| `[25]` | TM25 |
| `[24]` | TM24 |
| `[23]` | TM23 |
| `[22]` | TM22 |
| `[21]` | TM21 |
| `[20]` | TM20 |
| `[19]` | TM19 |
| `[18]` | TM18 |
| `[17]` | TM17 |
| `[16]` | TM16 |
| `[15]` | TM15 |
| `[14]` | TM14 |
| `[13]` | TM13 |
| `[12]` | TM12 |
| `[11]` | TM11 |
| `[10]` | TM10 |
| `[9]` | TM9 |
| `[8]` | TM8 |
| `[7]` | TM7 |
| `[6]` | TM6 |
| `[5]` | TM5 |
| `[4]` | TM4 |
| `[3]` | TM3 |
| `[2]` | TM2 |
| `[1]` | TM1 |
| `[0]` | TM0 |

#### TM<x>, bit [x], for x = 31 to 0

Configures if wire ((32 * n) + x) is level-sensitive or edge-triggered.

When the wire is configured as level-sensitive, a CLEAR event is sent to the ITS when the wire signal is de-asserted, and a SET_LEVEL event is sent to the ITS when the wire signal is asserted.

When the wire is configured as edge-triggered, only SET_EDGE events are generated to the ITS and only when the wire changes from de-asserted to asserted.

When `IsWireConfigRO(n * 32 + x)` is 0, this field resets to 0.

Access to control fields for wires which are not implemented are RAZ/WI.

| TM\<x\> | Meaning |
| --- | --- |
| 0b0 | Edge-triggered |
| 0b1 | Level-sensitive |

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if any of the following are true:
  - !IsWireAccessible(n, x).
  - IsWireConfigRO((n * 32) + x).
- Otherwise, access to this field is **RW**.

## Access Instructions

When the Trigger mode of a wire is software programmable, all of the following are true:

- When accessed using the MPPAS of the IWB, all fields are RW.
- When accessed using any other PAS, a field is RW if all of the following are true:
- The wire corresponding to the field is assigned to an Interrupt Domain that is implemented by the IWB.
- The PAS corresponding to the access is same as the PAS associated with the Interrupt Domain to which the wire is assigned.

Otherwise, the field is RO for that access.

Accesses to this register use the following encodings:

Accessible at offset `0x4000 + (4 * n)` from IWB_CONFIG_FRAME

- When IWB_CR0.IDLE == '0', accesses to this register are **RO**.
- Otherwise, accesses to this register are **RW**.
