# IRS_SAVE_VMR — IRS Save VM Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/irs_config_frame.irs_save_vmr.html)

IRS Save VM Register

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented and IRS_IDR0.VIRT == '1'. Otherwise, direct accesses to IRS_SAVE_VMR are **RES0**.

The effects of a write to this register are not guaranteed to have completed before [IRS_SAVE_VM_STATUSR](irs_config_frame.irs_save_vm_statusr.md).IDLE is 1.

### Attributes

IRS_SAVE_VMR is a 64-bit register.

This register is part of the [IRS_CONFIG_FRAME](irs_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63]` | S |
| `[62]` | Q |
| `[61:32]` | RES0 |
| `[31:16]` | RES0 |
| `[15:0]` | VM_ID |

#### S, bit [63]

Writing 1 to this field initiates the operation to save the state and configuration of virtual interrupts for the VM identified by VM_ID to the virtual ISTs.

The operation is complete when [IRS_SAVE_VM_STATUSR](irs_config_frame.irs_save_vm_statusr.md).IDLE is 1. At that point, [IRS_SAVE_VM_STATUSR](irs_config_frame.irs_save_vm_statusr.md).Q indicates whether the VM remained in the Quiesced state throughout the operation.

| S | Meaning |
| --- | --- |
| 0b0 | The write has no effect on the virtual ISTs. |
| 0b1 | The write saves the state of virtual interrupts to the virtual ISTs. |

Access to this field is **WO/UNKNOWN**.

#### Q, bit [62]

Writing 1 to this field queries whether the VM specified by VM_ID is Quiesced on all IRSs since the last write that set S to 1 and returns the result in [IRS_SAVE_VM_STATUSR](irs_config_frame.irs_save_vm_statusr.md).Q when [IRS_SAVE_VM_STATUSR](irs_config_frame.irs_save_vm_statusr.md).IDLE is 1.

When a write sets S to 1, the value written to this field is IGNORED.

Following a write that updates VM_ID, if there has been no write that set S to 1, the value returned in [IRS_SAVE_VM_STATUSR](irs_config_frame.irs_save_vm_statusr.md).Q is **UNKNOWN**.

| Q | Meaning |
| --- | --- |
| 0b0 | The write has no effect on the value returned in [IRS_SAVE_VM_STATUSR](irs_config_frame.irs_save_vm_statusr.md).Q. |
| 0b1 | The write queries whether the VM is Quiesced on all IRSs since the last write that set S to 1. |

Access to this field is **WO/UNKNOWN**.

#### Bits [61:16]

Reserved, **RES0**.

#### VM_ID, bits [15:0]

The VM ID specifying the VM whose virtual interrupt state should be written to the ISTs.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x0300` from IRS_CONFIG_FRAME

- When IRS_SAVE_VM_STATUSR.IDLE == '0', accesses to this register are **RO**.
- Otherwise, accesses to this register are **RW**.
