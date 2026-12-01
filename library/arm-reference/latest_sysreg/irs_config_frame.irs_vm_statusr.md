# IRS_VM_STATUSR — IRS VM Status Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/irs_config_frame.irs_vm_statusr.html)

IRS VM Status Register

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented and (IRS_IDR0.VIRT == '1' and IRS_IDR0.VIRT_ONE_N == '1'). Otherwise, direct accesses to IRS_VM_STATUSR are **RES0**.

### Attributes

IRS_VM_STATUSR is a 32-bit register.

This register is part of the [IRS_CONFIG_FRAME](irs_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:2]` | RES0 |
| `[1]` | V |
| `[0]` | IDLE |

#### Bits [31:2]

Reserved, **RES0**.

#### V, bit [1]

Whether [IRS_VM_SELR](irs_config_frame.irs_vm_selr.md) selects a valid VM.

This field is updated if and only if any of following occur:

- A write to [IRS_VM_DBR](irs_config_frame.irs_vm_dbr.md).
- A write to [IRS_VM_SELR](irs_config_frame.irs_vm_selr.md)

When IDLE is 0, the value of this field is **UNKNOWN**.

| V | Meaning |
| --- | --- |
| 0b0 | The VM selected using [IRS_VM_SELR](irs_config_frame.irs_vm_selr.md) is not valid. |
| 0b1 | The VM selected using [IRS_VM_SELR](irs_config_frame.irs_vm_selr.md) is valid. |

This field resets to 0 to indicate that there was no write to [IRS_VM_SELR](irs_config_frame.irs_vm_selr.md) that selected a valid VM since the IRS was reset.

The reset behavior of this field is:

- On a GIC reset, this field resets to `'0'`.

#### IDLE, bit [0]

When this field returns 1 and V is 1, a read from [IRS_VM_DBR](irs_config_frame.irs_vm_dbr.md) returns the VM doorbell configuration for the selected VM.

Following a write to [IRS_VM_DBR](irs_config_frame.irs_vm_dbr.md), when this field returns 1 and V is 1, the effects of the write have completed:

| IDLE | Meaning |
| --- | --- |
| 0b0 | The effects of writing to the VM selection and configuration registers are not guaranteed to have completed. |
| 0b1 | The effects of writing to the VM selection and configuration registers have completed. |

This field resets to 1 to allow initial writes to registers Guarded by this field. Because there has been no write at reset, a reset value of 1 does not imply that any VM has been selected.

The reset behavior of this field is:

- On a GIC reset, this field resets to `'1'`.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x028C` from IRS_CONFIG_FRAME

Accesses to this register are **RO**.
