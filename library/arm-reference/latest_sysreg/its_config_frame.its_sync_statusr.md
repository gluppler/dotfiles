# ITS_SYNC_STATUSR — ITS Synchronize Interrupt Events Status Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/its_config_frame.its_sync_statusr.html)

ITS Synchronize Interrupt Events Status Register.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented. Otherwise, direct accesses to ITS_SYNC_STATUSR are **RES0**.

### Attributes

ITS_SYNC_STATUSR is a 32-bit register.

This register is part of the [ITS_CONFIG_FRAME](its_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:1]` | RES0 |
| `[0]` | IDLE |

#### Bits [31:1]

Reserved, **RES0**.

#### IDLE, bit [0]

Whether the effects of the last write to [ITS_SYNCR](its_config_frame.its_syncr.md) have completed.

| IDLE | Meaning |
| --- | --- |
| 0b0 | The effects of writing to [ITS_SYNCR](its_config_frame.its_syncr.md) not guaranteed to have completed. |
| 0b1 | The effects of writing to [ITS_SYNCR](its_config_frame.its_syncr.md) have completed. |

The reset behavior of this field is:

- On a GIC reset, this field resets to `'1'`.

Access to this field is **RO**.

## Access Instructions

This register is read-only.

Accesses to this register use the following encodings:

Accessible at offset `0x0148` from ITS_CONFIG_FRAME

Accesses to this register are **RO**.
