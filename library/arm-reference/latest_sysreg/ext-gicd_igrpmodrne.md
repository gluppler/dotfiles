# GICD_IGRPMODR<n>E, n = 0 - 31 — Interrupt Group Modifier Registers (Extended SPI range)

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicd_igrpmodrne.html)

When [GICD_CTLR](ext-gicd_ctlr.md).DS==0, this register together with the [GICD_IGROUPR\<n\>E](ext-gicd_igrouprne.md) registers, controls whether the corresponding interrupt is in:

- Secure Group 0.
- Non-secure Group 1.
- When System register access is enabled, Secure Group 1.

### Configuration

This register is present only when GICv3.1 is implemented. Otherwise, direct accesses to GICD_IGRPMODR\<n\>E are **RES0**.

GICD_IGRPMODR\<n\>E resets to `0x00000000`.

When [GICD_TYPER](ext-gicd_typer.md).ESPI==0, these registers are **RES0**.

When [GICD_TYPER](ext-gicd_typer.md).ESPI==1:

- The number of implemented GICD_IGRPMODR\<n\>E registers is ([GICD_TYPER](ext-gicd_typer.md).ESPI_range+1). Registers are numbered from 0.
- When [GICD_CTLR](ext-gicd_ctlr.md).DS==0, this register is Secure.

### Attributes

GICD_IGRPMODR\<n\>E is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | Group_modifier_bit31 |
| `[30]` | Group_modifier_bit30 |
| `[29]` | Group_modifier_bit29 |
| `[28]` | Group_modifier_bit28 |
| `[27]` | Group_modifier_bit27 |
| `[26]` | Group_modifier_bit26 |
| `[25]` | Group_modifier_bit25 |
| `[24]` | Group_modifier_bit24 |
| `[23]` | Group_modifier_bit23 |
| `[22]` | Group_modifier_bit22 |
| `[21]` | Group_modifier_bit21 |
| `[20]` | Group_modifier_bit20 |
| `[19]` | Group_modifier_bit19 |
| `[18]` | Group_modifier_bit18 |
| `[17]` | Group_modifier_bit17 |
| `[16]` | Group_modifier_bit16 |
| `[15]` | Group_modifier_bit15 |
| `[14]` | Group_modifier_bit14 |
| `[13]` | Group_modifier_bit13 |
| `[12]` | Group_modifier_bit12 |
| `[11]` | Group_modifier_bit11 |
| `[10]` | Group_modifier_bit10 |
| `[9]` | Group_modifier_bit9 |
| `[8]` | Group_modifier_bit8 |
| `[7]` | Group_modifier_bit7 |
| `[6]` | Group_modifier_bit6 |
| `[5]` | Group_modifier_bit5 |
| `[4]` | Group_modifier_bit4 |
| `[3]` | Group_modifier_bit3 |
| `[2]` | Group_modifier_bit2 |
| `[1]` | Group_modifier_bit1 |
| `[0]` | Group_modifier_bit0 |

#### Group_modifier_bit<x>, bit [x], for x = 31 to 0

Group modifier bit. In implementations where affinity routing is enabled for the Security state of an interrupt, the bit that corresponds to the interrupt is concatenated with the equivalent bit in [GICD_IGROUPR\<n\>E](ext-gicd_igrouprne.md) to form a 2-bit field that defines an interrupt group:

| Group modifier bit | Group status bit | Definition | Short name |
| --- | --- | --- | --- |
| `0b0` | `0b0` | Secure Group 0 | G0S |
| `0b0` | `0b1` | Non-secure Group 1 | G1NS |
| `0b1` | `0b0` | Secure Group 1 | G1S |
| `0b1` | `0b1` | Reserved, treated as Non-secure Group 1 | - |

The reset behavior of this field is:

- On a GIC reset, this field resets to the expression `0x00000000`.

#### Additional information

For INTID m, when DIV and MOD are the integer division and modulo operations:

- The corresponding GICD_IGRPMODR\<n\>E number, n, is given by n = (m-4096) DIV 32.
- The offset of the required GICD_IGRPMODR\<n\>E is (`0x3400` + (4*n)).
- The bit number of the required group modifier bit in this register is (m-4096) MOD 32.

## Accessing GICD_IGRPMODR<n>E

When affinity routing is not enabled for the Security state of an interrupt in GICD_IGRPMODR\<n\>E, the corresponding bit is **RES0**.

When [GICD_CTLR](ext-gicd_ctlr.md).DS==0, bits corresponding to Secure SPIs are RAZ/WI to Non-secure accesses.

Bits corresponding to unimplemented interrupts are RAZ/WI.

#### GICD_IGRPMODR<n>E can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| GIC Distributor | Dist_base | `0x3400` + (4 * n) | GICD_IGRPMODR\<n\>E |

Accesses to this register are **RW**.
