# IRS_IDR7 — IRS Identification Register 7

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/irs_config_frame.irs_idr7.html)

IRS Identification Register 7. Contains read-only fields with information about the minimum SPI INTID.ID value implemented on this IRS.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented. Otherwise, direct accesses to IRS_IDR7 are **RES0**.

### Attributes

IRS_IDR7 is a 32-bit register.

This register is part of the [IRS_CONFIG_FRAME](irs_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:24]` | RES0 |
| `[23:0]` | SPI_BASE |

#### Bits [31:24]

Reserved, **RES0**.

#### SPI_BASE, bits [23:0]

The minimum SPI INTID.ID implemented on this IRS.

If [IRS_IDR5](irs_config_frame.irs_idr5.md).SPI_RANGE is 0 or [IRS_IDR6](irs_config_frame.irs_idr6.md).SPI_IRS_RANGE is 0, this field is **RES0**.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x001C` from IRS_CONFIG_FRAME

Accesses to this register are **RO**.
