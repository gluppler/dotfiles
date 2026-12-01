# ITS_STATUSR — ITS Status Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/its_config_frame.its_statusr.html)

ITS Status Register.

Reports whether the effects of the last write to all of the following registers are complete:

- [ITS_INV_DEVICER](its_config_frame.its_inv_devicer.md).
- [ITS_INV_EVENTR](its_config_frame.its_inv_eventr.md).
- [ITS_READ_EVENTR](its_config_frame.its_read_eventr.md).

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented. Otherwise, direct accesses to ITS_STATUSR are **RES0**.

### Attributes

ITS_STATUSR is a 32-bit register.

This register is part of the [ITS_CONFIG_FRAME](its_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:1]` | RES0 |
| `[0]` | IDLE |

#### Bits [31:1]

Reserved, **RES0**.

#### IDLE, bit [0]

Reports the status of the last write to all of the following registers:

- [ITS_INV_DEVICER](its_config_frame.its_inv_devicer.md).
- [ITS_INV_EVENTR](its_config_frame.its_inv_eventr.md).
- [ITS_READ_EVENTR](its_config_frame.its_read_eventr.md).

| IDLE | Meaning |
| --- | --- |
| 0b0 | The effects of the last write are not guaranteed to be complete. |
| 0b1 | The effects of the last write are guaranteed to be complete. |

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

Access to this field is **RO**.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x0120` from ITS_CONFIG_FRAME

Accesses to this register are **RO**.
