# GICR_ICPENDR0 — Interrupt Clear-Pending Register 0

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicr_icpendr0.html)

Removes the pending state from the corresponding SGI or PPI.

### Configuration

A copy of this register is provided for each Redistributor.

### Attributes

GICR_ICPENDR0 is a 32-bit register.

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

Removes the pending state from interrupt number x. Reads and writes have the following behavior:

| Clear_pending_bit\<x\> | Meaning |
| --- | --- |
| 0b0 | If read, indicates that the corresponding interrupt is not pending.<br>If written, has no effect. |
| 0b1 | If read, indicates that the corresponding interrupt is pending, or active and pending.<br>If written, changes the state of the corresponding interrupt from pending to inactive, or from active and pending to active. This has no effect in the following cases:<br>• If the interrupt is not pending and is not active and pending.<br>• If the interrupt is a level-sensitive interrupt that is pending or active and pending for a reason other than a write to [GICD_ISPENDR\<n\>](ext-gicd_ispendrn.md). In this case, if the interrupt signal continues to be asserted, the interrupt remains pending or active and pending. |

The reset behavior of this field is:

- On a GIC reset, this field resets to an architecturally **UNKNOWN** value.

## Accessing GICR_ICPENDR0

When affinity routing is not enabled for the Security state of an interrupt in GICR_ICPENDR0, the corresponding bit is RAZ/WI and equivalent functionality is provided by [GICD_ICPENDR\<n\>](ext-gicd_icpendrn.md) with n=0.

This register only applies to SGIs (bits [15:0]) and PPIs (bits [31:16]). For SPIs, this functionality is provided by [GICD_ICENABLER\<n\>](ext-gicd_icenablern.md).

When [GICD_CTLR](ext-gicd_ctlr.md).DS == 0, bits corresponding to Secure SGIs and PPIs are RAZ/WI to Non-secure accesses.

#### GICR_ICPENDR0 can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| GIC Redistributor | SGI_base | `0x0280` | GICR_ICPENDR0 |

Accesses to this register are **RW**.
