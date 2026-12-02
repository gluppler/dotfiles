# IRS_CONFIG_FRAME — IRS configuration register frame

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/irs_config_frame.html)

Contains control registers for an IRS for an Interrupt Domain.

An IRS configuration register frame is present for each supported Interrupt Domain on each IRS.

This register frame is accessible in the PAS associated with the Interrupt Domain.

It is **IMPLEMENTATION DEFINED** whether this register frame is also accessible in the MPPAS at the same address.

The base address is distinct from the base address of any other GIC register frame, including the configuration register frames for other Interrupt Domains on all IRSs.

The base address is aligned to 64KB.

### Configuration

This block is present only when FEAT_GICv5_EXT is implemented.

### Attributes

IRS_CONFIG_FRAME is a block of size: 64KB

## Contents

| Offset | Name | Accessor condition | Register condition | Most permissive access |
| --- | --- | --- | --- | --- |
| `0x0000` | [IRS_IDR0](irs_config_frame.irs_idr0.md) | - | - | RO |
| `0x0004` | [IRS_IDR1](irs_config_frame.irs_idr1.md) | - | - | RO |
| `0x0008` | [IRS_IDR2](irs_config_frame.irs_idr2.md) | - | - | RO |
| `0x000C` | [IRS_IDR3](irs_config_frame.irs_idr3.md) | - | - | RO |
| `0x0010` | [IRS_IDR4](irs_config_frame.irs_idr4.md) | - | - | RO |
| `0x0014` | [IRS_IDR5](irs_config_frame.irs_idr5.md) | - | - | RO |
| `0x0018` | [IRS_IDR6](irs_config_frame.irs_idr6.md) | - | - | RO |
| `0x001C` | [IRS_IDR7](irs_config_frame.irs_idr7.md) | - | - | RO |
| `0x0040` | [IRS_IIDR](irs_config_frame.irs_iidr.md) | - | - | RO |
| `0x0044` | [IRS_AIDR](irs_config_frame.irs_aidr.md) | - | - | RO |
| `0x0080` | [IRS_CR0](irs_config_frame.irs_cr0.md) | - | - | RW |
| `0x0084` | [IRS_CR1](irs_config_frame.irs_cr1.md) | - | - | RW |
| `0x00C0` | [IRS_SYNCR](irs_config_frame.irs_syncr.md) | - | - | WO |
| `0x00C4` | [IRS_SYNC_STATUSR](irs_config_frame.irs_sync_statusr.md) | - | - | RO |
| `0x0100` | [IRS_SPI_VMR](irs_config_frame.irs_spi_vmr.md) | - | When IRS_IDR0.VIRT == '1' | RW |
| `0x0108` | [IRS_SPI_SELR](irs_config_frame.irs_spi_selr.md) | - | - | WO |
| `0x010C` | [IRS_SPI_DOMAINR](irs_config_frame.irs_spi_domainr.md) | - | When IRS_IDR0.INT_DOM == '10' | RW |
| `0x0110` | [IRS_SPI_RESAMPLER](irs_config_frame.irs_spi_resampler.md) | - | - | WO |
| `0x0114` | [IRS_SPI_CFGR](irs_config_frame.irs_spi_cfgr.md) | - | - | RW |
| `0x0118` | [IRS_SPI_STATUSR](irs_config_frame.irs_spi_statusr.md) | - | - | RO |
| `0x0140` | [IRS_PE_SELR](irs_config_frame.irs_pe_selr.md) | - | - | WO |
| `0x0144` | [IRS_PE_STATUSR](irs_config_frame.irs_pe_statusr.md) | - | - | RO |
| `0x0148` | [IRS_PE_CR0](irs_config_frame.irs_pe_cr0.md) | - | - | RW |
| `0x0180` | [IRS_IST_BASER](irs_config_frame.irs_ist_baser.md) | - | When IRS_IDR2.LPI == '1' | RW |
| `0x0190` | [IRS_IST_CFGR](irs_config_frame.irs_ist_cfgr.md) | - | When IRS_IDR2.LPI == '1' | RW |
| `0x0194` | [IRS_IST_STATUSR](irs_config_frame.irs_ist_statusr.md) | - | When IRS_IDR2.LPI == '1' | RO |
| `0x01C0` | [IRS_MAP_L2_ISTR](irs_config_frame.irs_map_l2_istr.md) | - | When IRS_IDR2.LPI == '1' | WO |
| `0x0200` | [IRS_VMT_BASER](irs_config_frame.irs_vmt_baser.md) | - | When IRS_IDR0.VIRT == '1' | RW |
| `0x0210` | [IRS_VMT_CFGR](irs_config_frame.irs_vmt_cfgr.md) | - | When IRS_IDR0.VIRT == '1' | RW |
| `0x0214` | [IRS_VMT_STATUSR](irs_config_frame.irs_vmt_statusr.md) | - | When IRS_IDR0.VIRT == '1' | RO |
| `0x0240` | [IRS_VPE_SELR](irs_config_frame.irs_vpe_selr.md) | - | When IRS_IDR0.VIRT == '1' | RW |
| `0x0248` | [IRS_VPE_DBR](irs_config_frame.irs_vpe_dbr.md) | - | When IRS_IDR0.VIRT == '1' | RW |
| `0x0250` | [IRS_VPE_HPPIR](irs_config_frame.irs_vpe_hppir.md) | - | When IRS_IDR0.VIRT == '1' | RO |
| `0x0258` | [IRS_VPE_CR0](irs_config_frame.irs_vpe_cr0.md) | - | When IRS_IDR0.VIRT == '1' | RW |
| `0x025C` | [IRS_VPE_STATUSR](irs_config_frame.irs_vpe_statusr.md) | - | When IRS_IDR0.VIRT == '1' | RO |
| `0x0280` | [IRS_VM_DBR](irs_config_frame.irs_vm_dbr.md) | - | When IRS_IDR0.VIRT == '1' and IRS_IDR0.VIRT_ONE_N == '1' | RW |
| `0x0288` | [IRS_VM_SELR](irs_config_frame.irs_vm_selr.md) | - | When IRS_IDR0.VIRT == '1' and IRS_IDR0.VIRT_ONE_N == '1' | WO |
| `0x028C` | [IRS_VM_STATUSR](irs_config_frame.irs_vm_statusr.md) | - | When IRS_IDR0.VIRT == '1' and IRS_IDR0.VIRT_ONE_N == '1' | RO |
| `0x02C0` | [IRS_VMAP_L2_VMTR](irs_config_frame.irs_vmap_l2_vmtr.md) | - | When IRS_IDR0.VIRT == '1' | RW |
| `0x02C8` | [IRS_VMAP_VMR](irs_config_frame.irs_vmap_vmr.md) | - | When IRS_IDR0.VIRT == '1' | RW |
| `0x02D0` | [IRS_VMAP_VISTR](irs_config_frame.irs_vmap_vistr.md) | - | When IRS_IDR0.VIRT == '1' | RW |
| `0x02D8` | [IRS_VMAP_L2_VISTR](irs_config_frame.irs_vmap_l2_vistr.md) | - | When IRS_IDR0.VIRT == '1' | RW |
| `0x02E0` | [IRS_VMAP_VPER](irs_config_frame.irs_vmap_vper.md) | - | When IRS_IDR0.VIRT == '1' | RW |
| `0x0300` | [IRS_SAVE_VMR](irs_config_frame.irs_save_vmr.md) | - | When IRS_IDR0.VIRT == '1' | RW |
| `0x0308` | [IRS_SAVE_VM_STATUSR](irs_config_frame.irs_save_vm_statusr.md) | - | When IRS_IDR0.VIRT == '1' | RO |
| `0x0340` | [IRS_MEC_IDR](irs_config_frame.irs_mec_idr.md) | - | When IRS_IDR0.INT_DOM == '11' and IRS_IDR0.MEC == '1' | RO |
| `0x0344` | [IRS_MEC_MECID_R](irs_config_frame.irs_mec_mecid_r.md) | - | When IRS_IDR0.INT_DOM == '11' and IRS_IDR0.MEC == '1' | RW |
| `0x0380` | [IRS_MPAM_IDR](irs_config_frame.irs_mpam_idr.md) | - | When IRS_IDR0.MPAM == '1' or IRS_IDR0.MPAM2 == '1' | RO |
| `0x0384` | [IRS_MPAM_PARTID_R](irs_config_frame.irs_mpam_partid_r.md) | - | When IRS_IDR0.MPAM == '1' or IRS_IDR0.MPAM2 == '1' | RW |
| `0x0388` | [IRS_MPAM_PMGR](irs_config_frame.irs_mpam_pmgr.md) | - | When IRS_IDR0.MPAM2 == '1' | RW |
| `0x03C0` | [IRS_SWERR_STATUSR](irs_config_frame.irs_swerr_statusr.md) | - | When IRS_IDR0.SWE == '1' | RW |
| `0x03C8` | [IRS_SWERR_SYNDROMER0](irs_config_frame.irs_swerr_syndromer0.md) | - | When IRS_IDR0.SWE == '1' | RO |
| `0x03D0` | [IRS_SWERR_SYNDROMER1](irs_config_frame.irs_swerr_syndromer1.md) | - | When IRS_IDR0.SWE == '1' | RO |
| `0x03D8` | [IRS_INT_SELR](irs_config_frame.irs_int_selr.md) | - | When IRS_IDR0.INTCFG == '1' | RW |
| `0x03E0` | [IRS_INT_STATUSR](irs_config_frame.irs_int_statusr.md) | - | When IRS_IDR0.INTCFG == '1' | RO |
| `0x03E8` | [IRS_INT_CFGR](irs_config_frame.irs_int_cfgr.md) | - | When IRS_IDR0.INTCFG == '1' | RO |
| `0x03F0` | [IRS_INT_ENABLER](irs_config_frame.irs_int_enabler.md) | - | When IRS_IDR0.INTCFG == '1' | WO |
| `0x03F4` | [IRS_INT_PENDINGR](irs_config_frame.irs_int_pendingr.md) | - | When IRS_IDR0.INTCFG == '1' | WO |
| `0x03F8` | [IRS_INT_CACTIVER](irs_config_frame.irs_int_cactiver.md) | - | When IRS_IDR0.INTCFG == '1' | WO |
| `0x03FC` | [IRS_INT_HMR](irs_config_frame.irs_int_hmr.md) | - | When IRS_IDR0.INTCFG == '1' | WO |
| `0x0400` | [IRS_INT_PRIORITYR](irs_config_frame.irs_int_priorityr.md) | - | When IRS_IDR0.INTCFG == '1' | WO |
| `0x0404` | [IRS_INT_IAFFIDR](irs_config_frame.irs_int_iaffidr.md) | - | When IRS_IDR0.INTCFG == '1' | WO |
| `0x0E00 + (4 * n) for n in 63:0` | - | - | - | ImplementationDefined |

Direct accesses to other offsets in this block are **RES0**.
