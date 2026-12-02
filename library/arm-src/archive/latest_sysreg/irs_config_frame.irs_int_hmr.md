# IRS_INT_HMR — IRS Interrupt Handling mode Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/irs_config_frame.irs_int_hmr.html)

Configures the handling mode of the interrupt selected in [IRS_INT_SELR](irs_config_frame.irs_int_selr.md).

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented and IRS_IDR0.INTCFG == '1'. Otherwise, direct accesses to IRS_INT_HMR are **RES0**.

### Attributes

IRS_INT_HMR is a 32-bit register.

This register is part of the [IRS_CONFIG_FRAME](irs_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:1]` | RES0 |
| `[0]` | HM |

#### Bits [31:1]

Reserved, **RES0**.

#### HM, bit [0]

Configures the Handling mode of the interrupt to Edge or Level.

| HM | Meaning |
| --- | --- |
| 0b0 | Edge |
| 0b1 | Level |

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x03FC` from IRS_CONFIG_FRAME

- When IRS_INT_STATUSR.[V,IDLE] != '11', accesses to this register are **UNKNOWN/WI**.
- Otherwise, accesses to this register are **WO**.
