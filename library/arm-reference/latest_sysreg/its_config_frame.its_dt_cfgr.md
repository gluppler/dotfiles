# ITS_DT_CFGR — ITS Device Table Base Address Configuration Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/its_config_frame.its_dt_cfgr.html)

ITS Device Table Base Address Configuration Register

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented. Otherwise, direct accesses to ITS_DT_CFGR are **RES0**.

### Attributes

ITS_DT_CFGR is a 32-bit register.

This register is part of the [ITS_CONFIG_FRAME](its_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:17]` | RES0 |
| `[16]` | STRUCTURE |
| `[15:8]` | RES0 |
| `[7:6]` | L2SZ |
| `[5:0]` | DEVICEID_BITS |

#### Bits [31:17]

Reserved, **RES0**.

#### STRUCTURE, bit [16]

Whether the device table uses a linear or 2-level structure.

If [ITS_IDR1](its_config_frame.its_idr1.md).DT_LEVELS is 0, this field is **RES0**.

| STRUCTURE | Meaning |
| --- | --- |
| 0b0 | A linear device table structure is used. |
| 0b1 | A 2-level device table structure is used. |

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

#### Bits [15:8]

Reserved, **RES0**.

#### L2SZ, bits [7:6]

Level 2 device table size when a 2-level device table structure is used.

| L2SZ | Meaning |
| --- | --- |
| 0b00 | A level 2 device table is maximum 4KB and resolves 9 bits of DeviceID. |
| 0b01 | A level 2 device table is maximum 16KB and resolves 11 bits of DeviceID. |
| 0b10 | A level 2 device table is maximum 64KB and resolves 13 bits of DeviceID. |

Values not defined above are reserved.

If DEVICEID_BITS <= (9 + (2 * L2SZ)) and STRUCTURE is 1, the DT consists of a single L1_DTE and a single L2_DT.

The L2_DT contains (2 ^ DEVICEID_BITS) entries.

When the value of L1_DTE.SPAN is programmed to a value larger than DEVICEID_BITS, the ITS is allowed to access memory in the range specified by L1_DTE.SPAN.

Arm recommends that STRUCTURE is 0 when DEVICEID_BITS <= (9 + (2 * L2SZ)).

When programming a reserved value or an unsupported value, the ITS behavior is **CONSTRAINED UNPREDICTABLE** to any behavior which could be achieved by programming a valid and supported value.

When STRUCTURE is 0, this field is **RES0**.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

#### DEVICEID_BITS, bits [5:0]

The number of DeviceID bits which can be translated for the accessing Security state by the ITS.

If this field is programmed to a value larger than the maximum, it is treated as having the maximum value for all other purposes than a direct read of the register. The maximum value is reported in [ITS_IDR1](its_config_frame.its_idr1.md).DEVICEID_BITS.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x00D0` from ITS_CONFIG_FRAME

- When ITS_CR0.ITSEN == '1' or ITS_CR0.IDLE == '0', accesses to this register are **RO**.
- Otherwise, accesses to this register are **RW**.
