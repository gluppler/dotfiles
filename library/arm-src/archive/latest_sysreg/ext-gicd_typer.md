# GICD_TYPER — Interrupt Controller Type Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicd_typer.html)

Provides information about what features the GIC implementation supports. It indicates:

- Whether the GIC implementation supports two Security states.
- The maximum number of INTIDs that the GIC implementation supports.
- The number of PEs that can be used as interrupt targets.

### Configuration

This register is available in all configurations of the GIC. When [GICD_CTLR](ext-gicd_ctlr.md).DS==0, this register is Common.

### Attributes

GICD_TYPER is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:27]` | ESPI_range |
| `[26]` | RSS |
| `[25]` | No1N |
| `[24]` | A3V |
| `[23:19]` | IDbits |
| `[18]` | DVIS |
| `[17]` | LPIS |
| `[16]` | MBIS |
| `[15:11]` | num_LPIs |
| `[10]` | SecurityExtn |
| `[9]` | NMI |
| `[8]` | ESPI |
| `[7:5]` | CPUNumber |
| `[4:0]` | ITLinesNumber |

#### ESPI_range, bits [31:27] when GICD_TYPER.ESPI == '1'

Indicates the maximum INTID in the Extended SPI range.

Maximum Extended SPI INTID is (32*(ESPI_range + 1) + 4095).

The ESPI_range field only indicates the maximum number of SPIs that the GIC implementation might support. This value determines the number of instances of the following interrupt registers:

- [GICD_IGROUPR\<n\>E](ext-gicd_igrouprne.md).
- [GICD_ISENABLER\<n\>E](ext-gicd_isenablerne.md).
- [GICD_ICENABLER\<n\>E](ext-gicd_icenablerne.md).
- [GICD_ISPENDR\<n\>E](ext-gicd_ispendrne.md).
- [GICD_ICPENDR\<n\>E](ext-gicd_icpendrne.md).
- [GICD_ISACTIVER\<n\>E](ext-gicd_isactiverne.md).
- [GICD_ICACTIVER\<n\>E](ext-gicd_icactiverne.md).
- [GICD_IPRIORITYR\<n\>E](ext-gicd_ipriorityrne.md).
- [GICD_ICFGR\<n\>E](ext-gicd_icfgrne.md).
- [GICD_IROUTER\<n\>E](ext-gicd_irouterne.md).
- [GICD_IGRPMODR\<n\>E](ext-gicd_igrpmodrne.md).

The GIC architecture does not require a GIC implementation to support a continuous range of SPI interrupt IDs. Software must check which SPI INTIDs are supported, up to the maximum value indicated by GICD_TYPER.ESPI_range.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### RSS, bit [26]

Range Selector Support.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| RSS | Meaning |
| --- | --- |
| 0b0 | The IRI supports targeted SGIs with affinity level 0 values of 0 - 15. |
| 0b1 | The IRI supports targeted SGIs with affinity level 0 values of 0 - 255. |

Access to this field is **RO**.

#### No1N, bit [25]

Indicates whether 1 of N SPI interrupts are supported.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| No1N | Meaning |
| --- | --- |
| 0b0 | 1 of N SPI interrupts are supported. |
| 0b1 | 1 of N SPI interrupts are not supported. |

Access to this field is **RO**.

#### A3V, bit [24]

Affinity 3 valid. Indicates whether the Distributor supports nonzero values of Affinity level 3.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| A3V | Meaning |
| --- | --- |
| 0b0 | The Distributor only supports zero values of Affinity level 3. |
| 0b1 | The Distributor supports nonzero values of Affinity level 3. |

Access to this field is **RO**.

#### IDbits, bits [23:19]

The number of interrupt identifier bits supported, minus one.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### DVIS, bit [18] when GICv4 is implemented

Indicates whether the implementation supports Direct Virtual LPI injection.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| DVIS | Meaning |
| --- | --- |
| 0b0 | The implementation does not support Direct Virtual LPI injection. |
| 0b1 | The implementation supports Direct Virtual LPI injection. |

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### LPIS, bit [17]

Indicates whether the implementation supports LPIs.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| LPIS | Meaning |
| --- | --- |
| 0b0 | The implementation does not support LPIs. |
| 0b1 | The implementation supports LPIs. |

Access to this field is **RO**.

#### MBIS, bit [16]

Indicates whether the implementation supports message-based interrupts by writing to Distributor registers.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| MBIS | Meaning |
| --- | --- |
| 0b0 | The implementation does not support message-based interrupts by writing to Distributor registers.<br>The [GICD_CLRSPI_NSR](ext-gicd_clrspi_nsr.md), [GICD_SETSPI_NSR](ext-gicd_setspi_nsr.md), [GICD_CLRSPI_SR](ext-gicd_clrspi_sr.md), and [GICD_SETSPI_SR](ext-gicd_setspi_sr.md) registers are reserved. |
| 0b1 | The implementation supports message-based interrupts by writing to the [GICD_CLRSPI_NSR](ext-gicd_clrspi_nsr.md), [GICD_SETSPI_NSR](ext-gicd_setspi_nsr.md), [GICD_CLRSPI_SR](ext-gicd_clrspi_sr.md), or [GICD_SETSPI_SR](ext-gicd_setspi_sr.md) registers. |

Access to this field is **RO**.

#### num_LPIs, bits [15:11]

Number of supported LPIs.

- `0b00000` Number of LPIs as indicated by GICD_TYPER.IDbits.
- All other values Number of LPIs supported is 2<sup>(num_LPIs+1)</sup>.
  - Available LPI INTIDs are 8192..(8192 + 2<sup>(num_LPIs+1)</sup> - 1).
  - This field cannot indicate a maximum LPI INTID greater than that indicated by GICD_TYPER.IDbits.

When the supported INTID width is less than 14 bits, this field is **RES0** and no LPIs are supported.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### SecurityExtn, bit [10]

Indicates whether the GIC implementation supports two Security states.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SecurityExtn | Meaning |
| --- | --- |
| 0b0 | The GIC implementation supports only a single Security state. |
| 0b1 | The GIC implementation supports two Security states. |

Accessing this field has the following behavior:

- When GICD_CTLR.DS == '1', access to this field is **RAZ/WI**.
- Otherwise, access to this field is **RO**.

#### NMI, bit [9]

Non-maskable Interrupts.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| NMI | Meaning |
| --- | --- |
| 0b0 | Non-maskable interrupt property not supported. |
| 0b1 | Non-maskable interrupt property is supported. |

Access to this field is **RO**.

#### ESPI, bit [8]

Extended SPI.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| ESPI | Meaning |
| --- | --- |
| 0b0 | Extended SPI range not implemented. |
| 0b1 | Extended SPI range implemented. |

Access to this field is **RO**.

#### CPUNumber, bits [7:5]

Reports the number of PEs that can be used when affinity routing is not enabled, minus 1.

These PEs must be numbered contiguously from zero, but the relationship between this number and the affinity hierarchy from MPIDR is **IMPLEMENTATION DEFINED**. If the implementation does not support ARE being zero, this field is 000.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### ITLinesNumber, bits [4:0]

For the INTID range 32 to 1019, indicates the maximum SPI supported.

If the value of this field is N, the maximum SPI INTID is 32(N+1) minus 1. For example, 00011 specifies that the maximum SPI INTID is 127.

Regardless of the range of INTIDs defined by this field, interrupt IDs 1020-1023 are reserved for special purposes.

A value of 0 indicates no SPIs are supported.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Additional information

The ITLinesNumber field only indicates the maximum number of SPIs that the GIC implementation might support. This value determines the number of instances of the following interrupt registers:

- [GICD_IGROUPR\<n\>](ext-gicd_igrouprn.md).
- [GICD_ISENABLER\<n\>](ext-gicd_isenablern.md).
- [GICD_ICENABLER\<n\>](ext-gicd_icenablern.md).
- [GICD_ISPENDR\<n\>](ext-gicd_ispendrn.md).
- [GICD_ICPENDR\<n\>](ext-gicd_icpendrn.md).
- [GICD_ISACTIVER\<n\>](ext-gicd_isactivern.md).
- [GICD_ICACTIVER\<n\>](ext-gicd_icactivern.md).
- [GICD_IPRIORITYR\<n\>](ext-gicd_ipriorityrn.md).
- [GICD_ITARGETSR\<n\>](ext-gicd_itargetsrn.md).
- [GICD_ICFGR\<n\>](ext-gicd_icfgrn.md).
- [GICD_IROUTER\<n\>](ext-gicd_iroutern.md).
- [GICD_IGRPMODR\<n\>](ext-gicd_igrpmodrn.md).

The GIC architecture does not require a GIC implementation to support a continuous range of SPI interrupt IDs. Software must check which SPI INTIDs are supported, up to the maximum value indicated by GICD_TYPER.ITLinesNumber.

## Accessing GICD_TYPER

#### GICD_TYPER can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| GIC Distributor | Dist_base | `0x0004` | GICD_TYPER |

Accesses to this register are **RO**.
