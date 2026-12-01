# IRS_IDR2 — IRS Identification Register 2

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/irs_config_frame.irs_idr2.html)

IRS Identification Register 2. Contains read-only fields with information about the IRS GIC component.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented. Otherwise, direct accesses to IRS_IDR2 are **RES0**.

### Attributes

IRS_IDR2 is a 32-bit register.

This register is part of the [IRS_CONFIG_FRAME](irs_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:20]` | RES0 |
| `[19:15]` | ISTMD_SZ |
| `[14]` | ISTMD |
| `[13:11]` | IST_L2SZ |
| `[10]` | IST_LEVELS |
| `[9:6]` | MIN_LPI_ID_BITS |
| `[5]` | LPI |
| `[4:0]` | ID_BITS |

#### Bits [31:20]

Reserved, **RES0**.

#### ISTMD_SZ, bits [19:15]

Describes the minimum number of INTID.ID bits which requires a level 2 ISTE size of 16 bytes to store metadata.

When the configured number of INTID.ID bits is smaller than ISTMD_SZ, the minimum required size of a level 2 ISTE is 8 bytes.

When the configured number of INTID.ID bits is larger than or equal to ISTMD_SZ, the minimum required size of a level 2 ISTE is 16 bytes.

When ISTMD is 0, this field is **RES0**.

#### ISTMD, bit [14]

Whether the IST entries contain metadata storage.

When the IST entries contain metadata storage, the size of a level 2 ISTE is 8 bytes or 16 bytes.

The size of an IST entry containing metadata depends on the configured ID range and the values reported in ISTMD_SZ.

| ISTMD | Meaning |
| --- | --- |
| 0b0 | The IST entries do not require storage for metadata and the size of a level 2 ISTE is 4 bytes. |
| 0b1 | The IST entries require storage for metadata and the size of a level 2 ISTE is 8 bytes or 16 bytes. |

#### IST_L2SZ, bits [13:11] when IRS_IDR2.IST_LEVELS == '1'

Supported level 2 IST sizes when a 2-level IST structure is used.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| IST_L2SZ | Meaning |
| --- | --- |
| 0b001 | Level 2 IST sizes supported: 4KB |
| 0b010 | Level 2 IST sizes supported: 16KB |
| 0b011 | Level 2 IST sizes supported: 4KB and 16KB |
| 0b100 | Level 2 IST sizes supported: 64KB |
| 0b101 | Level 2 IST sizes supported: 4KB and 64KB |
| 0b110 | Level 2 IST sizes supported: 16KB and 64KB |
| 0b111 | Level 2 IST sizes supported: 4KB, 16KB, and 64KB |

All other values are reserved.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### IST_LEVELS, bit [10] when IRS_IDR2.LPI == '1' or IRS_IDR0.VIRT == '1'

Whether a 2-level structure is supported for the physical and virtual ISTs.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| IST_LEVELS | Meaning |
| --- | --- |
| 0b0 | Only a single level linear structure is supported. |
| 0b1 | 2-level structure is supported in addition to the linear structure. |

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### MIN_LPI_ID_BITS, bits [9:6] when IRS_IDR2.LPI == '1' or IRS_IDR0.VIRT == '1'

The minimum number of LPI_ID_BITS supported.

The maximum value supported for this field is 14.

When physical LPIs are not supported, this field reports the minimal supported number of virtual LPI ID bits that can be configured for each VM.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### LPI, bit [5]

Whether physical LPIs are implemented.

When physical LPIs are not supported, the physical IST registers are not implemented.

The value reported in this field has no impact on the support for virtual LPIs.

#### ID_BITS, bits [4:0]

The maximum number of INTID.ID bits that the IRS supports.

The maximum supported value of this field is 24.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x0008` from IRS_CONFIG_FRAME

Accesses to this register are **RO**.
