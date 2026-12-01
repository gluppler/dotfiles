# GICR_CLRLPIR — Clear LPI Pending Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicr_clrlpir.html)

Clears the pending state of the specified LPI.

### Configuration

A copy of this register is provided for each Redistributor.

### Attributes

GICR_CLRLPIR is a 64-bit register.

## Field descriptions

### When GICR_TYPER.DirectLPI == '1':

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:0]` | pINTID |

#### Bits [63:32]

Reserved, **RES0**.

#### pINTID, bits [31:0]

The INTID of the physical LPI.

> The size of this field is **IMPLEMENTATION DEFINED**, and is specified by the [GICD_TYPER](ext-gicd_typer.md).IDbits field. Unimplemented bits are **RES0**.

### When GICR_TYPER.DirectLPI == '0':

| Bits | Field |
| --- | --- |
| `[63:0]` | IMPLEMENTATION DEFINED |

#### IMPLEMENTATION DEFINED, bits [63:0]

**IMPLEMENTATION DEFINED**.

## Accessing GICR_CLRLPIR

When written with a 32-bit write the data is zero-extended to 64 bits.

This register is mandatory in an implementation that supports LPIs and does not include an ITS. The functionality of this register is **IMPLEMENTATION DEFINED** in an implementation that does include an ITS.

Writes to this register have no effect if any of the following apply:

- [GICR_CTLR](ext-gicr_ctlr.md).EnableLPIs == 0.
- The pINTID value specifies an unimplemented LPI.
- The pINTID value specifies an LPI that is not pending.

#### GICR_CLRLPIR can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| GIC Redistributor | RD_base | `0x0048` | GICR_CLRLPIR |

Accesses to this register are **WO**.
