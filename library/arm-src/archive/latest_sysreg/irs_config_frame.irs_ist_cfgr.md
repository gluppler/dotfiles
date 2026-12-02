# IRS_IST_CFGR — IRS IST Configuration Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/irs_config_frame.irs_ist_cfgr.html)

IRS IST Configuration Register

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented and IRS_IDR2.LPI == '1'. Otherwise, direct accesses to IRS_IST_CFGR are **RES0**.

### Attributes

IRS_IST_CFGR is a 32-bit register.

This register is part of the [IRS_CONFIG_FRAME](irs_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:17]` | RES0 |
| `[16]` | STRUCTURE |
| `[15:9]` | RES0 |
| `[8:7]` | ISTSZ |
| `[6:5]` | L2SZ |
| `[4:0]` | LPI_ID_BITS |

#### Bits [31:17]

Reserved, **RES0**.

#### STRUCTURE, bit [16]

Whether the IST uses a linear or 2-level structure.

| STRUCTURE | Meaning |
| --- | --- |
| 0b0 | A linear IST structure is used. |
| 0b1 | A 2-level IST structure is used. |

When [IRS_IDR2](irs_config_frame.irs_idr2.md).IST_LEVELS is 0, this field is **RES0**.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

#### Bits [15:9]

Reserved, **RES0**.

#### ISTSZ, bits [8:7]

The size of each level 2 ISTE.

If this field is programmed to specify a size smaller than the minimum required size or programmed to a reserved value, it is treated as having the value corresponding to the minimum required size for all other purposes than a direct read of the register.

See 'Interrupt State Table (IST)' in Arm® Generic Interrupt Controller Architecture Specification, GIC architecture version 5 (ARM IHI 111701) for more information about the minimum required size.

| ISTSZ | Meaning |
| --- | --- |
| 0b00 | The size of a level 2 ISTE is 4 bytes. |
| 0b01 | The size of a level 2 ISTE is 8 bytes. |
| 0b10 | The size of a level 2 ISTE is 16 bytes. |

All other values are reserved.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

#### L2SZ, bits [6:5]

Level 2 IST size when a 2-level IST structure is used.

| L2SZ | Meaning |
| --- | --- |
| 0b00 | The level 2 IST size is 4KB. |
| 0b01 | The level 2 IST size is 16KB. |
| 0b10 | The level 2 IST size is 64KB. |

Values not defined above are reserved.

[IRS_IDR2](irs_config_frame.irs_idr2.md).IST_L2SZ reports the supported values.

If LPI_ID_BITS <= ((10 - ISTSZ) + (2 * L2SZ)) and STRUCTURE is 1, all of the following are true:

- The IST consists of a single L1_ISTE and a single level 2 IST.
- The level 2 IST contains (2 ^ LPI_ID_BITS) entries.
- The IRS Domain is allowed to access the full level 2 IST size as specified by L2SZ.

Arm recommends that STRUCTURE is 0 when LPI_ID_BITS <= ((10 - ISTSZ) + (2 * L2SZ)).

See 'Interrupt State Table (IST)' in Arm® Generic Interrupt Controller Architecture Specification, GIC architecture version 5 (ARM IHI 111701) for more information.

If programming a reserved value or an unsupported value, the IRS Domain behavior is **CONSTRAINED UNPREDICTABLE** to any behavior which could be achieved by programming a valid and supported value.

When STRUCTURE is 0, this field is **RES0**.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

#### LPI_ID_BITS, bits [4:0]

The number of LPIs for the IRS Domain.

The IST contains 2^(LPI_ID_BITS) level 2 IST entries in total.

The minimum value for this field is [IRS_IDR2](irs_config_frame.irs_idr2.md).MIN_LPI_ID_BITS.

If programmed to a value smaller than the minimum, the field is treated as having the minimum value for all other purposes than reading back the field.

The maximum value for this field is [IRS_IDR2](irs_config_frame.irs_idr2.md).ID_BITS.

If this field is programmed to a value larger than the maximum, it is treated as having the maximum value for all other purposes than a direct read of the register. The maximum value is reported in [IRS_IDR2](irs_config_frame.irs_idr2.md).ID_BITS.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x0190` from IRS_CONFIG_FRAME

- When IRS_IST_BASER.VALID == '1' or IRS_IST_STATUSR.IDLE == '0', accesses to this register are **RO**.
- Otherwise, accesses to this register are **RW**.
