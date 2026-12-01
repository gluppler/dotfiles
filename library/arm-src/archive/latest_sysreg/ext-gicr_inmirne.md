# GICR_INMIR<n>E, n = 1 - 2 — Non-maskable Interrupt Registers for Extended PPIs

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicr_inmirne.html)

Controls whether the corresponding Extended PPI has the non-maskable property.

### Configuration

This register is present only when GICv3.1 is implemented and GICD_TYPER.NMI == '1'. Otherwise, direct accesses to GICR_INMIR\<n\>E are **RES0**.

When [GICR_TYPER](ext-gicr_typer.md).PPInum is `0b0000`, these registers are **RES0**.

A copy of this register is provided for each Redistributor.

### Attributes

GICR_INMIR\<n\>E is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | nmi31 |
| `[30]` | nmi30 |
| `[29]` | nmi29 |
| `[28]` | nmi28 |
| `[27]` | nmi27 |
| `[26]` | nmi26 |
| `[25]` | nmi25 |
| `[24]` | nmi24 |
| `[23]` | nmi23 |
| `[22]` | nmi22 |
| `[21]` | nmi21 |
| `[20]` | nmi20 |
| `[19]` | nmi19 |
| `[18]` | nmi18 |
| `[17]` | nmi17 |
| `[16]` | nmi16 |
| `[15]` | nmi15 |
| `[14]` | nmi14 |
| `[13]` | nmi13 |
| `[12]` | nmi12 |
| `[11]` | nmi11 |
| `[10]` | nmi10 |
| `[9]` | nmi9 |
| `[8]` | nmi8 |
| `[7]` | nmi7 |
| `[6]` | nmi6 |
| `[5]` | nmi5 |
| `[4]` | nmi4 |
| `[3]` | nmi3 |
| `[2]` | nmi2 |
| `[1]` | nmi1 |
| `[0]` | nmi0 |

#### nmi<x>, bit [x], for x = 31 to 0

Non-maskable property.

| nmi\<x\> | Meaning |
| --- | --- |
| 0b0 | Interrupt does not have the non-maskable property. |
| 0b1 | Interrupt has the non-maskable property. |

This bit is **RES0** when the corresponding interrupt is configured as Group 0.

The reset behavior of this field is:

- On a GIC reset, this field resets to the expression `0x00000000`.

#### Additional information

If affinity routing is disabled for the Security state of an interrupt, the bit is **RES0**.

## Accessing GICR_INMIR<n>E

Bits corresponding to unimplemented interrupts are RAZ/WI.

When [GICD_CTLR](ext-gicd_ctlr.md).DS==0, bits corresponding to Group 0 and Secure Group 1 interrupts are RAZ/WI to Non-secure accesses.

> Implementations must ensure that an interrupt that is pending at the time of the write uses either the old value or the new value and must ensure that the interrupt is neither lost nor handled more than one time. The effect of the change must be visible in finite time.

#### GICR_INMIR<n>E can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| GIC Redistributor | SGI_base | `0x0F80` + (4 * n) | GICR_INMIR\<n\>E |

Accesses to this register are **RW**.
