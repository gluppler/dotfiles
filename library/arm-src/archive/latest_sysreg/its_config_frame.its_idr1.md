# ITS_IDR1 — ITS Identification Register 1

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/its_config_frame.its_idr1.html)

ITS Identification Register 1. Contains read-only fields with information about the ITS GIC component.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented. Otherwise, direct accesses to ITS_IDR1 are **RES0**.

### Attributes

ITS_IDR1 is a 32-bit register.

This register is part of the [ITS_CONFIG_FRAME](its_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:11]` | RES0 |
| `[10:8]` | L2SZ |
| `[7]` | ITT_LEVELS |
| `[6]` | DT_LEVELS |
| `[5:0]` | DEVICEID_BITS |

#### Bits [31:11]

Reserved, **RES0**.

#### L2SZ, bits [10:8]

Supported level 2 ITS table sizes when a 2-level table structure is used.

| L2SZ | Meaning |
| --- | --- |
| 0b1xx | Level 2 DT and ITT sizes supported: 64KiB |
| 0bx1x | Level 2 DT and ITT sizes supported: 16KiB |
| 0bxx1 | Level 2 DT and ITT sizes supported: 4KiB |

Values not defined above are reserved.

When both ITT_LEVELS and DT_LEVELS are 0, this field is **RES0**.

Arm strongly recommends that the ITS supports L2SZ value `0b111`

#### ITT_LEVELS, bit [7]

Levels supported for the ITT.

| ITT_LEVELS | Meaning |
| --- | --- |
| 0b0 | Only a linear ITT structure is supported |
| 0b1 | Both a 2-level and a linear ITT structure is supported. |

#### DT_LEVELS, bit [6]

Levels supported for the device table.

| DT_LEVELS | Meaning |
| --- | --- |
| 0b0 | Only a linear device table structure is supported |
| 0b1 | Both a 2-level and a linear device table structure is supported. |

#### DEVICEID_BITS, bits [5:0]

The ITS can support translation of up to (2 ^ DEVICEID_BITS) DeviceIDs.

The maximum permitted value of this field is 32.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x0004` from ITS_CONFIG_FRAME

Accesses to this register are **RO**.
