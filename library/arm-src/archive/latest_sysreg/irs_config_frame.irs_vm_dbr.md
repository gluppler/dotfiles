# IRS_VM_DBR — IRS VM 1ofN Doorbell Configuration Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/irs_config_frame.irs_vm_dbr.html)

IRS VM 1ofN Doorbell Configuration Register.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented and (IRS_IDR0.VIRT == '1' and IRS_IDR0.VIRT_ONE_N == '1'). Otherwise, direct accesses to IRS_VM_DBR are **RES0**.

The effects of a write to this register are not guaranteed to have completed before [IRS_VM_STATUSR](irs_config_frame.irs_vm_statusr.md).IDLE is 1.

Following a write to this register, [IRS_VM_STATUSR](irs_config_frame.irs_vm_statusr.md).V is updated

### Attributes

IRS_VM_DBR is a 64-bit register.

This register is part of the [IRS_CONFIG_FRAME](irs_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63]` | EN |
| `[62:32]` | RES0 |
| `[31:16]` | RES0 |
| `[15:0]` | VPE_ID |

The fields in this register return information about the VM selected in [IRS_VM_SELR](irs_config_frame.irs_vm_selr.md).

This register is updated after a write to [IRS_VM_SELR](irs_config_frame.irs_vm_selr.md) when [IRS_VM_STATUSR](irs_config_frame.irs_vm_statusr.md).{V, IDLE} is {1, 1}.

#### EN, bit [63]

Whether the doorbell settings are valid for the VM.

| EN | Meaning |
| --- | --- |
| 0b0 | 1ofN doorbells are disabled for the VM. |
| 0b1 | 1ofN doorbells are enabled for the VM. |

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

#### Bits [62:16]

Reserved, **RES0**.

#### VPE_ID, bits [15:0]

The VPE ID of the 1ofN VPE doorbell target.

See '1ofN doorbells' in Arm® Generic Interrupt Controller Architecture Specification, GIC architecture version 5 (ARM IHI 111701) for more information.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x0280` from IRS_CONFIG_FRAME

- When IRS_VM_STATUSR.[V,IDLE] != '11', accesses to this register are **UNKNOWN/WI**.
- Otherwise, accesses to this register are **RW**.
