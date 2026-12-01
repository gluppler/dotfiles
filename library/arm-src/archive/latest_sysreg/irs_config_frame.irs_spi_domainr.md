# IRS_SPI_DOMAINR — IRS SPI Interrupt Domain Configuration Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/irs_config_frame.irs_spi_domainr.html)

IRS SPI Interrupt Domain Configuration Register.

Allows software to read and update the Interrupt Domain assignment of the SPI selected by [IRS_SPI_SELR](irs_config_frame.irs_spi_selr.md).

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented and IRS_IDR0.INT_DOM == '10'. Otherwise, direct accesses to IRS_SPI_DOMAINR are **RES0**.

The effects of a write to this register are not guaranteed to have completed before [IRS_SPI_STATUSR](irs_config_frame.irs_spi_statusr.md).IDLE is 1.

Following a write to this register, [IRS_SPI_STATUSR](irs_config_frame.irs_spi_statusr.md).V is updated.

### Attributes

IRS_SPI_DOMAINR is a 32-bit register.

This register is part of the [IRS_CONFIG_FRAME](irs_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:2]` | RES0 |
| `[1:0]` | DOMAIN |

This register is updated after a write to [IRS_SPI_SELR](irs_config_frame.irs_spi_selr.md) when [IRS_SPI_STATUSR](irs_config_frame.irs_spi_statusr.md).{V, IDLE} is {1, 1}.

#### Bits [31:2]

Reserved, **RES0**.

#### DOMAIN, bits [1:0]

Configures the Interrupt Domain associated with the SPI.

Some SPIs may be statically assigned to a Domain, in which case this field always returns the statically assigned Domain for the SPI.

To check if a SPI can be dynamically assigned to a Domain, software must read back the value in this field after attempting an update to establish if the update was successful once [IRS_SPI_STATUSR](irs_config_frame.irs_spi_statusr.md).IDLE is 1.

| DOMAIN | Meaning |
| --- | --- |
| 0b00 | Secure |
| 0b01 | Non-secure |
| 0b10 | EL3 |
| 0b11 | Realm |

Programming an Interrupt Domain not supported by the IRS results in **CONSTRAINED UNPREDICTABLE** behavior with the following options:

- The SPI behaves as if it is not assigned to any Interrupt Domain.
- The SPI is treated as being assigned to another supported Interrupt Domain for all other purposes than reading back this field

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x010C` from IRS_CONFIG_FRAME

- When IRS_SPI_STATUSR.[V,IDLE] != '11', accesses to this register are **UNKNOWN/WI**.
- Otherwise, accesses to this register are **RW**.
