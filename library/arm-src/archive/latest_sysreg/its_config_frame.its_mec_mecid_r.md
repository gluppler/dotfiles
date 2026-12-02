# ITS_MEC_MECID_R — ITS MEC MECID Register for the Realm PAS

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/its_config_frame.its_mec_mecid_r.html)

ITS MEC MECID Register for the Realm PAS.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented and (ITS_IDR0.INT_DOM == '11' and ITS_IDR0.MEC == '1'). Otherwise, direct accesses to ITS_MEC_MECID_R are **RES0**.

### Attributes

ITS_MEC_MECID_R is a 32-bit register.

This register is part of the [ITS_CONFIG_FRAME](its_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:16]` | RES0 |
| `[15:0]` | MECID |

#### Bits [31:16]

Reserved, **RES0**.

#### MECID, bits [15:0]

MECID for ITS access to Realm PA space for:

- Fetches of device table entries.
- Fetches of interrupt translation table entries.

Bits above the supported MECID size, indicated in [ITS_MEC_IDR](its_config_frame.its_mec_idr.md).MECIDSIZE are **RES0**.

If MECIDSIZE is less than `0xF`, the ITS treats bits [15:MECIDSIZE+1] of this field as zero.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x01C4` from ITS_CONFIG_FRAME

- When ITS_CR0.ITSEN == '1' or ITS_CR0.IDLE == '0', accesses to this register are **RO**.
- Otherwise, accesses to this register are **RW**.
