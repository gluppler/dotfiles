# IWB_CR0 — IWB Control Register 0

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/iwb_config_frame.iwb_cr0.html)

IWB Control Register 0.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented. Otherwise, direct accesses to IWB_CR0 are **RES0**.

### Attributes

IWB_CR0 is a 32-bit register.

This register is part of the [IWB_CONFIG_FRAME](iwb_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:2]` | RES0 |
| `[1]` | IDLE |
| `[0]` | IWBEN |

#### Bits [31:2]

Reserved, **RES0**.

#### IDLE, bit [1]

Whether the transition between enabled and disabled states of the IWB is complete.

| IDLE | Meaning |
| --- | --- |
| 0b0 | The effects of updating IWBEN are not guaranteed to have completed. |
| 0b1 | The effects of updating IWBEN have completed. |

The reset behavior of this field is:

- On a GIC reset, this field resets to `'1'`.

Access to this field is **RO**.

#### IWBEN, bit [0]

Controls if the IWB is enabled.

This field is Guarded by IWB_CR0.IDLE.

| IWBEN | Meaning |
| --- | --- |
| 0b0 | Disabled. The IWB does not generate any events its destination. |
| 0b1 | Enabled. The IWB may generate events to its destination. |

The reset behavior of this field is:

- On a GIC reset, this field resets to `'0'`.

Accessing this field has the following behavior:

- When IWB_CR0.IDLE == '0', access to this field is **RO**.
- When !IsAccessIWBMPPAS(), access to this field is **RO**.
- Otherwise, access to this field is **RW**.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x0080` from IWB_CONFIG_FRAME

Accesses to this register are **RW**.
