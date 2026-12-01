# IRS_SAVE_VM_STATUSR — IRS Save VM Status Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/irs_config_frame.irs_save_vm_statusr.html)

IRS Save VM Status Register.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented and IRS_IDR0.VIRT == '1'. Otherwise, direct accesses to IRS_SAVE_VM_STATUSR are **RES0**.

### Attributes

IRS_SAVE_VM_STATUSR is a 32-bit register.

This register is part of the [IRS_CONFIG_FRAME](irs_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:2]` | RES0 |
| `[1]` | Q |
| `[0]` | IDLE |

The fields in this register return information about the last write to [IRS_SAVE_VMR](irs_config_frame.irs_save_vmr.md).

#### Bits [31:2]

Reserved, **RES0**.

#### Q, bit [1]

Reports whether the VM specified by [IRS_SAVE_VMR](irs_config_frame.irs_save_vmr.md).VM_ID was in the Quiesced state at the time of the most recent write to [IRS_SAVE_VMR](irs_config_frame.irs_save_vmr.md).S that set it to 1, and whether it remained in the Quiesced state until one of the following occurs:

- The operation that saves the state and configuration of virtual interrupts to the virtual ISTs is complete and IDLE is 1.
- A write sets [IRS_SAVE_VMR](irs_config_frame.irs_save_vmr.md).Q to 1 and IDLE is 1.

This field is **UNKNOWN**, if any of the following are true:

- From the time the value in [IRS_SAVE_VMR](irs_config_frame.irs_save_vmr.md).VM_ID was last changed, there has not been a write that set [IRS_SAVE_VMR](irs_config_frame.irs_save_vmr.md).S to 1.
- The VM ID specifies an invalid VM.
- IDLE is 0.

See 'Save and restore of virtual interrupts' in Arm® Generic Interrupt Controller Architecture Specification, GIC architecture version 5 (ARM IHI 111701) for more information.

| Q | Meaning |
| --- | --- |
| 0b0 | The VM is not Quiesced. |
| 0b1 | The VM is Quiesced. |

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

#### IDLE, bit [0]

Reports the status of the last write to [IRS_SAVE_VMR](irs_config_frame.irs_save_vmr.md).

| IDLE | Meaning |
| --- | --- |
| 0b0 | The effects of the last write to [IRS_SAVE_VMR](irs_config_frame.irs_save_vmr.md) are not guaranteed to be complete. |
| 0b1 | The effects of the last write to [IRS_SAVE_VMR](irs_config_frame.irs_save_vmr.md) are complete. |

This field resets to 1 to allow initial writes to registers Guarded by this field. Because there has been no write at reset, a reset value of 1 does not imply that any write to [IRS_SAVE_VMR](irs_config_frame.irs_save_vmr.md) is complete.

The reset behavior of this field is:

- On a GIC reset, this field resets to `'1'`.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x0308` from IRS_CONFIG_FRAME

Accesses to this register are **RO**.
