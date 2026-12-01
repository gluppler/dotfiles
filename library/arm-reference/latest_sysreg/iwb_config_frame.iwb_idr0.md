# IWB_IDR0 — IWB ID register 0

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/iwb_config_frame.iwb_idr0.html)

IWB ID register 0. Contains read-only fields with information about the IWB GIC component.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented. Otherwise, direct accesses to IWB_IDR0 are **RES0**.

### Attributes

IWB_IDR0 is a 32-bit register.

This register is part of the [IWB_CONFIG_FRAME](iwb_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:15]` | RES0 |
| `[14:11]` | INT_DOMS |
| `[10:0]` | IW_RANGE |

#### Bits [31:15]

Reserved, **RES0**.

#### INT_DOMS, bits [14:11]

The Interrupt Domains supported by the IWB.

| INT_DOMS | Meaning |
| --- | --- |
| 0b0001 | Only the Secure Interrupt Domain is supported |
| 0b0010 | Only the Non-secure Interrupt Domain is supported |
| 0b0111 | The EL3, Secure and Non-secure Interrupt Domains are supported |
| 0b1110 | The EL3, Realm, and Non-secure Interrupt Domains are supported |
| 0b1111 | The EL3, Realm, Secure, and Non-secure Interrupt Domains are supported |

All values not listed are reserved.

#### IW_RANGE, bits [10:0]

Indicates the number of implemented wire control registers.

The number is reported as the highest numbered wire control field as multiple of 32 minus one.

For example:

- A value of 0 means that the IWB supports register accesses to control wires 0-31
- A value of 1 means that the IWB supports register accesses to control wires 0-63
- ...and so on until 0-65535.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x0000` from IWB_CONFIG_FRAME

Accesses to this register are **RO**.
