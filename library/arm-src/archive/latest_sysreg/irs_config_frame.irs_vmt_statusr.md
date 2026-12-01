# IRS_VMT_STATUSR — IRS Virtualization Data Structures Management Status Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/irs_config_frame.irs_vmt_statusr.html)

IRS Virtualization Data Structures Management Status Register.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented and IRS_IDR0.VIRT == '1'. Otherwise, direct accesses to IRS_VMT_STATUSR are **RES0**.

### Attributes

IRS_VMT_STATUSR is a 32-bit register.

This register is part of the [IRS_CONFIG_FRAME](irs_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:1]` | RES0 |
| `[0]` | IDLE |

#### Bits [31:1]

Reserved, **RES0**.

#### IDLE, bit [0]

Whether the effects of any of the following writes are complete:

- A write that updates [IRS_VMT_BASER](irs_config_frame.irs_vmt_baser.md).VALID.
- A write that sets [IRS_VMAP_L2_VMTR](irs_config_frame.irs_vmap_l2_vmtr.md).M to 1.
- A write that sets [IRS_VMAP_VMR](irs_config_frame.irs_vmap_vmr.md).M to 1.
- A write that sets [IRS_VMAP_VPER](irs_config_frame.irs_vmap_vper.md).M to 1.
- A write that sets [IRS_VMAP_VISTR](irs_config_frame.irs_vmap_vistr.md).M to 1.
- A write that sets [IRS_VMAP_L2_VISTR](irs_config_frame.irs_vmap_l2_vistr.md).M to 1.

| IDLE | Meaning |
| --- | --- |
| 0b0 | The effects a write to any of the virtualization data structure management registers are not complete |
| 0b1 | The effects a write to any of the virtualization data structure management registers are complete |

The reset behavior of this field is:

- On a GIC reset, this field resets to `'1'`.

Access to this field is **RO**.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x0214` from IRS_CONFIG_FRAME

Accesses to this register are **RO**.
