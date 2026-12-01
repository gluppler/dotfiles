# IRS_VM_SELR — IRS VM Selection Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/irs_config_frame.irs_vm_selr.html)

IRS VM Selection Register.

Selects a VM. The 1ofN doorbell configuration of the selected VM can be accessed using [IRS_VM_DBR](irs_config_frame.irs_vm_dbr.md).

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented and (IRS_IDR0.VIRT == '1' and IRS_IDR0.VIRT_ONE_N == '1'). Otherwise, direct accesses to IRS_VM_SELR are **RES0**.

The effects of a write to this register are not guaranteed to have completed before [IRS_VM_STATUSR](irs_config_frame.irs_vm_statusr.md).IDLE is 1.

### Attributes

IRS_VM_SELR is a 32-bit register.

This register is part of the [IRS_CONFIG_FRAME](irs_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:16]` | RES0 |
| `[15:0]` | VM_ID |

#### Bits [31:16]

Reserved, **RES0**.

#### VM_ID, bits [15:0]

Identifies the VM.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x0288` from IRS_CONFIG_FRAME

- When IRS_VM_STATUSR.IDLE == '0', accesses to this register are **WI**.
- Otherwise, accesses to this register are **WO**.
