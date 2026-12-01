# GICD_ICACTIVER<n>, n = 0 - 31 — Interrupt Clear-Active Registers

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicd_icactivern.html)

Deactivates the corresponding interrupt. These registers are used when saving and restoring GIC state.

### Configuration

These registers are available in all GIC configurations. If [GICD_CTLR](ext-gicd_ctlr.md).DS==0, these registers are Common.

The number of implemented GICD_ICACTIVER\<n\> registers is ([GICD_TYPER](ext-gicd_typer.md).ITLinesNumber+1). Registers are numbered from 0.

GICD_ICACTIVER0 is Banked for each connected PE with [GICR_TYPER](ext-gicr_typer.md).Processor_Number < 8.

Accessing GICD_ICACTIVER0 from a PE with [GICR_TYPER](ext-gicr_typer.md).Processor_Number > 7 is **CONSTRAINED UNPREDICTABLE**:

- Register is RAZ/WI.
- An **UNKNOWN** banked copy of the register is accessed.

### Attributes

GICD_ICACTIVER\<n\> is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | Clear_active_bit31 |
| `[30]` | Clear_active_bit30 |
| `[29]` | Clear_active_bit29 |
| `[28]` | Clear_active_bit28 |
| `[27]` | Clear_active_bit27 |
| `[26]` | Clear_active_bit26 |
| `[25]` | Clear_active_bit25 |
| `[24]` | Clear_active_bit24 |
| `[23]` | Clear_active_bit23 |
| `[22]` | Clear_active_bit22 |
| `[21]` | Clear_active_bit21 |
| `[20]` | Clear_active_bit20 |
| `[19]` | Clear_active_bit19 |
| `[18]` | Clear_active_bit18 |
| `[17]` | Clear_active_bit17 |
| `[16]` | Clear_active_bit16 |
| `[15]` | Clear_active_bit15 |
| `[14]` | Clear_active_bit14 |
| `[13]` | Clear_active_bit13 |
| `[12]` | Clear_active_bit12 |
| `[11]` | Clear_active_bit11 |
| `[10]` | Clear_active_bit10 |
| `[9]` | Clear_active_bit9 |
| `[8]` | Clear_active_bit8 |
| `[7]` | Clear_active_bit7 |
| `[6]` | Clear_active_bit6 |
| `[5]` | Clear_active_bit5 |
| `[4]` | Clear_active_bit4 |
| `[3]` | Clear_active_bit3 |
| `[2]` | Clear_active_bit2 |
| `[1]` | Clear_active_bit1 |
| `[0]` | Clear_active_bit0 |

#### Clear_active_bit<x>, bit [x], for x = 31 to 0

Removes the active state from interrupt number 32n + x. Reads and writes have the following behavior:

| Clear_active_bit\<x\> | Meaning |
| --- | --- |
| 0b0 | If read, indicates that the corresponding interrupt is not active, and is not active and pending.<br>If written, has no effect. |
| 0b1 | If read, indicates that the corresponding interrupt is active, or is active and pending.<br>If written, deactivates the corresponding interrupt, if the interrupt is active. If the interrupt is already deactivated, the write has no effect. |

The reset behavior of this field is:

- On a GIC reset, this field resets to the expression `0x00000000`.

#### Additional information

For INTID m, when DIV and MOD are the integer division and modulo operations:

- The corresponding GICD_ICACTIVER\<n\> number, n, is given by n = m DIV 32.
- The offset of the required GICD_ICACTIVER is (`0x380` + (4*n)).
- The bit number of the required group modifier bit in this register is m MOD 32.

## Accessing GICD_ICACTIVER<n>

When affinity routing is enabled for the Security state of an interrupt, the bits corresponding to SGIs and PPIs in that Security state are RAZ/WI, and equivalent functionality for SGIs and PPIs is provided by [GICR_ICACTIVER0](ext-gicr_icactiver0.md).

Bits corresponding to unimplemented interrupts are RAZ/WI.

If [GICD_CTLR](ext-gicd_ctlr.md).DS==0, unless the [GICD_NSACR\<n\>](ext-gicd_nsacrn.md) registers permit Non-secure software to control Group 0 and Secure Group 1 interrupts, any bits that correspond to Group 0 or Secure Group 1 interrupts are accessible only by Secure accesses and are RAZ/WI to Non-secure accesses.

The effect of a write must be visible in finite time.

#### GICD_ICACTIVER<n> can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| GIC Distributor | Dist_base | `0x0380` + (4 * n) | GICD_ICACTIVER\<n\> |

Accesses to this register are **RW**.
