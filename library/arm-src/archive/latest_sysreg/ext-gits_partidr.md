# GITS_PARTIDR — ITS MPAM PARTID and PMG Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gits_partidr.html)

Sets the PARTID and PMG values used for memory accesses by the ITS.

### Configuration

This register is present only when GICv3.1 is implemented. Otherwise, direct accesses to GITS_PARTIDR are **RES0**.

A copy of this register is provided for each ITS.

When [GITS_TYPER](ext-gits_typer.md).MPAM==0, this register is **RES0**.

### Attributes

GITS_PARTIDR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:24]` | RES0 |
| `[23:16]` | PMG |
| `[15:0]` | PARTID |

#### Bits [31:24]

Reserved, **RES0**.

#### PMG, bits [23:16]

PMG value used when ITS accesses memory.

Bits not needed to represent PMG values in the range 0 to PMG_MAX are **RES0**.

The reset behavior of this field is:

- On a GIC reset, this field resets to `'00000000'`.

#### PARTID, bits [15:0]

PARTID value used when ITS accesses memory.

Bits not needed to represent PARTID values in the range 0 to PARTID_MAX are **RES0**.

The reset behavior of this field is:

- On a GIC reset, this field resets to `'0000000000000000'`.

## Accessing GITS_PARTIDR

#### GITS_PARTIDR can be accessed through the memory-mapped interfaces

| Component | Offset |
| --- | --- |
| GIC ITS control | `0x0014` |

Accesses to this register are **RW**.
