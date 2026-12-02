# ITS_CONFIG_FRAME — ITS configuration register frame

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/its_config_frame.html)

Contains control registers for an ITS Domain.

An ITS configuration register frame is present for each supported ITS Domain.

This register frame is accessible in the PAS associated with the ITS Domain.

It is **IMPLEMENTATION DEFINED** whether this register frame is also accessible in the MPPAS at the same address.

The base address is distinct from the base address of any other GIC register frame, including the ITS configuration register frames for other ITS Domains.

The base address is aligned to 64KB.

### Configuration

This block is present only when FEAT_GICv5_EXT is implemented.

### Attributes

ITS_CONFIG_FRAME is a block of size: 64KB

## Contents

| Offset | Name | Accessor condition | Register condition | Most permissive access |
| --- | --- | --- | --- | --- |
| `0x0000` | [ITS_IDR0](its_config_frame.its_idr0.md) | - | - | RO |
| `0x0004` | [ITS_IDR1](its_config_frame.its_idr1.md) | - | - | RO |
| `0x0008` | [ITS_IDR2](its_config_frame.its_idr2.md) | - | - | RO |
| `0x0040` | [ITS_IIDR](its_config_frame.its_iidr.md) | - | - | RO |
| `0x0044` | [ITS_AIDR](its_config_frame.its_aidr.md) | - | - | RO |
| `0x0080` | [ITS_CR0](its_config_frame.its_cr0.md) | - | - | RW |
| `0x0084` | [ITS_CR1](its_config_frame.its_cr1.md) | - | - | RW |
| `0x00C0` | [ITS_DT_BASER](its_config_frame.its_dt_baser.md) | - | - | RW |
| `0x00D0` | [ITS_DT_CFGR](its_config_frame.its_dt_cfgr.md) | - | - | RW |
| `0x0100` | [ITS_DIDR](its_config_frame.its_didr.md) | - | - | RW |
| `0x0108` | [ITS_EIDR](its_config_frame.its_eidr.md) | - | - | RW |
| `0x010C` | [ITS_INV_EVENTR](its_config_frame.its_inv_eventr.md) | - | - | WO |
| `0x0110` | [ITS_INV_DEVICER](its_config_frame.its_inv_devicer.md) | - | - | WO |
| `0x0114` | [ITS_READ_EVENTR](its_config_frame.its_read_eventr.md) | - | - | WO |
| `0x0118` | [ITS_READ_EVENT_DATAR](its_config_frame.its_read_event_datar.md) | - | - | RO |
| `0x0120` | [ITS_STATUSR](its_config_frame.its_statusr.md) | - | - | RO |
| `0x0140` | [ITS_SYNCR](its_config_frame.its_syncr.md) | - | - | WO |
| `0x0148` | [ITS_SYNC_STATUSR](its_config_frame.its_sync_statusr.md) | - | - | RO |
| `0x0180` | [ITS_GEN_EVENT_DIDR](its_config_frame.its_gen_event_didr.md) | - | - | RW |
| `0x0188` | [ITS_GEN_EVENT_EIDR](its_config_frame.its_gen_event_eidr.md) | - | - | RW |
| `0x018C` | [ITS_GEN_EVENTR](its_config_frame.its_gen_eventr.md) | - | - | WO |
| `0x0190` | [ITS_GEN_EVENT_STATUSR](its_config_frame.its_gen_event_statusr.md) | - | - | RO |
| `0x01C0` | [ITS_MEC_IDR](its_config_frame.its_mec_idr.md) | - | When ITS_IDR0.INT_DOM == '11' and ITS_IDR0.MEC == '1' | RO |
| `0x01C4` | [ITS_MEC_MECID_R](its_config_frame.its_mec_mecid_r.md) | - | When ITS_IDR0.INT_DOM == '11' and ITS_IDR0.MEC == '1' | RW |
| `0x0200` | [ITS_MPAM_IDR](its_config_frame.its_mpam_idr.md) | - | When ITS_IDR0.MPAM == '1' or ITS_IDR0.MPAM2 == '1' | RO |
| `0x0204` | [ITS_MPAM_PARTID_R](its_config_frame.its_mpam_partid_r.md) | - | When ITS_IDR0.MPAM == '1' or ITS_IDR0.MPAM2 == '1' | RW |
| `0x0240` | [ITS_SWERR_STATUSR](its_config_frame.its_swerr_statusr.md) | - | When ITS_IDR0.SWE == '1' | RW |
| `0x0248` | [ITS_SWERR_SYNDROMER0](its_config_frame.its_swerr_syndromer0.md) | - | When ITS_IDR0.SWE == '1' | RO |
| `0x0250` | [ITS_SWERR_SYNDROMER1](its_config_frame.its_swerr_syndromer1.md) | - | When ITS_IDR0.SWE == '1' | RO |
| `0x0258` | [ITS_MPAM_PMGR](its_config_frame.its_mpam_pmgr.md) | - | When ITS_IDR0.MPAM2 == '1' | RW |
| `0x0E00 + (4 * n) for n in 63:0` | - | - | - | ImplementationDefined |

Direct accesses to other offsets in this block are **RES0**.
