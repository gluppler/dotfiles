# IRS_SPI_RESAMPLER — IRS SPI Resample Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/irs_config_frame.irs_spi_resampler.html)

IRS SPI Resample Register.

Resample an SPI signal.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented. Otherwise, direct accesses to IRS_SPI_RESAMPLER are **RES0**.

### Attributes

IRS_SPI_RESAMPLER is a 32-bit register.

This register is part of the [IRS_CONFIG_FRAME](irs_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:24]` | RES0 |
| `[23:0]` | SPI_ID |

This register allows resampling an SPI.

#### Bits [31:24]

Reserved, **RES0**.

#### SPI_ID, bits [23:0]

SPI INTID.ID of the SPI to resample.

Following a write to this register, if all of the following are true, the SPI is resampled:

- The SPI is managed on this IRS.
- The SPI can be accessed in this IRS Domain.

Otherwise, the write to this register has no effect.

See 'Physical SPIs' in Arm® Generic Interrupt Controller Architecture Specification, GIC architecture version 5 (ARM IHI 111701) for more information.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x0110` from IRS_CONFIG_FRAME

Accesses to this register are **WO**.
