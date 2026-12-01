# GITS_MPAMIDR — ITS MPAM features register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gits_mpamidr.html)

Reports the maximum support PARTID and PMG values.

### Configuration

This register is present only when GICv3.1 is implemented. Otherwise, direct accesses to GITS_MPAMIDR are **RES0**.

A copy of this register is provided for each ITS.

When [GITS_TYPER](ext-gits_typer.md).MPAM==0, this register is **RES0**.

### Attributes

GITS_MPAMIDR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:24]` | RES0 |
| `[23:16]` | PMGmax |
| `[15:0]` | PARTIDmax |

#### Bits [31:24]

Reserved, **RES0**.

#### PMGmax, bits [23:16]

Maximum PMG value supported.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### PARTIDmax, bits [15:0]

Maximum PARTID value supported.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

## Accessing GITS_MPAMIDR

#### GITS_MPAMIDR can be accessed through the memory-mapped interfaces

| Component | Offset |
| --- | --- |
| GIC ITS control | `0x0010` |

Accesses to this register are **RO**.
