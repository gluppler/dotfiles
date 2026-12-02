# GICR_SETLPIR — Set LPI Pending Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicr_setlpir.html)

Generates an LPI by setting the pending state of the specified LPI.

### Configuration

A copy of this register is provided for each Redistributor.

### Attributes

GICR_SETLPIR is a 64-bit register.

## Field descriptions

### When GICR_TYPER.DirectLPI == '1':

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:0]` | pINTID |

#### Bits [63:32]

Reserved, **RES0**.

#### pINTID, bits [31:0]

The INTID of the physical LPI to be generated.

> The size of this field is **IMPLEMENTATION DEFINED**, and is specified by the [GICD_TYPER](ext-gicd_typer.md).IDbits field. Unimplemented bits are **RES0**.

### When GICR_TYPER.DirectLPI == '0':

| Bits | Field |
| --- | --- |
| `[63:0]` | IMPLEMENTATION DEFINED |

#### IMPLEMENTATION DEFINED, bits [63:0]

**IMPLEMENTATION DEFINED**.

## Accessing GICR_SETLPIR

When written with a 32-bit write the data is zero-extended to 64 bits.

This register is mandatory in an implementation that supports LPIs and does not include an ITS. The functionality is **IMPLEMENTATION DEFINED** in an implementation that does include an ITS.

Writes to this register have no effect if either:

- The pINTID field corresponds to an LPI that is already pending.
- The pINTID field corresponds to an unimplemented LPI.
- [GICR_CTLR](ext-gicr_ctlr.md).EnableLPIs == 0.

#### GICR_SETLPIR can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| GIC Redistributor | RD_base | `0x0040` | GICR_SETLPIR |

Accesses to this register are **WO**.
