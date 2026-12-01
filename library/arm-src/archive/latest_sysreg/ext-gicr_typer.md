# GICR_TYPER — Redistributor Type Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicr_typer.html)

Provides information about the configuration of this Redistributor.

### Configuration

A copy of this register is provided for each Redistributor.

### Attributes

GICR_TYPER is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:56]` | Aff3 |
| `[55:48]` | Aff2 |
| `[47:40]` | Aff1 |
| `[39:32]` | Aff0 |
| `[31:27]` | PPInum |
| `[26]` | VSGI |
| `[25:24]` | CommonLPIAff |
| `[23:8]` | Processor_Number |
| `[7]` | RVPEID |
| `[6]` | MPAM |
| `[5]` | DPGS |
| `[4]` | Last |
| `[3]` | DirectLPI |
| `[2]` | Dirty |
| `[1]` | VLPIS |
| `[0]` | PLPIS |

#### Aff3, bits [63:56]

The Affinity level 3 value for the Redistributor.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Aff2, bits [55:48]

The Affinity level 2 value for the Redistributor.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Aff1, bits [47:40]

The Affinity level 1 value for the Redistributor.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Aff0, bits [39:32]

The Affinity level 0 value for the Redistributor.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### PPInum, bits [31:27] when GICv3.1 is implemented

The value derived from this field specifies the maximum PPI INTID that a GIC implementation can support. An implementation might not implement all PPIs up to this maximum.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| PPInum | Meaning |
| --- | --- |
| 0b00000 | Maximum PPI INTID is 31. |
| 0b00001 | Maximum PPI INTID is 1087. |
| 0b00010 | Maximum PPI INTID is 1119. |

All other values are reserved.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### VSGI, bit [26] when GICv4.1 is implemented

Indicates whether vSGIs are supported.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| VSGI | Meaning |
| --- | --- |
| 0b0 | Direct injection of SGIs not supported. |
| 0b1 | Direct injection of SGIs supported. |

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### CommonLPIAff, bits [25:24]

Indicates the scope of the CommonLPIAff group.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| CommonLPIAff | Meaning |
| --- | --- |
| 0b00 | All Redistributors are members of the same CommonLPIAff group. |
| 0b01 | All Redistributors with the same Aff3 value are members of the same CommonLPIAff group. |
| 0b10 | All Redistributors with the same Aff3.Aff2 value are members of the same CommonLPIAff group. |
| 0b11 | All Redistributors with the same Aff3.Aff2.Aff1 value are members of the same CommonLPIAff group. |

Redistributors in the same CommonLPIAff group must use the same copy of the LPI Configuration table, and if GICv4.1 is implemented the same copy of the vPE Configuration table.

Access to this field is **RO**.

#### Processor_Number, bits [23:8]

A unique identifier for the PE. When [GITS_TYPER](ext-gits_typer.md).PTA == 0, an ITS uses this field to identify the interrupt target.

When affinity routing is disabled for a Security state, this field indicates which [GICD_ITARGETSR\<n\>](ext-gicd_itargetsrn.md) corresponds to this Redistributor.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### RVPEID, bit [7] when GICv4.1 is implemented

Indicates how the resident vPE is specified.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| RVPEID | Meaning |
| --- | --- |
| 0b0 | [GICR_VPENDBASER](ext-gicr_vpendbaser.md) records the address of the vPE's Virtual Pending Table. |
| 0b1 | [GICR_VPENDBASER](ext-gicr_vpendbaser.md) records vPEID. |

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### MPAM, bit [6] when GICv3.1 is implemented

MPAM

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| MPAM | Meaning |
| --- | --- |
| 0b0 | MPAM not supported. |
| 0b1 | MPAM supported. |

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### DPGS, bit [5]

Sets support for [GICR_CTLR](ext-gicr_ctlr.md).DPG* bits.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| DPGS | Meaning |
| --- | --- |
| 0b0 | [GICR_CTLR](ext-gicr_ctlr.md).DPG* bits are not supported. |
| 0b1 | [GICR_CTLR](ext-gicr_ctlr.md).DPG* bits are supported. |

Access to this field is **RO**.

#### Last, bit [4]

Indicates whether this Redistributor is the highest-numbered Redistributor in a series of contiguous Redistributor pages.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| Last | Meaning |
| --- | --- |
| 0b0 | This Redistributor is not the highest-numbered Redistributor in a series of contiguous Redistributor pages. |
| 0b1 | This Redistributor is the highest-numbered Redistributor in a series of contiguous Redistributor pages. |

Access to this field is **RO**.

#### DirectLPI, bit [3]

Indicates whether this Redistributor supports direct injection of LPIs.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| DirectLPI | Meaning |
| --- | --- |
| 0b0 | This Redistributor does not support direct injection of LPIs. The [GICR_SETLPIR](ext-gicr_setlpir.md), [GICR_CLRLPIR](ext-gicr_clrlpir.md), [GICR_INVLPIR](ext-gicr_invlpir.md), [GICR_INVALLR](ext-gicr_invallr.md), and [GICR_SYNCR](ext-gicr_syncr.md) registers are either not implemented, or have an **IMPLEMENTATION DEFINED** purpose. |
| 0b1 | This Redistributor supports direct injection of LPIs. The [GICR_SETLPIR](ext-gicr_setlpir.md), [GICR_CLRLPIR](ext-gicr_clrlpir.md), [GICR_INVLPIR](ext-gicr_invlpir.md), [GICR_INVALLR](ext-gicr_invallr.md), and [GICR_SYNCR](ext-gicr_syncr.md) registers are implemented. |

Access to this field is **RO**.

#### Dirty, bit [2]

Controls the functionality of [GICR_VPENDBASER](ext-gicr_vpendbaser.md).Dirty.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| Dirty | Meaning |
| --- | --- |
| 0b0 | [GICR_VPENDBASER](ext-gicr_vpendbaser.md).Dirty is **UNKNOWN** when [GICR_VPENDBASER](ext-gicr_vpendbaser.md).Valid == 1. |
| 0b1 | [GICR_VPENDBASER](ext-gicr_vpendbaser.md).Dirty indicates when the Virtual Pending Table has been parsed when [GICR_VPENDBASER](ext-gicr_vpendbaser.md).Valid is written from 0 to 1. |

When GICR_TYPER.VLPIS == 0, this field is **RES0**.

> In GICv4p1 implementations this field is **RES1**.

Access to this field is **RO**.

#### VLPIS, bit [1] when GICv4 is implemented

Indicates whether the GIC implementation supports the direct injection of virtual LPIs.

| VLPIS | Meaning |
| --- | --- |
| 0b1 | The implementation supports direct injection of virtual LPIs. |

Access to this field is **RO**.

#### Otherwise

Indicates whether the GIC implementation supports direct injection of virtual LPIs.

| VLPIS | Meaning |
| --- | --- |
| 0b0 | The implementation does not support direct injection of virtual LPIs. |

Access to this field is **RO**.

#### PLPIS, bit [0]

Indicates whether the GIC implementation supports physical LPIs.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| PLPIS | Meaning |
| --- | --- |
| 0b0 | The implementation does not support physical LPIs. |
| 0b1 | The implementation supports physical LPIs. |

Access to this field is **RO**.

## Accessing GICR_TYPER

#### GICR_TYPER can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| GIC Redistributor | RD_base | `0x0008` | GICR_TYPER |

Accesses to this register are **RO**.
