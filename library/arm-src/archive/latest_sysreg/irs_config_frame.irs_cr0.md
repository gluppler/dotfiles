# IRS_CR0 — IRS Control Register 0

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/irs_config_frame.irs_cr0.html)

IRS Control Register 0.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented. Otherwise, direct accesses to IRS_CR0 are **RES0**.

### Attributes

IRS_CR0 is a 32-bit register.

This register is part of the [IRS_CONFIG_FRAME](irs_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:2]` | RES0 |
| `[1]` | IDLE |
| `[0]` | IRSEN |

#### Bits [31:2]

Reserved, **RES0**.

#### IDLE, bit [1]

Whether the transition between enabled and disabled states of the IRS for the Interrupt Domain is complete.

| IDLE | Meaning |
| --- | --- |
| 0b0 | The effects of updating IRSEN are not guaranteed to have completed. |
| 0b1 | The effects of updating IRSEN are have completed. |

The reset behavior of this field is:

- On a GIC reset, this field resets to `'1'`.

Access to this field is **RO**.

#### IRSEN, bit [0]

Controls whether the IRS Forwards and Recalls candidate HPPIs to PEs for the Interrupt Domain.

This field is Guarded by IRS_CR0.IDLE.

| IRSEN | Meaning |
| --- | --- |
| 0b0 | The IRS is disabled for the Interrupt Domain. |
| 0b1 | The IRS is enabled for the Interrupt Domain. |

The reset behavior of this field is:

- On a GIC reset, this field resets to `'0'`.

Accessing this field has the following behavior:

- When IRS_CR0.IDLE == '0', access to this field is **RO**.
- Otherwise, access to this field is **RW**.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x0080` from IRS_CONFIG_FRAME

Accesses to this register are **RW**.
