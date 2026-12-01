# IRS_IDR5 — IRS Identification Register 5

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/irs_config_frame.irs_idr5.html)

IRS Identification Register 5. Contains read-only fields with information about the IRS GIC component.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented. Otherwise, direct accesses to IRS_IDR5 are **RES0**.

### Attributes

IRS_IDR5 is a 32-bit register.

This register is part of the [IRS_CONFIG_FRAME](irs_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:25]` | RES0 |
| `[24:0]` | SPI_RANGE |

#### Bits [31:25]

Reserved, **RES0**.

#### SPI_RANGE, bits [24:0]

The total number of SPIs in the system.

The maximum value reported in this field is 2^24.

The number reported in this register is the same across all Interrupt Domains and across all IRSs in a system.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x0014` from IRS_CONFIG_FRAME

Accesses to this register are **RO**.
