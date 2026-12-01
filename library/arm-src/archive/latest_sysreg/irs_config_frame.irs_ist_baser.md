# IRS_IST_BASER — IRS IST Base Address Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/irs_config_frame.irs_ist_baser.html)

IRS IST Base Address Register

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented and IRS_IDR2.LPI == '1'. Otherwise, direct accesses to IRS_IST_BASER are **RES0**.

The effects of a write to this register are not guaranteed to have completed before [IRS_IST_STATUSR](irs_config_frame.irs_ist_statusr.md).IDLE is 1.

### Attributes

IRS_IST_BASER is a 64-bit register.

This register is part of the [IRS_CONFIG_FRAME](irs_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:56]` | RES0 |
| `[55:6]` | ADDR |
| `[5:1]` | RES0 |
| `[0]` | VALID |

#### Bits [63:56]

Reserved, **RES0**.

#### ADDR, bits [55:6]

Bits[55:6] of the base physical address of the IST.

This field is Guarded by IRS_IST_BASER.VALID.

When [IRS_IST_CFGR](irs_config_frame.irs_ist_cfgr.md).STRUCTURE is 0, ADDR points to a linear IST and all of the following are true:

- Bits[N:0] of the resulting address are 0 where N depends on the ISTSZ and LPI_ID_BITS fields in [IRS_IST_CFGR](irs_config_frame.irs_ist_cfgr.md) as follows: N = Max(5, (ISTSZ + 1) + LPI_ID_BITS).
- This means that the level 2 ISTE array is aligned to the size of the array or to a 64-byte boundary when its size is smaller than 64 bytes.

When [IRS_IST_CFGR](irs_config_frame.irs_ist_cfgr.md).STRUCTURE is 1, ADDR points to the level 1 table in a 2-level IST and all of the following are true:

- Bits[N:0] of the resulting address are 0 where N depends on L2SZ, ISTSZ, and LPI_ID_BITS in [IRS_IST_CFGR](irs_config_frame.irs_ist_cfgr.md) as follows: N = Max(5, LPI_ID_BITS - ((10 - ISTSZ) + (2 * L2SZ)) + 2)
- This means that the level 1 IST is aligned to the size of the level 1 table or to a 64-byte boundary when its size is smaller than 64 bytes.

See 'Interrupt State Table (IST)' in Arm® Generic Interrupt Controller Architecture Specification, GIC architecture version 5 (ARM IHI 111701) for more information.

Access to any level of the IST and any additional memory accesses occurring as a result of the address in this field are performed using the PAS of the Interrupt Domain where this register is accessed.

In implementations that support fewer than 56 bits of physical address, any unimplemented upper bits are **RES0**. The number of implemented address bits is reported in [IRS_IDR0](irs_config_frame.irs_idr0.md).PA_RANGE.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

Accessing this field has the following behavior:

- When IRS_IST_BASER.VALID == '1', access to this field is **RO**.
- Otherwise, access to this field is **RW**.

#### Bits [5:1]

Reserved, **RES0**.

#### VALID, bit [0]

Whether the ADDR points to a valid IST.

| VALID | Meaning |
| --- | --- |
| 0b0 | The IST address is not valid. |
| 0b1 | The IST address is valid. |

The reset behavior of this field is:

- On a GIC reset, this field resets to `'0'`.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x0180` from IRS_CONFIG_FRAME

- When IRS_IST_STATUSR.IDLE == '0', accesses to this register are **RO**.
- Otherwise, accesses to this register are **RW**.
