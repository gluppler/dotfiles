# IWB_WDOMAIN_STATUSR — IWB Wire Assignment Status Register for an Interrupt Domain

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/iwb_config_frame.iwb_wdomain_statusr.html)

IWB Wire Assignment Status Register for an Interrupt Domain.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented. Otherwise, direct accesses to IWB_WDOMAIN_STATUSR are **RES0**.

### Attributes

IWB_WDOMAIN_STATUSR is a 32-bit register.

This register is part of the [IWB_CONFIG_FRAME](iwb_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:1]` | RES0 |
| `[0]` | IDLE |

#### Bits [31:1]

Reserved, **RES0**.

#### IDLE, bit [0]

Tracks status of writes to IWB_WDOMAINR\<n\> on this IWB.

| IDLE | Meaning |
| --- | --- |
| 0b0 | A write to IWB_WDOMAINR\<n\> is in progress. |
| 0b1 | No write to IWB_WDOMAINR\<n\> is in progress. |

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x00C4` from IWB_CONFIG_FRAME

- When IsAccessIWBMPPAS(), accesses to this register are **RO**.
- Otherwise, accesses to this register are **RAZ/WI**.
