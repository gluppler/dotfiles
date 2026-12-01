# ITS_MPAM_PMGR — ITS MPAMv2 PMG Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/its_config_frame.its_mpam_pmgr.html)

Configures the PMG used for memory transactions performed by the ITS when support for MPAMv2 is implemented.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented and ITS_IDR0.MPAM2 == '1'. Otherwise, direct accesses to ITS_MPAM_PMGR are **RES0**.

### Attributes

ITS_MPAM_PMGR is a 32-bit register.

This register is part of the [ITS_CONFIG_FRAME](its_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:16]` | RES0 |
| `[15:0]` | PMG |

#### Bits [31:16]

Reserved, **RES0**.

#### PMG, bits [15:0]

PMG for accesses to memory by the ITS Domain.

Bits above the supported PMG bit width, as indicated by [ITS_MPAM_IDR](its_config_frame.its_mpam_idr.md).PMG_MAX, are **RES0**.

If a value greater than [ITS_MPAM_IDR](its_config_frame.its_mpam_idr.md).PMG_MAX is programmed, an **UNKNOWN** PMG is used.

This field is Guarded by [ITS_MPAM_PARTID_R](its_config_frame.its_mpam_partid_r.md).IDLE.

The reset behavior of this field is:

- On a GIC reset, this field resets to `'0000000000000000'`.

Accessing this field has the following behavior:

- When ITS_MPAM_PARTID_R.IDLE == '0', access to this field is **RO**.
- Otherwise, access to this field is **RW**.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x0258` from ITS_CONFIG_FRAME

Accesses to this register are **RW**.
