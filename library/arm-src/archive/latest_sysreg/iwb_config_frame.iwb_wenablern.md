# IWB_WENABLER<n>, n = 0 - 2047 — IWB Wire Enable Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/iwb_config_frame.iwb_wenablern.html)

IWB Wire Enable Register. Allows software to configure if individual wires are enabled or disabled.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented. Otherwise, direct accesses to IWB_WENABLER\<n\> are **RES0**.

The number of implemented IWB_WENABLER\<n\> registers is IWB_IDR0.IW_RANGE + 1.

The effects of a write to this register are not guaranteed to have completed before IWB_WENABLE_STATUSR.IDLE is 1.

### Attributes

IWB_WENABLER\<n\> is a 32-bit register.

This register is part of the [IWB_CONFIG_FRAME](iwb_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | WEN31 |
| `[30]` | WEN30 |
| `[29]` | WEN29 |
| `[28]` | WEN28 |
| `[27]` | WEN27 |
| `[26]` | WEN26 |
| `[25]` | WEN25 |
| `[24]` | WEN24 |
| `[23]` | WEN23 |
| `[22]` | WEN22 |
| `[21]` | WEN21 |
| `[20]` | WEN20 |
| `[19]` | WEN19 |
| `[18]` | WEN18 |
| `[17]` | WEN17 |
| `[16]` | WEN16 |
| `[15]` | WEN15 |
| `[14]` | WEN14 |
| `[13]` | WEN13 |
| `[12]` | WEN12 |
| `[11]` | WEN11 |
| `[10]` | WEN10 |
| `[9]` | WEN9 |
| `[8]` | WEN8 |
| `[7]` | WEN7 |
| `[6]` | WEN6 |
| `[5]` | WEN5 |
| `[4]` | WEN4 |
| `[3]` | WEN3 |
| `[2]` | WEN2 |
| `[1]` | WEN1 |
| `[0]` | WEN0 |

#### WEN<x>, bit [x], for x = 31 to 0

Configures if wire ((32 * n) + x) is enabled or disabled.

Access to control fields for wires which are not implemented are RAZ/WI.

| WEN\<x\> | Meaning |
| --- | --- |
| 0b0 | Wire disabled |
| 0b1 | Wire enabled |

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

Accessing this field has the following behavior:

- When !IsWireAccessible(n, x), access to this field is **RAZ/WI**.
- Otherwise, access to this field is **RW**.

## Access Instructions

When accessed using the MPPAS of the IWB, all fields are RW.

When accessed using any other PAS, a field is RW if all of the following are true:

- The wire corresponding to the field is assigned to an Interrupt Domain that is implemented by the IWB.
- The PAS corresponding to the access is same as the PAS associated with the Interrupt Domain to which the wire is assigned.

Otherwise, the field is RAZ/WI for that access.

Accesses to this register use the following encodings:

Accessible at offset `0x2000 + (4 * n)` from IWB_CONFIG_FRAME

- When IWB_CR0.IDLE == '0', accesses to this register are **RO**.
- Otherwise, accesses to this register are **RW**.
