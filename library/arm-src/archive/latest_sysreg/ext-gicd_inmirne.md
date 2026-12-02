# GICD_INMIR<n>E, n = 0 - 31 — Non-maskable Interrupt Registers for Extended SPIs, x = 0 to 31

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicd_inmirne.html)

Holds whether the corresponding SPI in the extended SPI range has the non-maskable property.

### Configuration

This register is present only when GICv3.1 is implemented and GICD_TYPER.NMI == '1'. Otherwise, direct accesses to GICD_INMIR\<n\>E are **RES0**.

When [GICD_TYPER](ext-gicd_typer.md).ESPI is 0, these registers are **RES0**.

When [GICD_TYPER](ext-gicd_typer.md).ESPI is 1: the number of implemented GICD_INMIR\<n\>E registers is ([GICD_TYPER](ext-gicd_typer.md).ESPI_range+1). Registers are numbered from 0.

### Attributes

GICD_INMIR\<n\>E is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | NMI31 |
| `[30]` | NMI30 |
| `[29]` | NMI29 |
| `[28]` | NMI28 |
| `[27]` | NMI27 |
| `[26]` | NMI26 |
| `[25]` | NMI25 |
| `[24]` | NMI24 |
| `[23]` | NMI23 |
| `[22]` | NMI22 |
| `[21]` | NMI21 |
| `[20]` | NMI20 |
| `[19]` | NMI19 |
| `[18]` | NMI18 |
| `[17]` | NMI17 |
| `[16]` | NMI16 |
| `[15]` | NMI15 |
| `[14]` | NMI14 |
| `[13]` | NMI13 |
| `[12]` | NMI12 |
| `[11]` | NMI11 |
| `[10]` | NMI10 |
| `[9]` | NMI9 |
| `[8]` | NMI8 |
| `[7]` | NMI7 |
| `[6]` | NMI6 |
| `[5]` | NMI5 |
| `[4]` | NMI4 |
| `[3]` | NMI3 |
| `[2]` | NMI2 |
| `[1]` | NMI1 |
| `[0]` | NMI0 |

#### NMI<x>, bit [x], for x = 31 to 0

Non-maskable property.

| NMI\<x\> | Meaning |
| --- | --- |
| 0b0 | Interrupt does not have the non-maskable property. |
| 0b1 | Interrupt has the non-maskable property. |

If affinity routing is disabled for the Security state of an interrupt, the bit is **RES0**.

This bit is **RES0** when the corresponding interrupt is configured as Group 0.

The reset behavior of this field is:

- On a GIC reset, this field resets to the expression `0x00000000`.

#### Additional information

For INTID m, when DIV and MOD are the integer division and modulo operations:

- The corresponding GICD_INMIR\<n\>E number, n, is given by n = ((m-4096) DIV 32).
- The offset of the required GICD_INMIR\<n\>E is (`0x3B00` + (4*n)).
- The bit number in this register is ((m-4096) MOD 32).

## Accessing GICD_INMIR<n>E

When affinity routing is not enabled for the Security state of an interrupt in GICD_IGROUPR\<n\>E, the corresponding bit is **RES0**.

Bits corresponding to unimplemented interrupts are RAZ/WI.

When [GICD_CTLR](ext-gicd_ctlr.md).DS==0, bits corresponding to Group 0 and Secure Group 1 interrupts are RAZ/WI to Non-secure accesses.

> Implementations must ensure that an interrupt that is pending at the time of the write uses either the old value or the new value and must ensure that the interrupt is neither lost nor handled more than one time. The effect of the change must be visible in finite time.

#### GICD_INMIR<n>E can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| GIC Distributor | Dist_base | `0x3B00` + (4 * n) | GICD_INMIR\<n\>E |

Accesses to this register are **RW**.
