# IRS_IST_STATUSR — IRS Physical IST Management Status Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/irs_config_frame.irs_ist_statusr.html)

IRS Physical IST Management Status Register.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented and IRS_IDR2.LPI == '1'. Otherwise, direct accesses to IRS_IST_STATUSR are **RES0**.

### Attributes

IRS_IST_STATUSR is a 32-bit register.

This register is part of the [IRS_CONFIG_FRAME](irs_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:1]` | RES0 |
| `[0]` | IDLE |

#### Bits [31:1]

Reserved, **RES0**.

#### IDLE, bit [0]

Whether the effects of any of the following writes are complete:

- A write that updates [IRS_IST_BASER](irs_config_frame.irs_ist_baser.md).VALID.
- A write to [IRS_MAP_L2_ISTR](irs_config_frame.irs_map_l2_istr.md).ID.

| IDLE | Meaning |
| --- | --- |
| 0b0 | The effects of the write are not complete. |
| 0b1 | The effects of the write are complete. |

The reset behavior of this field is:

- On a GIC reset, this field resets to `'1'`.

Access to this field is **RO**.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x0194` from IRS_CONFIG_FRAME

Accesses to this register are **RO**.
