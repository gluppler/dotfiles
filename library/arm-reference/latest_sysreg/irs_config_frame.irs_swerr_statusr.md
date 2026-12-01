# IRS_SWERR_STATUSR — IRS Software Error Status Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/irs_config_frame.irs_swerr_statusr.html)

IRS Software Error Status Register. Specifies whether a software error has been reported. If an error is reported, it contains syndrome information for the error.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented and IRS_IDR0.SWE == '1'. Otherwise, direct accesses to IRS_SWERR_STATUSR are **RES0**.

### Attributes

IRS_SWERR_STATUSR is a 64-bit register.

This register is part of the [IRS_CONFIG_FRAME](irs_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:24]` | IMP_EC |
| `[23:16]` | EC |
| `[15:4]` | RES0 |
| `[3]` | OF |
| `[2]` | S1V |
| `[1]` | S0V |
| `[0]` | V |

#### Bits [63:32]

Reserved, **RES0**.

#### IMP_EC, bits [31:24]

**IMPLEMENTATION DEFINED** error code when IRS_SWERR_STATUS.EC == 0.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is ****RES0**** if any of the following are true:
  - IRS_SWERR_STATUSR.V == '0'.
  - IRS_SWERR_STATUSR.EC != '0'.
- Otherwise, access to this field is **RO**.

#### EC, bits [23:16]

Specifies the error code that software can use to triage and handle the error.

See 'Signaling interrupts' in Arm® Generic Interrupt Controller Architecture Specification, GIC architecture version 5 (111701) for more information about the definition of a processed interrupt event.

| EC | Meaning |
| --- | --- |
| 0x00 | An error was reported because of an **IMPLEMENTATION DEFINED** reason. |
| 0x01 | Failed access to L1_ISTE due to an external abort. |
| 0x02 | Failed access to L2_ISTE due to an external abort. |
| 0x03 | Failed access to L1_VMTE due to an external abort. |
| 0x04 | Failed access to L2_VMTE due to an external abort. |
| 0x05 | Failed access to VPE Table due to an external abort. |
| 0x06 | Failed access to VPE descriptor due to an external abort. |
| 0x07 | Failed access to VM descriptor due to an external abort. |
| 0x08 | A physical LPI could not be processed because [IRS_IST_BASER](irs_config_frame.irs_ist_baser.md).VALID is 0. |
| 0x09 | A physical LPI could not be processed because L1_ISTE.VALID is 0. |
| 0x0A | A physical LPI was not processed because the LPI INTID.ID > 2<sup>[IRS_IST_CFGR](irs_config_frame.irs_ist_cfgr.md).LPI_ID_BITS</sup> - 1. |
| 0x0B | A virtual interrupt could not be processed because L1_ISTE.VALID is 0 |
| 0x0C | A virtual interrupt could not be processed because L1_VMTE.VALID is 0. |
| 0x0D | A virtual interrupt could not be processed because L2_VMTE.VALID is 0. |
| 0x0E | A virtual LPI was not processed because L2_VMTE.LPI_IST_VALID is 0. |
| 0x0F | A virtual SPI was not processed because L2_VMTE.SPI_IST_VALID is 0. |
| 0x10 | A virtual LPI was not processed because the LPI INTID.ID > 2<sup>L2_VMTE.LPI_ID_BITS</sup> - 1. |
| 0x11 | A virtual SPI was not processed because the SPI INTID.ID > 2<sup>L2_VMTE.SPI_ID_BITS</sup> - 1. |
| 0x12 | A virtual LPI signaled by an ITS was not processed because the VM ID > 2<sup>[IRS_VMT_CFGR](irs_config_frame.irs_vmt_cfgr.md).VM_ID_BITS</sup> - 1. |
| 0x13 | A virtual interrupt was not processed because the VPE ID > 2<sup>L2_VMTE.VPE_ID_BITS</sup> - 1. |
| 0x14 | A virtual interrupt was signaled in a non-EL3 Interrupt Domain by an ITS, or using the GIC VDPEND system instruction, but the interrupt was unreachable and not processed because [IRS_IDR0](irs_config_frame.irs_idr0.md).VIRT is 0 or the VM was invalid. |
| 0x15 | A physical interrupt with Routing mode set to Targeted was not processed because its Affinity specified an invalid IAFFID. |
| 0x16 | A virtual interrupt with Routing mode set to Targeted was not processed because its Affinity specified a VPE ID that is < 2<sup>L2_VMTE.VPE_ID_BITS</sup> but the VPE was invalid. |
| 0x17 | The IRS was trying to signal a VPE doorbell but could not process the event because the VPE doorbell INTID is unreachable. |
| 0x19 | The IRS has detected corrupt metadata in the L2_ISTE. |
| 0x1A | The IRS has detected corrupt metadata in a VPE descriptor. |
| 0x1B | The IRS has detected corrupt metadata in a VM descriptor. |
| 0x1C | [IRS_MAP_L2_ISTR](irs_config_frame.irs_map_l2_istr.md) was written when [IRS_IST_STATUSR](irs_config_frame.irs_ist_statusr.md).IDLE == 0. |
| 0x1D | [IRS_VMAP_L2_VMTR](irs_config_frame.irs_vmap_l2_vmtr.md) was written when [IRS_VMT_STATUSR](irs_config_frame.irs_vmt_statusr.md).IDLE == 0. |
| 0x1E | [IRS_VMAP_VMR](irs_config_frame.irs_vmap_vmr.md) was written when [IRS_VMT_STATUSR](irs_config_frame.irs_vmt_statusr.md).IDLE == 0. |
| 0x1F | [IRS_VMAP_VISTR](irs_config_frame.irs_vmap_vistr.md) was written when [IRS_VMT_STATUSR](irs_config_frame.irs_vmt_statusr.md).IDLE == 0. |
| 0x20 | [IRS_VMAP_L2_VISTR](irs_config_frame.irs_vmap_l2_vistr.md) was written when [IRS_VMT_STATUSR](irs_config_frame.irs_vmt_statusr.md).IDLE == 0. |
| 0x21 | [IRS_VMAP_VPER](irs_config_frame.irs_vmap_vper.md) was written when [IRS_VMT_STATUSR](irs_config_frame.irs_vmt_statusr.md).IDLE == 0. |
| 0x22 | [IRS_IST_BASER](irs_config_frame.irs_ist_baser.md) was written when [IRS_IST_STATUSR](irs_config_frame.irs_ist_statusr.md).IDLE == 0. |
| 0x23 | [IRS_PE_SELR](irs_config_frame.irs_pe_selr.md) was written when [IRS_PE_STATUSR](irs_config_frame.irs_pe_statusr.md).IDLE == 0. |
| 0x24 | [IRS_SAVE_VMR](irs_config_frame.irs_save_vmr.md) was written when [IRS_SAVE_VM_STATUSR](irs_config_frame.irs_save_vm_statusr.md).IDLE == 0. |
| 0x25 | [IRS_SPI_SELR](irs_config_frame.irs_spi_selr.md) was written when [IRS_SPI_STATUSR](irs_config_frame.irs_spi_statusr.md).IDLE == 0. |
| 0x26 | [IRS_SYNCR](irs_config_frame.irs_syncr.md) was written when [IRS_SYNC_STATUSR](irs_config_frame.irs_sync_statusr.md).IDLE == 0. |
| 0x27 | [IRS_VM_SELR](irs_config_frame.irs_vm_selr.md) was written when [IRS_VM_STATUSR](irs_config_frame.irs_vm_statusr.md).IDLE == 0. |
| 0x28 | [IRS_VMT_BASER](irs_config_frame.irs_vmt_baser.md) was written when [IRS_VMT_STATUSR](irs_config_frame.irs_vmt_statusr.md).IDLE == 0. |
| 0x29 | [IRS_VPE_SELR](irs_config_frame.irs_vpe_selr.md) was written when [IRS_VPE_STATUSR](irs_config_frame.irs_vpe_statusr.md).IDLE == 0. |
| 0x2A | The IRS has detected that L2_ISTE.IRM is 1 and 1ofN is not supported. |
| 0x2B | A resample request for an SPI from a write to [IRS_SPI_RESAMPLER](irs_config_frame.irs_spi_resampler.md) failed. |

All other values are reserved.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

Accessing this field has the following behavior:

- When IRS_SWERR_STATUSR.V == '0', access to this field is **UNKNOWN/WI**.
- Otherwise, access to this field is **RO**.

#### Bits [15:4]

Reserved, **RES0**.

#### OF, bit [3]

Specifies whether multiple software errors have been detected.

When this field is 1, the syndrome information reports information about the error that last caused IRS_SWERR_STATUSR.V to transition from 0 to 1.

| OF | Meaning |
| --- | --- |
| 0b0 | No errors have been detected, since the error that was reported when IRS_SWERR_STATUSR.V last transitioned from 0 to 1. |
| 0b1 | At least one error has been detected, since the error that was reported when IRS_SWERR_STATUSR.V last transitioned from 0 to 1. |

When clearing IRS_SWERR_STATUSR.V to 0, if this field is nonzero, software writes 1 to clear this field to zero.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

Accessing this field has the following behavior:

- When IRS_SWERR_STATUSR.V == '0', access to this field is **UNKNOWN/WI**.
- Otherwise, access to this field is **W1C**.

#### S1V, bit [2]

Specifies whether [IRS_SWERR_SYNDROMER1](irs_config_frame.irs_swerr_syndromer1.md) is valid.

| S1V | Meaning |
| --- | --- |
| 0b0 | [IRS_SWERR_SYNDROMER1](irs_config_frame.irs_swerr_syndromer1.md) is not valid. |
| 0b1 | [IRS_SWERR_SYNDROMER1](irs_config_frame.irs_swerr_syndromer1.md) is valid. |

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

Accessing this field has the following behavior:

- When IRS_SWERR_STATUSR.V == '0', access to this field is **UNKNOWN/WI**.
- Otherwise, access to this field is **RO**.

#### S0V, bit [1]

Specifies whether [IRS_SWERR_SYNDROMER0](irs_config_frame.irs_swerr_syndromer0.md) is valid.

| S0V | Meaning |
| --- | --- |
| 0b0 | [IRS_SWERR_SYNDROMER0](irs_config_frame.irs_swerr_syndromer0.md) is not valid. |
| 0b1 | [IRS_SWERR_SYNDROMER0](irs_config_frame.irs_swerr_syndromer0.md) is valid. |

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

Accessing this field has the following behavior:

- When IRS_SWERR_STATUSR.V == '0', access to this field is **UNKNOWN/WI**.
- Otherwise, access to this field is **RO**.

#### V, bit [0]

Specifies whether other fields in this register are valid and at least one software error has been reported.

| V | Meaning |
| --- | --- |
| 0b0 | IRS_SWERR_STATUSR is not valid. |
| 0b1 | IRS_SWERR_STATUSR is valid. |

Software writes 1 to this field to clear it to zero.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

Access to this field is **W1C**.

## Access Instructions

After reading IRS_SWERR_STATUSR, software clears the valid fields in the register to allow new errors to be reported.

However, between reading the register and clearing the valid fields, a new error might have overwritten the register.

To prevent this error being lost by software, the register prevents updates to fields that might have been updated by a new error.

This is done by ensuring a write to the register is ignored if all of the following are true:

- Any of IRS_SWERR_STATUSR.{V, OF} are nonzero before the write.
- The write does not clear the nonzero IRS_SWERR_STATUSR.{V, OF} fields to zero by writing ones to the applicable field or fields.

Accesses to this register use the following encodings:

Accessible at offset `0x03C0` from IRS_CONFIG_FRAME

Accesses to this register are **RW**.
