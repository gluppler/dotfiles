# IWB_WRESAMPLER — IWB Wire Resample Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/iwb_config_frame.iwb_wresampler.html)

IWB Wire Resample Register.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented. Otherwise, direct accesses to IWB_WRESAMPLER are **RES0**.

### Attributes

IWB_WRESAMPLER is a 32-bit register.

This register is part of the [IWB_CONFIG_FRAME](iwb_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:16]` | RES0 |
| `[15:0]` | IWI |

#### Bits [31:16]

Reserved, **RES0**.

#### IWI, bits [15:0]

Input Wire Index. Specifies the wire to resample.

Following a write to this register, if all of the following are true, the wire is resampled:

- The access to this register is performed using the PAS associated with the Interrupt Domain that the wire is assigned to or the MPPAS of the IWB.
- The specified wire is enabled.

If the specified wire is disabled, the write to this register has no effect.

See 'IWB wire control registers' in Arm® Generic Interrupt Controller Architecture Specification, GIC architecture version 5 (ARM IHI 111701) for more information.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x00C8` from IWB_CONFIG_FRAME

- When IWB_CR0.IDLE == '0', accesses to this register are **WI**.
- Otherwise, accesses to this register are **WO**.
