# GICD_ISENABLER<n>E, n = 0 - 31 — Interrupt Set-Enable Registers

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicd_isenablerne.html)

Enables forwarding of the corresponding SPI in the extended SPI range to the CPU interfaces.

### Configuration

This register is present only when GICv3.1 is implemented. Otherwise, direct accesses to GICD_ISENABLER\<n\>E are **RES0**.

When [GICD_TYPER](ext-gicd_typer.md).ESPI==0, these registers are **RES0**.

When [GICD_TYPER](ext-gicd_typer.md).ESPI==1, the number of implemented [GICD_ISENABLER\<n\>E](ext-gicd_isenablerne.md) registers is ([GICD_TYPER](ext-gicd_typer.md).ESPI_range+1). Registers are numbered from 0.

### Attributes

GICD_ISENABLER\<n\>E is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | Set_enable_bit31 |
| `[30]` | Set_enable_bit30 |
| `[29]` | Set_enable_bit29 |
| `[28]` | Set_enable_bit28 |
| `[27]` | Set_enable_bit27 |
| `[26]` | Set_enable_bit26 |
| `[25]` | Set_enable_bit25 |
| `[24]` | Set_enable_bit24 |
| `[23]` | Set_enable_bit23 |
| `[22]` | Set_enable_bit22 |
| `[21]` | Set_enable_bit21 |
| `[20]` | Set_enable_bit20 |
| `[19]` | Set_enable_bit19 |
| `[18]` | Set_enable_bit18 |
| `[17]` | Set_enable_bit17 |
| `[16]` | Set_enable_bit16 |
| `[15]` | Set_enable_bit15 |
| `[14]` | Set_enable_bit14 |
| `[13]` | Set_enable_bit13 |
| `[12]` | Set_enable_bit12 |
| `[11]` | Set_enable_bit11 |
| `[10]` | Set_enable_bit10 |
| `[9]` | Set_enable_bit9 |
| `[8]` | Set_enable_bit8 |
| `[7]` | Set_enable_bit7 |
| `[6]` | Set_enable_bit6 |
| `[5]` | Set_enable_bit5 |
| `[4]` | Set_enable_bit4 |
| `[3]` | Set_enable_bit3 |
| `[2]` | Set_enable_bit2 |
| `[1]` | Set_enable_bit1 |
| `[0]` | Set_enable_bit0 |

#### Set_enable_bit<x>, bit [x], for x = 31 to 0

For the extended SPI range, controls the forwarding of interrupt number x to the CPU interface. Reads and writes have the following behavior:

| Set_enable_bit\<x\> | Meaning |
| --- | --- |
| 0b0 | If read, indicates that forwarding of the corresponding interrupt is disabled.<br>If written, has no effect. |
| 0b1 | If read, indicates that forwarding of the corresponding interrupt is enabled.<br>If written, enables forwarding of the corresponding interrupt.<br>After a write of 1 to this bit, a subsequent read of this bit returns 1. |

The reset behavior of this field is:

- On a GIC reset, this field resets to the expression `0x00000000`.

#### Additional information

For INTID m, when DIV and MOD are the integer division and modulo operations:

- The corresponding GICD_ISENABLER\<n\>E number, n, is given by n = (m-4096) DIV 32.
- The offset of the required GICD_ISENABLER\<n\>E is (`0x1200` + (4*n)).
- The bit number of the required group modifier bit in this register is (m-4096) MOD 32.

## Accessing GICD_ISENABLER<n>E

When affinity routing is not enabled for the Security state of an interrupt in GICD_ISENABLER\<n\>E, the corresponding bit is **RES0**.

When [GICD_CTLR](ext-gicd_ctlr.md).DS==0, bits corresponding to Secure SPIs are RAZ/WI to Non-secure accesses.

Bits corresponding to unimplemented interrupts are RAZ/WI.

#### GICD_ISENABLER<n>E can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| GIC Distributor | Dist_base | `0x1200` + (4 * n) | GICD_ISENABLER\<n\>E |

Accesses to this register are **RW**.
