# IRS_VMT_BASER — IRS VM Table Base Address Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/irs_config_frame.irs_vmt_baser.html)

IRS VM Table Base Address Register

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented and IRS_IDR0.VIRT == '1'. Otherwise, direct accesses to IRS_VMT_BASER are **RES0**.

The effects of a write to this register are not guaranteed to have completed before [IRS_VMT_STATUSR](irs_config_frame.irs_vmt_statusr.md).IDLE is 1.

### Attributes

IRS_VMT_BASER is a 64-bit register.

This register is part of the [IRS_CONFIG_FRAME](irs_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:56]` | RES0 |
| `[55:3]` | ADDR |
| `[2:1]` | RES0 |
| `[0]` | VALID |

#### Bits [63:56]

Reserved, **RES0**.

#### ADDR, bits [55:3]

Bits[55:3] of the VM table base physical address.

This field is Guarded by IRS_VMT_BASER.VALID.

When [IRS_VMT_CFGR](irs_config_frame.irs_vmt_cfgr.md).STRUCTURE is 0, ADDR points to a linear VM table and all of the following are true:

- Bits[N:0] of the resulting address are 0 where N = 4 + [IRS_VMT_CFGR](irs_config_frame.irs_vmt_cfgr.md).VM_ID_BITS.
- This means that the level 2 VMTE array is aligned to the size of the array.

When [IRS_VMT_CFGR](irs_config_frame.irs_vmt_cfgr.md).STRUCTURE is 1, ADDR points to the level 1 table in a 2-level VM table and all of the following are true:

- Bits[N:0] of the resulting address are 0 where N depends on VM_ID_BITS in [IRS_VMT_CFGR](irs_config_frame.irs_vmt_cfgr.md) as follows: N = Max(2, VM_ID_BITS - 7 + 2)
- This means that the level 1 VMT is aligned to the size of the level 1 VMTE array.

Access to any level of the VM table and any additional memory accesses occurring as a result of the address in this field are performed using the PAS of the IRS Domain where this register is accessed.

In implementations that support fewer than 56 bits of physical address, any unimplemented upper bits are **RES0**. The number of implemented address bits is reported in [IRS_IDR0](irs_config_frame.irs_idr0.md).PA_RANGE.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

Accessing this field has the following behavior:

- When IRS_VMT_BASER.VALID == '1', access to this field is **RO**.
- Otherwise, access to this field is **RW**.

#### Bits [2:1]

Reserved, **RES0**.

#### VALID, bit [0]

Whether the ADDR points to a valid VM table.

| VALID | Meaning |
| --- | --- |
| 0b0 | The VM table address is not valid. |
| 0b1 | The VM table address is valid. |

The reset behavior of this field is:

- On a GIC reset, this field resets to `'0'`.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x0200` from IRS_CONFIG_FRAME

- When IRS_VMT_STATUSR.IDLE == '0', accesses to this register are **RO**.
- Otherwise, accesses to this register are **RW**.
