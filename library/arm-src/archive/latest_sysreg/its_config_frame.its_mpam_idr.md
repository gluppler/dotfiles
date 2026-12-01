# ITS_MPAM_IDR — ITS MPAM Identification Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/its_config_frame.its_mpam_idr.html)

ITS MPAM Identification Register. Contains read-only fields with information about the ITS support for MPAM.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented and (ITS_IDR0.MPAM == '1' or ITS_IDR0.MPAM2 == '1'). Otherwise, direct accesses to ITS_MPAM_IDR are **RES0**.

### Attributes

ITS_MPAM_IDR is a 32-bit register.

This register is part of the [ITS_CONFIG_FRAME](its_config_frame.md) block.

## Field descriptions

### When ITS_IDR0.MPAM == '1':

| Bits | Field |
| --- | --- |
| `[31:25]` | RES0 |
| `[24]` | HAS_MPAM_SP |
| `[23:16]` | PMG_MAX |
| `[15:0]` | PARTID_MAX |

#### Bits [31:25]

Reserved, **RES0**.

#### HAS_MPAM_SP, bit [24]

Whether the ITS Domain has support for MPAM PARTID space selection.

If HAS_MPAM_SP is 1, the ITS uses the MPAM PARTID specified by [ITS_MPAM_PARTID_R](its_config_frame.its_mpam_partid_r.md).MPAM_SP.

If HAS_MPAM_SP is 0, the following PARTID space is used for ITS accesses to memory:

- Accesses made by the Secure ITS Domain use the Secure PARTID space.
- Accesses made by the Non-secure ITS Domain use the Non-secure PARTID space.
- Accesses made by the EL3 ITS Domain use the Root or Secure PARTID space.
- Accesses made by the Realm ITS Domain use the Realm PARTID space.

The value of this field is the same across all ITS Domains for an ITS.

#### PMG_MAX, bits [23:16]

The maximum PMG value that is permitted to be used in the ITS Domain.

The PMG bit width is defined as the bit position of the most significant 1 in PMG_MAX[7:0], plus one, or is defined as zero if PMG_MAX is zero.

For example, if PMG_MAX == `0x0F`, the PMG bit width is 4.

This field is permitted to be zero-sized.

#### PARTID_MAX, bits [15:0]

The maximum PARTID value that is permitted to be used in the ITS Domain.

The PARTID bit width is defined as the bit position of the most significant 1 in PARTID_MAX[15:0], plus one, or is defined as zero if PARTID_MAX is zero.

For example, if PARTID_MAX == `0x0034`, the PARTID bit width is 6.

This field is permitted to be zero-sized, but Arm recommends that it is nonzero when MPAM is implemented.

### When ITS_IDR0.MPAM2 == '1':

| Bits | Field |
| --- | --- |
| `[31:16]` | PMG_MAX |
| `[15:0]` | PARTID_MAX |

#### PMG_MAX, bits [31:16]

The maximum PMG value that is permitted to be used in the ITS Domain.

The PMG bit width is defined as the bit position of the most significant 1 in PMG_MAX[15:0], plus one, or is defined as zero if PMG_MAX is zero.

For example, if PMG_MAX == `0x0F`, the PMG bit width is 4.

This field is permitted to be zero-sized.

The sum of the PMG bit width plus the PARTID bit width, defined in the PARTID_MAX field must not exceed 24.

#### PARTID_MAX, bits [15:0]

The maximum PARTID value that is permitted to be used in the ITS Domain.

The PARTID bit width is defined as the bit position of the most significant 1 in PARTID_MAX[15:0], plus one, or is defined as zero if PARTID_MAX is zero.

For example, if PARTID_MAX == `0x0034`, the PARTID bit width is 6.

This field is permitted to be zero-sized, but Arm recommends that it is nonzero when MPAM is implemented.

The sum of the PARTID bit width plus the PMG bit width, defined in the PMG_MAX field must not exceed 24.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x0200` from ITS_CONFIG_FRAME

Accesses to this register are **RO**.
