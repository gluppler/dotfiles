# IRS_IDR4 — IRS Identification Register 4

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/irs_config_frame.irs_idr4.html)

IRS Identification Register 4. Contains read-only fields with information about the IRS GIC component.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented. Otherwise, direct accesses to IRS_IDR4 are **RES0**.

### Attributes

IRS_IDR4 is a 32-bit register.

This register is part of the [IRS_CONFIG_FRAME](irs_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:10]` | RES0 |
| `[9:6]` | VPE_ID_BITS |
| `[5:0]` | VPED_SZ |

#### Bits [31:10]

Reserved, **RES0**.

#### VPE_ID_BITS, bits [9:6]

The number of VPE ID bits supported - 1.

The minimum supported value of this field is 7.

Accessing this field has the following behavior:

- When IRS_IDR0.VIRT == '0', access to this field is ****RES0****.
- Otherwise, access to this field is **RO**.

#### VPED_SZ, bits [5:0]

Specifies the size in bytes of a VPE Descriptor.

Each VPE Descriptor is 2^(VPED_SZ) bytes.

The minimum valid value for this field is 3 and the maximum valid value is 12.

This corresponds to a minimum descriptor size of 8 bytes and a maximum descriptor size of 4096 bytes.

Accessing this field has the following behavior:

- When IRS_IDR0.VIRT == '0', access to this field is ****RES0****.
- Otherwise, access to this field is **RO**.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x0010` from IRS_CONFIG_FRAME

Accesses to this register are **RO**.
