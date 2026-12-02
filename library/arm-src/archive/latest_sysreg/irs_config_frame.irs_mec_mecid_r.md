# IRS_MEC_MECID_R — IRS MEC MECID Register for the Realm PAS

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/irs_config_frame.irs_mec_mecid_r.html)

IRS MEC MECID Register for the Realm PAS.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented and (IRS_IDR0.INT_DOM == '11' and IRS_IDR0.MEC == '1'). Otherwise, direct accesses to IRS_MEC_MECID_R are **RES0**.

### Attributes

IRS_MEC_MECID_R is a 32-bit register.

This register is part of the [IRS_CONFIG_FRAME](irs_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:16]` | RES0 |
| `[15:0]` | MECID |

#### Bits [31:16]

Reserved, **RES0**.

#### MECID, bits [15:0]

MECID for IRS access to Realm PA space for:

- Accesses to physical and virtual IST entries.
- Accesses to VM table entries and VPE table entries.
- Accesses to VM descriptors and VPE descriptors.

Bits above the supported MECID size, indicated in [IRS_MEC_IDR](irs_config_frame.irs_mec_idr.md).MECIDSIZE are **RES0**.

If MECIDSIZE is less than `0xF`, the IRS treats bits [15:MECIDSIZE+1] of this field as zero.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x0344` from IRS_CONFIG_FRAME

- When IRS_IST_BASER.VALID == '1' or IRS_IST_STATUSR.IDLE == '0', accesses to this register are **RO**.
- When IRS_VMT_BASER.VALID == '1' or IRS_VMT_STATUSR.IDLE == '0', accesses to this register are **RO**.
- Otherwise, accesses to this register are **RW**.
