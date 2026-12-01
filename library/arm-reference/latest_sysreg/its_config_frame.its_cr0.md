# ITS_CR0 — ITS Configuration Register 0

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/its_config_frame.its_cr0.html)

ITS Configuration Register 0

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented. Otherwise, direct accesses to ITS_CR0 are **RES0**.

### Attributes

ITS_CR0 is a 32-bit register.

This register is part of the [ITS_CONFIG_FRAME](its_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:2]` | RES0 |
| `[1]` | IDLE |
| `[0]` | ITSEN |

#### Bits [31:2]

Reserved, **RES0**.

#### IDLE, bit [1]

Whether the transition between enabled and disabled states of the ITS Domain is complete.

| IDLE | Meaning |
| --- | --- |
| 0b0 | The effects of updating ITSEN are not guaranteed to have completed. |
| 0b1 | The effects of updating ITSEN have completed. |

The reset behavior of this field is:

- On a GIC reset, this field resets to `'1'`.

Access to this field is **RO**.

#### ITSEN, bit [0]

Controls if the ITS Domain is enabled and whether it can generate interrupt messages to an IRS for the Interrupt Domain.

This field is Guarded by ITS_CR0.IDLE.

| ITSEN | Meaning |
| --- | --- |
| 0b0 | Disabled. The ITS does not generate any interrupt messages for the Interrupt Domain |
| 0b1 | Enabled. The ITS may generate interrupt messages for the Interrupt Domain |

The reset behavior of this field is:

- On a GIC reset, this field resets to `'0'`.

Accessing this field has the following behavior:

- When ITS_CR0.IDLE == '0', access to this field is **RO**.
- Otherwise, access to this field is **RW**.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x0080` from ITS_CONFIG_FRAME

Accesses to this register are **RW**.
