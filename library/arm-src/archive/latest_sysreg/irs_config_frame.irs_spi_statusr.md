# IRS_SPI_STATUSR — IRS SPI Status Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/irs_config_frame.irs_spi_statusr.html)

IRS SPI Status Register.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented. Otherwise, direct accesses to IRS_SPI_STATUSR are **RES0**.

### Attributes

IRS_SPI_STATUSR is a 32-bit register.

This register is part of the [IRS_CONFIG_FRAME](irs_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:2]` | RES0 |
| `[1]` | V |
| `[0]` | IDLE |

#### Bits [31:2]

Reserved, **RES0**.

#### V, bit [1]

Whether the value last written to [IRS_SPI_SELR](irs_config_frame.irs_spi_selr.md) selects a valid SPI that is managed on this IRS and can be accessed in this IRS Domain.

This field is updated if and only if a write occurs to any of the following registers in this IRS Domain:

- [IRS_SPI_CFGR](irs_config_frame.irs_spi_cfgr.md)
- [IRS_SPI_SELR](irs_config_frame.irs_spi_selr.md)
- [IRS_SPI_VMR](irs_config_frame.irs_spi_vmr.md)

Following a write to any of the above registers, if this field returns 0, the write to the register has no effects other than updating the values in this register.

SPIs with INTID.ID in the range described by [IRS_IDR7](irs_config_frame.irs_idr7.md).SPI_BASE and [IRS_IDR6](irs_config_frame.irs_idr6.md).SPI_IRS_RANGE are managed on this IRS.

If the in [IRS_SPI_SELR](irs_config_frame.irs_spi_selr.md) specifies an SPI and all of the following are true, this field returns 1:

- The selected SPI is implemented.
- The selected SPI is managed by this IRS.
- The selected SPI is assigned to this IRS Domain or this IRS Domain is the EL3 IRS Domain.

Otherwise, this field returns 0.

When IDLE is 0, the value of this field is **UNKNOWN**.

| V | Meaning |
| --- | --- |
| 0b0 | The SPI selected using [IRS_SPI_SELR](irs_config_frame.irs_spi_selr.md) is not a valid SPI that is managed on this IRS and can be accessed in this IRS Domain. |
| 0b1 | The SPI selected using [IRS_SPI_SELR](irs_config_frame.irs_spi_selr.md) is a valid SPI that is managed on this IRS and can be accessed in this IRS Domain. |

This field resets to 0 to indicate that there was no write to [IRS_SPI_SELR](irs_config_frame.irs_spi_selr.md) that selected a valid SPI that is managed on this IRS since the IRS was reset.

The reset behavior of this field is:

- On a GIC reset, this field resets to `'0'`.

#### IDLE, bit [0]

Whether writes to any of the following registers have completed:

- [IRS_SPI_CFGR](irs_config_frame.irs_spi_cfgr.md)
- [IRS_SPI_DOMAINR](irs_config_frame.irs_spi_domainr.md)
- [IRS_SPI_SELR](irs_config_frame.irs_spi_selr.md)
- [IRS_SPI_VMR](irs_config_frame.irs_spi_vmr.md)

Following a write to [IRS_SPI_SELR](irs_config_frame.irs_spi_selr.md), when {IDLE, V} is {1, 1}, a read from any of the other registers returns the configuration value for the SPI.

Following a write to any of the registers listed above, on this IRS, when {IDLE, V} is {1, 1}, the effects of the write are complete.

| IDLE | Meaning |
| --- | --- |
| 0b0 | The effects of writing to the SPI selection and configuration registers are not guaranteed to have completed. |
| 0b1 | The effects of writing to the SPI selection and configuration registers have completed. |

This field resets to 1 to allow initial writes to registers Guarded by this field. Because there has been no write at reset, a reset value of 1 does not imply that any SPI has been selected.

The reset behavior of this field is:

- On a GIC reset, this field resets to `'1'`.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x0118` from IRS_CONFIG_FRAME

Accesses to this register are **RO**.
