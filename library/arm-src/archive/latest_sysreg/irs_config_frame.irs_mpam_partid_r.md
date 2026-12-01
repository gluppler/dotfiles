# IRS_MPAM_PARTID_R — IRS MPAM PARTID Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/irs_config_frame.irs_mpam_partid_r.html)

Configures the PARTID, and PMG when support for MPAMv1.x is implemented, used for memory transactions performed by the IRS.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented and (IRS_IDR0.MPAM == '1' or IRS_IDR0.MPAM2 == '1'). Otherwise, direct accesses to IRS_MPAM_PARTID_R are **RES0**.

### Attributes

IRS_MPAM_PARTID_R is a 32-bit register.

This register is part of the [IRS_CONFIG_FRAME](irs_config_frame.md) block.

## Field descriptions

### When IRS_IDR0.MPAM == '1':

| Bits | Field |
| --- | --- |
| `[31]` | IDLE |
| `[30:26]` | RES0 |
| `[25:24]` | MPAM_SP |
| `[23:16]` | PMG |
| `[15:0]` | PARTID |

#### IDLE, bit [31]

Whether the effects of a write to this register are complete.

| IDLE | Meaning |
| --- | --- |
| 0b0 | The effects of a write to this register are not complete. |
| 0b1 | The effects of a write to this register are complete. |

The reset behavior of this field is:

- On a GIC reset, this field resets to `'1'`.

Access to this field is **RO**.

#### Bits [30:26]

Reserved, **RES0**.

#### MPAM_SP, bits [25:24] when IRS_MPAM_IDR.HAS_MPAM_SP == '1' and IRS_IDR0.INT_DOM == '00'

MPAM PARTID space for the IRS for the Secure Interrupt Domain.

This field is Guarded by IRS_MPAM_PARTID_R.IDLE.

| MPAM_SP | Meaning |
| --- | --- |
| 0b00 | Secure PARTID space. |
| 0b01 | Non-secure PARTID space. |

All other values are reserved.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **IMPLEMENTATION DEFINED** value.

Accessing this field has the following behavior:

- When IRS_MPAM_PARTID_R.IDLE == '0', access to this field is **RO**.
- Otherwise, access to this field is **RW**.

#### when IRS_MPAM_IDR.HAS_MPAM_SP == '1' and IRS_IDR0.INT_DOM == '01'

MPAM PARTID space for the IRS for the Non-secure Interrupt Domain.

This field is Guarded by IRS_MPAM_PARTID_R.IDLE.

| MPAM_SP | Meaning |
| --- | --- |
| 0b01 | Non-secure PARTID space. |

All other values are reserved.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **IMPLEMENTATION DEFINED** value.

Accessing this field has the following behavior:

- When IRS_MPAM_PARTID_R.IDLE == '0', access to this field is **RO**.
- Otherwise, access to this field is **RW**.

#### when IRS_MPAM_IDR.HAS_MPAM_SP == '1' and IRS_IDR0.INT_DOM == '10'

MPAM PARTID space for the IRS for the EL3 Interrupt Domain.

This field is Guarded by IRS_MPAM_PARTID_R.IDLE.

| MPAM_SP | Meaning |
| --- | --- |
| 0b00 | Secure PARTID space. |
| 0b01 | Non-secure PARTID space. |
| 0b10 | Root PARTID space. |
| 0b11 | Realm PARTID space. |

All other values are reserved.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **IMPLEMENTATION DEFINED** value.

Accessing this field has the following behavior:

- When IRS_MPAM_PARTID_R.IDLE == '0', access to this field is **RO**.
- Otherwise, access to this field is **RW**.

#### when IRS_MPAM_IDR.HAS_MPAM_SP == '1' and IRS_IDR0.INT_DOM == '11'

MPAM PARTID space for the IRS for the Realm Interrupt Domain.

This field is Guarded by IRS_MPAM_PARTID_R.IDLE.

| MPAM_SP | Meaning |
| --- | --- |
| 0b01 | Non-secure PARTID space. |
| 0b11 | Realm PARTID space. |

All other values are reserved.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **IMPLEMENTATION DEFINED** value.

Accessing this field has the following behavior:

- When IRS_MPAM_PARTID_R.IDLE == '0', access to this field is **RO**.
- Otherwise, access to this field is **RW**.

#### Otherwise

Reserved, **RES0**.

#### PMG, bits [23:16]

PMG for accesses to memory by the IRS for the Interrupt Domain.

Bits above the supported PMG bit width, as indicated by [IRS_MPAM_IDR](irs_config_frame.irs_mpam_idr.md).PMG_MAX, are **RES0**.

If a value greater than [IRS_MPAM_IDR](irs_config_frame.irs_mpam_idr.md).PMG_MAX is programmed, an **UNKNOWN** PMG is used.

This field is Guarded by IRS_MPAM_PARTID_R.IDLE.

The reset behavior of this field is:

- On a GIC reset, this field resets to `'00000000'`.

Accessing this field has the following behavior:

- When IRS_MPAM_PARTID_R.IDLE == '0', access to this field is **RO**.
- Otherwise, access to this field is **RW**.

#### PARTID, bits [15:0]

PARTID for accesses to memory by the IRS for the Interrupt Domain.

Bits above the supported PARTID bit width, as indicated by [IRS_MPAM_IDR](irs_config_frame.irs_mpam_idr.md).PARTID_MAX, are **RES0**.

If a value greater than [IRS_MPAM_IDR](irs_config_frame.irs_mpam_idr.md).PARTID_MAX is programmed, an **UNKNOWN** PARTID is used.

This field is Guarded by IRS_MPAM_PARTID_R.IDLE.

The reset behavior of this field is:

- On a GIC reset, this field resets to `'0000000000000000'`.

Accessing this field has the following behavior:

- When IRS_MPAM_PARTID_R.IDLE == '0', access to this field is **RO**.
- Otherwise, access to this field is **RW**.

### When IRS_IDR0.MPAM2 == '1':

| Bits | Field |
| --- | --- |
| `[31]` | IDLE |
| `[30:16]` | RES0 |
| `[15:0]` | PARTID |

#### IDLE, bit [31]

Whether the effects of a write to an MPAM register are complete.

| IDLE | Meaning |
| --- | --- |
| 0b0 | The effects of a write to an IRS MPAM register are not complete. |
| 0b1 | The effects of a write to an IRS MPAM register are complete. |

The reset behavior of this field is:

- On a GIC reset, this field resets to `'1'`.

Access to this field is **RO**.

#### Bits [30:16]

Reserved, **RES0**.

#### PARTID, bits [15:0]

PARTID for accesses to memory by the IRS for the Interrupt Domain.

Bits above the supported PARTID bit width, as indicated by [IRS_MPAM_IDR](irs_config_frame.irs_mpam_idr.md).PARTID_MAX, are **RES0**.

If a value greater than [IRS_MPAM_IDR](irs_config_frame.irs_mpam_idr.md).PARTID_MAX is programmed, an **UNKNOWN** PARTID is used.

This field is Guarded by IRS_MPAM_PARTID_R.IDLE.

The reset behavior of this field is:

- On a GIC reset, this field resets to `'0000000000000000'`.

Accessing this field has the following behavior:

- When IRS_MPAM_PARTID_R.IDLE == '0', access to this field is **RO**.
- Otherwise, access to this field is **RW**.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x0384` from IRS_CONFIG_FRAME

Accesses to this register are **RW**.
