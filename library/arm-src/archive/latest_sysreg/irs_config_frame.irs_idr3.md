# IRS_IDR3 — IRS Identification Register 3

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/irs_config_frame.irs_idr3.html)

IRS Identification Register 3. Contains read-only fields with information about the IRS GIC component.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented. Otherwise, direct accesses to IRS_IDR3 are **RES0**.

### Attributes

IRS_IDR3 is a 32-bit register.

This register is part of the [IRS_CONFIG_FRAME](irs_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:11]` | RES0 |
| `[10]` | VMT_LEVELS |
| `[9:5]` | VM_ID_BITS |
| `[4:1]` | VMD_SZ |
| `[0]` | VMD |

#### Bits [31:11]

Reserved, **RES0**.

#### VMT_LEVELS, bit [10] when IRS_IDR0.VIRT == '1'

Levels supported for the VM table.

| VMT_LEVELS | Meaning |
| --- | --- |
| 0b0 | Only a single level linear structure is supported. |
| 0b1 | 2-level structure is supported in addition to the linear structure. |

#### Otherwise

Reserved, **RES0**.

#### VM_ID_BITS, bits [9:5] when IRS_IDR0.VIRT == '1'

The maximum number of VM ID bits that the IRS supports.

The minimum supported value of this field is 8 and the maximum supported value is 16.

#### Otherwise

Reserved, **RES0**.

#### VMD_SZ, bits [4:1] when IRS_IDR0.VIRT == '1'

Specifies the size in bytes of a VM descriptor.

Each VM descriptor is 2^(VMD_SZ) bytes.

The minimum valid value for this field is 3 and the maximum valid value is 12.

This corresponds to a minimum descriptor size of 8 bytes and a maximum descriptor size of 4096 bytes.

#### Otherwise

Reserved, **RES0**.

#### VMD, bit [0] when IRS_IDR0.VIRT == '1'

Whether each VM requires an **IMPLEMENTATION DEFINED** memory area.

| VMD | Meaning |
| --- | --- |
| 0b0 | The VMs do not require VM descriptor areas. |
| 0b1 | Each VM requires a VM descriptor area. |

#### Otherwise

Reserved, **RES0**.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x000C` from IRS_CONFIG_FRAME

Accesses to this register are **RO**.
