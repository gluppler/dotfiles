# GICD_ISACTIVER<n>, n = 0 - 31 — Interrupt Set-Active Registers

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicd_isactivern.html)

Activates the corresponding interrupt. These registers are used when saving and restoring GIC state.

### Configuration

These registers are available in all GIC configurations. If [GICD_CTLR](ext-gicd_ctlr.md).DS==0, these registers are Common.

The number of implemented [GICD_ISACTIVER\<n\>](ext-gicd_isactivern.md) registers is ([GICD_TYPER](ext-gicd_typer.md).ITLinesNumber+1). Registers are numbered from 0.

GICD_ISACTIVER0 is Banked for each connected PE with [GICR_TYPER](ext-gicr_typer.md).Processor_Number < 8.

Accessing GICD_ISACTIVER0 from a PE with [GICR_TYPER](ext-gicr_typer.md).Processor_Number > 7 is **CONSTRAINED UNPREDICTABLE**:

- Register is RAZ/WI.
- An **UNKNOWN** banked copy of the register is accessed.

### Attributes

GICD_ISACTIVER\<n\> is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | Set_active_bit31 |
| `[30]` | Set_active_bit30 |
| `[29]` | Set_active_bit29 |
| `[28]` | Set_active_bit28 |
| `[27]` | Set_active_bit27 |
| `[26]` | Set_active_bit26 |
| `[25]` | Set_active_bit25 |
| `[24]` | Set_active_bit24 |
| `[23]` | Set_active_bit23 |
| `[22]` | Set_active_bit22 |
| `[21]` | Set_active_bit21 |
| `[20]` | Set_active_bit20 |
| `[19]` | Set_active_bit19 |
| `[18]` | Set_active_bit18 |
| `[17]` | Set_active_bit17 |
| `[16]` | Set_active_bit16 |
| `[15]` | Set_active_bit15 |
| `[14]` | Set_active_bit14 |
| `[13]` | Set_active_bit13 |
| `[12]` | Set_active_bit12 |
| `[11]` | Set_active_bit11 |
| `[10]` | Set_active_bit10 |
| `[9]` | Set_active_bit9 |
| `[8]` | Set_active_bit8 |
| `[7]` | Set_active_bit7 |
| `[6]` | Set_active_bit6 |
| `[5]` | Set_active_bit5 |
| `[4]` | Set_active_bit4 |
| `[3]` | Set_active_bit3 |
| `[2]` | Set_active_bit2 |
| `[1]` | Set_active_bit1 |
| `[0]` | Set_active_bit0 |

#### Set_active_bit<x>, bit [x], for x = 31 to 0

Adds the active state to interrupt number 32n + x. Reads and writes have the following behavior:

| Set_active_bit\<x\> | Meaning |
| --- | --- |
| 0b0 | If read, indicates that the corresponding interrupt is not active, and is not active and pending.<br>If written, has no effect. |
| 0b1 | If read, indicates that the corresponding interrupt is active, or is active and pending.<br>If written, activates the corresponding interrupt, if the interrupt is not already active. If the interrupt is already active, the write has no effect.<br>After a write of 1 to this bit, a subsequent read of this bit returns 1. |

The reset behavior of this field is:

- On a GIC reset, this field resets to the expression `0x00000000`.

#### Additional information

For INTID m, when DIV and MOD are the integer division and modulo operations:

- The corresponding GICD_ISACTIVER\<n\> number, n, is given by n = m DIV 32.
- The offset of the required GICD_ISACTIVER is (`0x300` + (4*n)).
- The bit number of the required group modifier bit in this register is m MOD 32.

## Accessing GICD_ISACTIVER<n>

When affinity routing is enabled for the Security state of an interrupt, bits corresponding to SGIs and PPIs are RAZ/WI, and equivalent functionality for SGIs and PPIs is provided by [GICR_ISACTIVER0](ext-gicr_isactiver0.md).

Bits corresponding to unimplemented interrupts are RAZ/WI.

If [GICD_CTLR](ext-gicd_ctlr.md).DS==0, unless the [GICD_NSACR\<n\>](ext-gicd_nsacrn.md) registers permit Non-secure software to control Group 0 and Secure Group 1 interrupts, any bits that correspond to Group 0 or Secure Group 1 interrupts are accessible only by Secure accesses and are RAZ/WI to Non-secure accesses.

The bit reads as one if the status of the interrupt is active or active and pending. [GICD_ISPENDR\<n\>](ext-gicd_ispendrn.md) and [GICD_ICPENDR\<n\>](ext-gicd_icpendrn.md) provide the pending status of the interrupt.

The effect of a write must be visible in finite time. Reading back the written value from either the Set-Active or Clear-Active registers guarantees that a deactivate from a CPU interface Ordered-after the read, will observe the effects of the write on the Active state of the interrupt.

#### GICD_ISACTIVER<n> can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| GIC Distributor | Dist_base | `0x0300` + (4 * n) | GICD_ISACTIVER\<n\> |

Accessible as follows:

- When GICD_CTLR.DS == '0', accesses to this register are **RW**.
- When an access is Secure, accesses to this register are **RW**.
- When an access is Non-secure, accesses to this register are **RW**.
