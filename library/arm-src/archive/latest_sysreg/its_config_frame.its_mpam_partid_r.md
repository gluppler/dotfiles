# ITS_MPAM_PARTID_R — ITS MPAM PARTID Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/its_config_frame.its_mpam_partid_r.html)

Configures the PARTID, and PMG when support for MPAMv1.x is implemented, used for memory transactions performed by the ITS.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented and (ITS_IDR0.MPAM == '1' or ITS_IDR0.MPAM2 == '1'). Otherwise, direct accesses to ITS_MPAM_PARTID_R are **RES0**.

### Attributes

ITS_MPAM_PARTID_R is a 32-bit register.

This register is part of the [ITS_CONFIG_FRAME](its_config_frame.md) block.

## Field descriptions

### When ITS_IDR0.MPAM == '1':

| Bits | Field |
| --- | --- |
| `[31]` | IDLE |
| `[30:26]` | RES0 |
| `[25:24]` | MPAM_SP |
| `[23:16]` | PMG |
| `[15:0]` | PARTID |

#### IDLE, bit [31]

Whether the effects of a write to this register are complete.

Following a write to this register, when this field is 1, the new values written to this register is guaranteed to be used for subsequent memory accesses by the ITS.

| IDLE | Meaning |
| --- | --- |
| 0b0 | The effects of a write to this register are not complete. |
| 0b1 | The effects of a write to this register are complete. |

The reset behavior of this field is:

- On a GIC reset, this field resets to `'1'`.

Access to this field is **RO**.

#### Bits [30:26]

Reserved, **RES0**.

#### MPAM_SP, bits [25:24] when ITS_MPAM_IDR.HAS_MPAM_SP == '1' and ITS_IDR0.INT_DOM == '00'

MPAM PARTID space for the Secure ITS Domain.

This field is Guarded by ITS_MPAM_PARTID_R.IDLE.

| MPAM_SP | Meaning |
| --- | --- |
| 0b00 | Secure PARTID space. |
| 0b01 | Non-secure PARTID space. |

All other values are reserved.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **IMPLEMENTATION DEFINED** value.

Accessing this field has the following behavior:

- When ITS_MPAM_PARTID_R.IDLE == '0', access to this field is **RO**.
- Otherwise, access to this field is **RW**.

#### when ITS_MPAM_IDR.HAS_MPAM_SP == '1' and ITS_IDR0.INT_DOM == '01'

MPAM PARTID space for the Non-secure ITS Domain.

This field is Guarded by ITS_MPAM_PARTID_R.IDLE.

| MPAM_SP | Meaning |
| --- | --- |
| 0b01 | Non-secure PARTID space. |

All other values are reserved.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **IMPLEMENTATION DEFINED** value.

Accessing this field has the following behavior:

- When ITS_MPAM_PARTID_R.IDLE == '0', access to this field is **RO**.
- Otherwise, access to this field is **RW**.

#### when ITS_MPAM_IDR.HAS_MPAM_SP == '1' and ITS_IDR0.INT_DOM == '10'

MPAM PARTID space for the EL3 ITS Domain.

This field is Guarded by ITS_MPAM_PARTID_R.IDLE.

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

- When ITS_MPAM_PARTID_R.IDLE == '0', access to this field is **RO**.
- Otherwise, access to this field is **RW**.

#### when ITS_MPAM_IDR.HAS_MPAM_SP == '1' and ITS_IDR0.INT_DOM == '11'

MPAM PARTID space for the Realm ITS Domain.

This field is Guarded by ITS_MPAM_PARTID_R.IDLE.

| MPAM_SP | Meaning |
| --- | --- |
| 0b01 | Non-secure PARTID space. |
| 0b11 | Realm PARTID space. |

All other values are reserved.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **IMPLEMENTATION DEFINED** value.

Accessing this field has the following behavior:

- When ITS_MPAM_PARTID_R.IDLE == '0', access to this field is **RO**.
- Otherwise, access to this field is **RW**.

#### Otherwise

Reserved, **RES0**.

#### PMG, bits [23:16]

PMG for accesses to memory by the ITS Domain.

Bits above the supported PMG bit width, as indicated by [ITS_MPAM_IDR](its_config_frame.its_mpam_idr.md).PMG_MAX, are **RES0**.

If a value greater than [ITS_MPAM_IDR](its_config_frame.its_mpam_idr.md).PMG_MAX is programmed, an **UNKNOWN** PMG is used.

This field is Guarded by ITS_MPAM_PARTID_R.IDLE.

The reset behavior of this field is:

- On a GIC reset, this field resets to `'00000000'`.

Accessing this field has the following behavior:

- When ITS_MPAM_PARTID_R.IDLE == '0', access to this field is **RO**.
- Otherwise, access to this field is **RW**.

#### PARTID, bits [15:0]

PARTID for accesses to memory by the ITS Domain.

Bits above the supported PARTID bit width, as indicated by [ITS_MPAM_IDR](its_config_frame.its_mpam_idr.md).PARTID_MAX, are **RES0**.

If a value greater than [ITS_MPAM_IDR](its_config_frame.its_mpam_idr.md).PARTID_MAX is programmed, an **UNKNOWN** PARTID is used.

This field is Guarded by ITS_MPAM_PARTID_R.IDLE.

The reset behavior of this field is:

- On a GIC reset, this field resets to `'0000000000000000'`.

Accessing this field has the following behavior:

- When ITS_MPAM_PARTID_R.IDLE == '0', access to this field is **RO**.
- Otherwise, access to this field is **RW**.

### When ITS_IDR0.MPAM2 == '1':

| Bits | Field |
| --- | --- |
| `[31]` | IDLE |
| `[30:16]` | RES0 |
| `[15:0]` | PARTID |

#### IDLE, bit [31]

Whether the effects of a write to an MPAM register are complete.

Following a write to this register, when this field is 1, the new values written to this register is guaranteed to be used for subsequent memory accesses by the ITS.

| IDLE | Meaning |
| --- | --- |
| 0b0 | The effects of a write to an ITS MPAM register are not complete. |
| 0b1 | The effects of a write to an ITS MPAM register are complete. |

The reset behavior of this field is:

- On a GIC reset, this field resets to `'1'`.

Access to this field is **RO**.

#### Bits [30:16]

Reserved, **RES0**.

#### PARTID, bits [15:0]

PARTID for accesses to memory by the ITS Domain.

Bits above the supported PARTID bit width, as indicated by [ITS_MPAM_IDR](its_config_frame.its_mpam_idr.md).PARTID_MAX, are **RES0**.

If a value greater than [ITS_MPAM_IDR](its_config_frame.its_mpam_idr.md).PARTID_MAX is programmed, an **UNKNOWN** PARTID is used.

This field is Guarded by ITS_MPAM_PARTID_R.IDLE.

The reset behavior of this field is:

- On a GIC reset, this field resets to `'0000000000000000'`.

Accessing this field has the following behavior:

- When ITS_MPAM_PARTID_R.IDLE == '0', access to this field is **RO**.
- Otherwise, access to this field is **RW**.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x0204` from ITS_CONFIG_FRAME

Accesses to this register are **RW**.
