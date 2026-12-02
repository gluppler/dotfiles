# IRS_MPAM_IDR — IRS MPAM Identification Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/irs_config_frame.irs_mpam_idr.html)

IRS MPAM Identification Register. Contains read-only fields with information about the IRS support for MPAM.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented and (IRS_IDR0.MPAM == '1' or IRS_IDR0.MPAM2 == '1'). Otherwise, direct accesses to IRS_MPAM_IDR are **RES0**.

### Attributes

IRS_MPAM_IDR is a 32-bit register.

This register is part of the [IRS_CONFIG_FRAME](irs_config_frame.md) block.

## Field descriptions

### When IRS_IDR0.MPAM == '1':

| Bits | Field |
| --- | --- |
| `[31:25]` | RES0 |
| `[24]` | HAS_MPAM_SP |
| `[23:16]` | PMG_MAX |
| `[15:0]` | PARTID_MAX |

#### Bits [31:25]

Reserved, **RES0**.

#### HAS_MPAM_SP, bit [24]

Whether the IRS has support for MPAM PARTID space selection for the Interrupt Domain.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_MPAM_SP | Meaning |
| --- | --- |
| 0b0 | MPAM PARTID space selection is not implemented. |
| 0b1 | MPAM PARTID space selection is implemented. |

If HAS_MPAM_SP is 1, the IRS uses the MPAM PARTID specified by [IRS_MPAM_PARTID_R](irs_config_frame.irs_mpam_partid_r.md).MPAM_SP.

If HAS_MPAM_SP is 0, the following PARTID space is used for IRS accesses to memory:

- Accesses made for the Secure Interrupt Domain use the Secure PARTID space.
- Accesses made for the Non-secure Interrupt Domain use the Non-secure PARTID space.
- Accesses made for the EL3 Interrupt Domain use the Root or Secure PARTID space.
- Accesses made for the Realm Interrupt Domain use the Realm PARTID space.

The value of this field is the same across all Interrupt Domains for an IRS.

Access to this field is **RO**.

#### PMG_MAX, bits [23:16]

The maximum PMG value that is permitted to be used for the IRS for the Interrupt Domain.

The PMG bit width is defined as the bit position of the most significant 1 in PMG_MAX[7:0], plus one, or is defined as zero if PMG_MAX is zero.

For example, if PMG_MAX == `0x0F`, the PMG bit width is 4.

This field is permitted to be zero-sized.

#### PARTID_MAX, bits [15:0]

The maximum PARTID value that is permitted to be used for the IRS for the Interrupt Domain.

The PARTID bit width is defined as the bit position of the most significant 1 in PARTID_MAX[15:0], plus one, or is defined as zero if PARTID_MAX is zero.

For example, if PARTID_MAX == `0x0034`, the PARTID bit width is 6.

This field is permitted to be zero-sized, but Arm recommends that it is nonzero when MPAM is implemented.

### When IRS_IDR0.MPAM2 == '1':

| Bits | Field |
| --- | --- |
| `[31:16]` | PMG_MAX |
| `[15:0]` | PARTID_MAX |

#### PMG_MAX, bits [31:16]

The maximum PMG value that is permitted to be used for the IRS for the Interrupt Domain.

The PMG bit width is defined as the bit position of the most significant 1 in PMG_MAX[15:0], plus one, or is defined as zero if PMG_MAX is zero.

For example, if PMG_MAX == `0x0F`, the PMG bit width is 4.

This field is permitted to be zero-sized.

The sum of the PMG bit width plus the PARTID bit width, defined in the PARTID_MAX field must not exceed 24.

#### PARTID_MAX, bits [15:0]

The maximum PARTID value that is permitted to be used for the IRS for the Interrupt Domain.

The PARTID bit width is defined as the bit position of the most significant 1 in PARTID_MAX[15:0], plus one, or is defined as zero if PARTID_MAX is zero.

For example, if PARTID_MAX == `0x0034`, the PARTID bit width is 6.

This field is permitted to be zero-sized, but Arm recommends that it is nonzero when MPAM is implemented.

The sum of the PARTID bit width plus the PMG bit width, defined in the PMG_MAX field must not exceed 24.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x0380` from IRS_CONFIG_FRAME

Accesses to this register are **RO**.
