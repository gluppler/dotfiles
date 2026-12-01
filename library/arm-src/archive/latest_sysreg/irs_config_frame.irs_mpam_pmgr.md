# IRS_MPAM_PMGR — IRS MPAMv2 PMG Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/irs_config_frame.irs_mpam_pmgr.html)

Configures the PMG used for memory transactions performed by the IRS when support for MPAMv2 is implemented.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented and IRS_IDR0.MPAM2 == '1'. Otherwise, direct accesses to IRS_MPAM_PMGR are **RES0**.

### Attributes

IRS_MPAM_PMGR is a 32-bit register.

This register is part of the [IRS_CONFIG_FRAME](irs_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:16]` | RES0 |
| `[15:0]` | PMG |

#### Bits [31:16]

Reserved, **RES0**.

#### PMG, bits [15:0]

PMG for accesses to memory by the IRS for the Interrupt Domain.

Bits above the supported PMG bit width, as indicated by [IRS_MPAM_IDR](irs_config_frame.irs_mpam_idr.md).PMG_MAX, are **RES0**.

If a value greater than [IRS_MPAM_IDR](irs_config_frame.irs_mpam_idr.md).PMG_MAX is programmed, an **UNKNOWN** PMG is used.

This field is Guarded by [IRS_MPAM_PARTID_R](irs_config_frame.irs_mpam_partid_r.md).IDLE.

The reset behavior of this field is:

- On a GIC reset, this field resets to `'0000000000000000'`.

Accessing this field has the following behavior:

- When IRS_MPAM_PARTID_R.IDLE == '0', access to this field is **RO**.
- Otherwise, access to this field is **RW**.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x0388` from IRS_CONFIG_FRAME

Accesses to this register are **RW**.
