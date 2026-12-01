# ITS_DT_BASER — ITS Device Table Base Address Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/its_config_frame.its_dt_baser.html)

ITS Device Table Base Address Register

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented. Otherwise, direct accesses to ITS_DT_BASER are **RES0**.

### Attributes

ITS_DT_BASER is a 64-bit register.

This register is part of the [ITS_CONFIG_FRAME](its_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:56]` | RES0 |
| `[55:3]` | ADDR |
| `[2:0]` | RES0 |

#### Bits [63:56]

Reserved, **RES0**.

#### ADDR, bits [55:3]

Bits[55:3] of the DT base physical address.

When [ITS_DT_CFGR](its_config_frame.its_dt_cfgr.md).STRUCTURE is 0, ADDR points to a linear DT and all of the following are true:

- Bits[N:0] of the resulting address are 0 where N = 2 + [ITS_DT_CFGR](its_config_frame.its_dt_cfgr.md).DEVICEID_BITS.
- This means that the level 2 DTE array is aligned to the size of the array.

When [ITS_DT_CFGR](its_config_frame.its_dt_cfgr.md).STRUCTURE is 1, ADDR points to the level 1 table in a 2-level DT and all of the following are true:

- Bits[N:0] of the resulting address are 0 where N depends on L2SZ and DEVICEID_BITS in [ITS_DT_CFGR](its_config_frame.its_dt_cfgr.md) as follows: Max(2, DEVICEID_BITS - (9 + (2 * L2SZ)) + 2)
- This means that the level 1 DT is aligned to the size of the table.

Access to any level of the DT and any additional memory accesses occurring as a result of the address in this field are performed using the PAS of the ITS Domain where this register is accessed.

In implementations that support fewer than 56 bits of physical address, any unimplemented upper bits are **RES0**. The number of implemented address bits is reported in [ITS_IDR0](its_config_frame.its_idr0.md).PA_RANGE.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

#### Bits [2:0]

Reserved, **RES0**.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x00C0` from ITS_CONFIG_FRAME

- When ITS_CR0.ITSEN == '1' or ITS_CR0.IDLE == '0', accesses to this register are **RO**.
- Otherwise, accesses to this register are **RW**.
