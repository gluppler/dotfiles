# GITS_SGIR — ITS SGI Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gits_sgir.html)

Written by software to signal a virtual SGI for translation by the ITS.

### Configuration

This register is present only when GICv4.1 is implemented. Otherwise, direct accesses to GITS_SGIR are **RES0**.

This register is provided only in FEAT_GICv4p1 implementations.

### Attributes

GITS_SGIR is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:48]` | RES0 |
| `[47:32]` | vPEID |
| `[31:4]` | RES0 |
| `[3:0]` | vINTID |

#### Bits [63:48]

Reserved, **RES0**.

#### vPEID, bits [47:32]

ID of target vPEID.

The size of this field is **IMPLEMENTATION DEFINED**, and is specified by the [GICD_TYPER2](ext-gicd_typer2.md).VIL and [GICD_TYPER2](ext-gicd_typer2.md).VID fields. Unimplemented bits are **RES0**.

#### Bits [31:4]

Reserved, **RES0**.

#### vINTID, bits [3:0]

INTID of virtual SGI.

## Accessing GITS_SGIR

64-bit access only.

#### GITS_SGIR can be accessed through the memory-mapped interfaces

| Component | Offset |
| --- | --- |
| GIC ITS control | `0x20020` |

Accesses to this register are **WO**.
