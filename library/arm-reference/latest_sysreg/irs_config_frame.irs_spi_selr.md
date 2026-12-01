# IRS_SPI_SELR — IRS SPI Selection Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/irs_config_frame.irs_spi_selr.html)

IRS SPI Selection Register.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented. Otherwise, direct accesses to IRS_SPI_SELR are **RES0**.

The effects of a write to this register are not guaranteed to have completed before [IRS_SPI_STATUSR](irs_config_frame.irs_spi_statusr.md).IDLE is 1.

### Attributes

IRS_SPI_SELR is a 32-bit register.

This register is part of the [IRS_CONFIG_FRAME](irs_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:24]` | RES0 |
| `[23:0]` | ID |

#### Bits [31:24]

Reserved, **RES0**.

#### ID, bits [23:0]

Selects the SPI that the following registers access:

- [IRS_SPI_CFGR](irs_config_frame.irs_spi_cfgr.md)
- [IRS_SPI_DOMAINR](irs_config_frame.irs_spi_domainr.md)
- [IRS_SPI_VMR](irs_config_frame.irs_spi_vmr.md)

Only implemented SPIs with INTID.ID in the range from [IRS_IDR7](irs_config_frame.irs_idr7.md).SPI_BASE to ([IRS_IDR7](irs_config_frame.irs_idr7.md).SPI_BASE + [IRS_IDR6](irs_config_frame.irs_idr6.md).SPI_IRS_RANGE - 1) may be selected.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x0108` from IRS_CONFIG_FRAME

- When IRS_SPI_STATUSR.IDLE == '0', accesses to this register are **WI**.
- Otherwise, accesses to this register are **WO**.
