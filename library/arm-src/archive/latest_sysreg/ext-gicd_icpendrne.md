# GICD_ICPENDR<n>E, n = 0 - 31 — Interrupt Clear-Pending Registers (Extended SPI range)

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicd_icpendrne.html)

Removes the pending state to the corresponding SPI in the extended SPI range.

### Configuration

This register is present only when GICv3.1 is implemented. Otherwise, direct accesses to GICD_ICPENDR\<n\>E are **RES0**.

When [GICD_TYPER](ext-gicd_typer.md).ESPI==0, these registers are **RES0**.

When [GICD_TYPER](ext-gicd_typer.md).ESPI==1, the number of implemented GICD_ICPENDR\<n\>E registers is ([GICD_TYPER](ext-gicd_typer.md).ESPI_range+1). Registers are numbered from 0.

### Attributes

GICD_ICPENDR\<n\>E is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | Clear_pending_bit31 |
| `[30]` | Clear_pending_bit30 |
| `[29]` | Clear_pending_bit29 |
| `[28]` | Clear_pending_bit28 |
| `[27]` | Clear_pending_bit27 |
| `[26]` | Clear_pending_bit26 |
| `[25]` | Clear_pending_bit25 |
| `[24]` | Clear_pending_bit24 |
| `[23]` | Clear_pending_bit23 |
| `[22]` | Clear_pending_bit22 |
| `[21]` | Clear_pending_bit21 |
| `[20]` | Clear_pending_bit20 |
| `[19]` | Clear_pending_bit19 |
| `[18]` | Clear_pending_bit18 |
| `[17]` | Clear_pending_bit17 |
| `[16]` | Clear_pending_bit16 |
| `[15]` | Clear_pending_bit15 |
| `[14]` | Clear_pending_bit14 |
| `[13]` | Clear_pending_bit13 |
| `[12]` | Clear_pending_bit12 |
| `[11]` | Clear_pending_bit11 |
| `[10]` | Clear_pending_bit10 |
| `[9]` | Clear_pending_bit9 |
| `[8]` | Clear_pending_bit8 |
| `[7]` | Clear_pending_bit7 |
| `[6]` | Clear_pending_bit6 |
| `[5]` | Clear_pending_bit5 |
| `[4]` | Clear_pending_bit4 |
| `[3]` | Clear_pending_bit3 |
| `[2]` | Clear_pending_bit2 |
| `[1]` | Clear_pending_bit1 |
| `[0]` | Clear_pending_bit0 |

#### Clear_pending_bit<x>, bit [x], for x = 31 to 0

For the extended PPIs, removes the pending state to interrupt number x. Reads and writes have the following behavior:

| Clear_pending_bit\<x\> | Meaning |
| --- | --- |
| 0b0 | If read, indicates that the corresponding interrupt is not pending.<br>If written, has no effect. |
| 0b1 | If read, indicates that the corresponding interrupt is pending, or active and pending.<br>If written, changes the state of the corresponding interrupt from pending to inactive, or from active and pending to active.<br>This has no effect in the following cases:<br>• If the interrupt is not pending and is not active and pending.<br>• If the interrupt is a level-sensitive interrupt that is pending or active and pending for a reason other than a write to GICD_ISPENDR\<n\>E. In this case, if the interrupt signal continues to be asserted, the interrupt remains pending or active and pending. |

The reset behavior of this field is:

- On a GIC reset, this field resets to the expression `0x00000000`.

#### Additional information

For INTID m, when DIV and MOD are the integer division and modulo operations:

- The corresponding GICD_ICPENDR\<n\>E number, n, is given by n = (m-4096) DIV 32.
- The offset of the required GICD_ICPENDR\<n\>E is (`0x1800` + (4*n)).
- The bit number of the required group modifier bit in this register is (m-4096) MOD 32.

## Accessing GICD_ICPENDR<n>E

When affinity routing is not enabled for the Security state of an interrupt in GICD_ICPENDR\<n\>E, the corresponding bit is **RES0**.

When [GICD_CTLR](ext-gicd_ctlr.md).DS==0, bits corresponding to Secure SPIs are RAZ/WI to Non-secure accesses.

Bits corresponding to unimplemented interrupts are RAZ/WI.

#### GICD_ICPENDR<n>E can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| GIC Distributor | Dist_base | `0x1800` + (4 * n) | GICD_ICPENDR\<n\>E |

Accesses to this register are **RW**.
