# GITS_MPIDR — ITS Affinity Register.

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gits_mpidr.html)

Reports ITS's affinity when the vPE Table is shared with Redistributors.

### Configuration

This register is present only when GICv4.1 is implemented. Otherwise, direct accesses to GITS_MPIDR are **RES0**.

A copy of this register is provided for each ITS.

When [GITS_TYPER](ext-gits_typer.md).SVPET==0, this register is **RES0**.

### Attributes

GITS_MPIDR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:24]` | Aff3 |
| `[23:16]` | Aff2 |
| `[15:8]` | Aff1 |
| `[7:0]` | RES0 |

#### Aff3, bits [31:24]

The Affinity level 3 value for the ITS.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Aff2, bits [23:16]

The Affinity level 2 value for the ITS.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Aff1, bits [15:8]

The Affinity level 1 value for the ITS.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Bits [7:0]

Reserved, **RES0**.

## Accessing GITS_MPIDR

#### GITS_MPIDR can be accessed through the memory-mapped interfaces

| Component | Offset |
| --- | --- |
| GIC ITS control | `0x0018` |

Accesses to this register are **RO**.
