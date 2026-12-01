# IRS_IDR6 — IRS Identification Register 6

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/irs_config_frame.irs_idr6.html)

IRS Identification Register 6. Contains read-only fields with information about the range of SPI INTIDs managed by this IRS.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented. Otherwise, direct accesses to IRS_IDR6 are **RES0**.

### Attributes

IRS_IDR6 is a 32-bit register.

This register is part of the [IRS_CONFIG_FRAME](irs_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:25]` | RES0 |
| `[24:0]` | SPI_IRS_RANGE |

#### Bits [31:25]

Reserved, **RES0**.

#### SPI_IRS_RANGE, bits [24:0]

The number of SPI INTID.ID managed on this IRS.

The value reported in this field is less than or equal to the value reported in [IRS_IDR5](irs_config_frame.irs_idr5.md).SPI_RANGE.

If [IRS_IDR5](irs_config_frame.irs_idr5.md).SPI_RANGE is 0, this field is **RES0**.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x0018` from IRS_CONFIG_FRAME

Accesses to this register are **RO**.
