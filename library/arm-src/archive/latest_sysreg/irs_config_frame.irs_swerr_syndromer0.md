# IRS_SWERR_SYNDROMER0 — IRS Software Error Syndrome Register 0

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/irs_config_frame.irs_swerr_syndromer0.html)

IRS Software Error Syndrome Register 0. Records IRS specific software error syndrome information.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented and IRS_IDR0.SWE == '1'. Otherwise, direct accesses to IRS_SWERR_SYNDROMER0 are **RES0**.

### Attributes

IRS_SWERR_SYNDROMER0 is a 64-bit register.

This register is part of the [IRS_CONFIG_FRAME](irs_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63]` | VIRTUAL |
| `[62:60]` | TYPE |
| `[59:56]` | RES0 |
| `[55:32]` | ID |
| `[31:16]` | RES0 |
| `[15:0]` | VM_ID |

#### VIRTUAL, bit [63]

Specifies whether the error syndrome information is for a physical or virtual interrupt.

| VIRTUAL | Meaning |
| --- | --- |
| 0b0 | The error syndrome information is for a physical interrupt |
| 0b1 | The error syndrome information is for a virtual interrupt |

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

#### TYPE, bits [62:60]

The type of the interrupt for which an error was detected.

| TYPE | Meaning |
| --- | --- |
| 0b010 | LPI |
| 0b011 | SPI |

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

#### Bits [59:56]

Reserved, **RES0**.

#### ID, bits [55:32]

ID of the interrupt for which an error was detected.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

#### Bits [31:16]

Reserved, **RES0**.

#### VM_ID, bits [15:0]

Bits[15:0] of the VM ID of the virtual interrupt that could not be routed by the IRS as described below.

- For a virtual LPI, this is the VM ID specified in the incoming interrupt event.
- For a virtual SPI, this is the VM ID to which the virtual SPI was assigned.

When VIRTUAL is 0, this field is **RES0**.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x03C8` from IRS_CONFIG_FRAME

- When IRS_SWERR_STATUSR.V == '1' and IRS_SWERR_STATUSR.S0V == '1', accesses to this register are **RO**.
- Otherwise, accesses to this register are **UNKNOWN/WI**.
