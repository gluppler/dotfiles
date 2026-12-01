# GICR_ISACTIVER0 — Interrupt Set-Active Register 0

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicr_isactiver0.html)

Activates the corresponding SGI or PPI. These registers are used when saving and restoring GIC state.

### Configuration

A copy of this register is provided for each Redistributor.

### Attributes

GICR_ISACTIVER0 is a 32-bit register.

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

Adds the active state to interrupt number x. Reads and writes have the following behavior:

| Set_active_bit\<x\> | Meaning |
| --- | --- |
| 0b0 | If read, indicates that the corresponding interrupt is not active, and is not active and pending.<br>If written, has no effect. |
| 0b1 | If read, indicates that the corresponding interrupt is active, or is active and pending.<br>If written, activates the corresponding interrupt, if the interrupt is not already active. If the interrupt is already active, the write has no effect.<br>After a write of 1 to this bit, a subsequent read of this bit returns 1. |

The reset behavior of this field is:

- On a GIC reset, this field resets to the expression `0x00000000`.

## Accessing GICR_ISACTIVER0

When affinity routing is not enabled for the Security state of an interrupt in GICR_ISACTIVER0, the corresponding bit is RAZ/WI and equivalent functionality is provided by [GICD_ISACTIVER\<n\>](ext-gicd_isactivern.md) with n=0.

This register only applies to SGIs (bits [15:0]) and PPIs (bits [31:16]). For SPIs, this functionality is provided by [GICD_ISACTIVER\<n\>](ext-gicd_isactivern.md).

When [GICD_CTLR](ext-gicd_ctlr.md).DS == 0, bits corresponding to Secure SGIs and PPIs are RAZ/WI to Non-secure accesses.

The effect of a write must be visible in finite time. Reading back the written value from either the Set-Active or Clear-Active registers guarantees that a deactivate from a CPU interface Ordered-after the read, will observe the effects of the write on the Active state of the interrupt.

#### GICR_ISACTIVER0 can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| GIC Redistributor | SGI_base | `0x0300` | GICR_ISACTIVER0 |

Accesses to this register are **RW**.
