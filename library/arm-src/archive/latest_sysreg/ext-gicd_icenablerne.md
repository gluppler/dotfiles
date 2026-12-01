# GICD_ICENABLER<n>E, n = 0 - 31 — Interrupt Clear-Enable Registers

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicd_icenablerne.html)

Disables forwarding of the corresponding SPI in the extended SPI range to the CPU interfaces.

### Configuration

This register is present only when GICv3.1 is implemented. Otherwise, direct accesses to GICD_ICENABLER\<n\>E are **RES0**.

When [GICD_TYPER](ext-gicd_typer.md).ESPI==0, these registers are **RES0**.

When [GICD_TYPER](ext-gicd_typer.md).ESPI==1, the number of implemented [GICD_ICENABLER\<n\>E](ext-gicd_icenablerne.md) registers is ([GICD_TYPER](ext-gicd_typer.md).ESPI_range+1). Registers are numbered from 0.

### Attributes

GICD_ICENABLER\<n\>E is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | Clear_enable_bit31 |
| `[30]` | Clear_enable_bit30 |
| `[29]` | Clear_enable_bit29 |
| `[28]` | Clear_enable_bit28 |
| `[27]` | Clear_enable_bit27 |
| `[26]` | Clear_enable_bit26 |
| `[25]` | Clear_enable_bit25 |
| `[24]` | Clear_enable_bit24 |
| `[23]` | Clear_enable_bit23 |
| `[22]` | Clear_enable_bit22 |
| `[21]` | Clear_enable_bit21 |
| `[20]` | Clear_enable_bit20 |
| `[19]` | Clear_enable_bit19 |
| `[18]` | Clear_enable_bit18 |
| `[17]` | Clear_enable_bit17 |
| `[16]` | Clear_enable_bit16 |
| `[15]` | Clear_enable_bit15 |
| `[14]` | Clear_enable_bit14 |
| `[13]` | Clear_enable_bit13 |
| `[12]` | Clear_enable_bit12 |
| `[11]` | Clear_enable_bit11 |
| `[10]` | Clear_enable_bit10 |
| `[9]` | Clear_enable_bit9 |
| `[8]` | Clear_enable_bit8 |
| `[7]` | Clear_enable_bit7 |
| `[6]` | Clear_enable_bit6 |
| `[5]` | Clear_enable_bit5 |
| `[4]` | Clear_enable_bit4 |
| `[3]` | Clear_enable_bit3 |
| `[2]` | Clear_enable_bit2 |
| `[1]` | Clear_enable_bit1 |
| `[0]` | Clear_enable_bit0 |

#### Clear_enable_bit<x>, bit [x], for x = 31 to 0

For the extended SPI range, controls the forwarding of interrupt number x to the CPU interface. Reads and writes have the following behavior:

| Clear_enable_bit\<x\> | Meaning |
| --- | --- |
| 0b0 | If read, indicates that forwarding of the corresponding interrupt is disabled.<br>If written, has no effect. |
| 0b1 | If read, indicates that forwarding of the corresponding interrupt is enabled.<br>If written, enables forwarding of the corresponding interrupt.<br>After a write of 1 to this bit, a subsequent read of this bit returns 0. |

The reset behavior of this field is:

- On a GIC reset, this field resets to the expression `0x00000000`.

#### Additional information

For INTID m, when DIV and MOD are the integer division and modulo operations:

- The corresponding GICD_ICENABLER\<n\>E number, n, is given by n = (m-4096) DIV 32.
- The offset of the required GICD_ICENABLER\<n\>E is (`0x1400` + (4*n)).
- The bit number of the required group modifier bit in this register is (m-4096) MOD 32.

## Accessing GICD_ICENABLER<n>E

When affinity routing is not enabled for the Security state of an interrupt in GICD_ICENABLER\<n\>E, the corresponding bit is **RES0**.

When [GICD_CTLR](ext-gicd_ctlr.md).DS==0, bits corresponding to Secure SPIs are RAZ/WI to Non-secure accesses.

Bits corresponding to unimplemented interrupts are RAZ/WI.

#### GICD_ICENABLER<n>E can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| GIC Distributor | Dist_base | `0x1400` + (4 * n) | GICD_ICENABLER\<n\>E |

Accesses to this register are **RW**.
