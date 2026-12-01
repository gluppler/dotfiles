# GICR_ISPENDR0 — Interrupt Set-Pending Register 0

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicr_ispendr0.html)

Adds the pending state to the corresponding SGI or PPI.

### Configuration

A copy of this register is provided for each Redistributor.

### Attributes

GICR_ISPENDR0 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | Set_pending_bit31 |
| `[30]` | Set_pending_bit30 |
| `[29]` | Set_pending_bit29 |
| `[28]` | Set_pending_bit28 |
| `[27]` | Set_pending_bit27 |
| `[26]` | Set_pending_bit26 |
| `[25]` | Set_pending_bit25 |
| `[24]` | Set_pending_bit24 |
| `[23]` | Set_pending_bit23 |
| `[22]` | Set_pending_bit22 |
| `[21]` | Set_pending_bit21 |
| `[20]` | Set_pending_bit20 |
| `[19]` | Set_pending_bit19 |
| `[18]` | Set_pending_bit18 |
| `[17]` | Set_pending_bit17 |
| `[16]` | Set_pending_bit16 |
| `[15]` | Set_pending_bit15 |
| `[14]` | Set_pending_bit14 |
| `[13]` | Set_pending_bit13 |
| `[12]` | Set_pending_bit12 |
| `[11]` | Set_pending_bit11 |
| `[10]` | Set_pending_bit10 |
| `[9]` | Set_pending_bit9 |
| `[8]` | Set_pending_bit8 |
| `[7]` | Set_pending_bit7 |
| `[6]` | Set_pending_bit6 |
| `[5]` | Set_pending_bit5 |
| `[4]` | Set_pending_bit4 |
| `[3]` | Set_pending_bit3 |
| `[2]` | Set_pending_bit2 |
| `[1]` | Set_pending_bit1 |
| `[0]` | Set_pending_bit0 |

#### Set_pending_bit<x>, bit [x], for x = 31 to 0

For PPIs and SGIs, adds the pending state to interrupt number x. Reads and writes have the following behavior:

| Set_pending_bit\<x\> | Meaning |
| --- | --- |
| 0b0 | If read, indicates that the corresponding interrupt is not pending on this PE.<br>If written, has no effect. |
| 0b1 | If read, indicates that the corresponding interrupt is pending, or active and pending on this PE.<br>If written, changes the state of the corresponding interrupt from inactive to pending, or from active to active and pending. This has no effect in the following cases:<br>• If the interrupt is already pending because of a write to [GICR_ISPENDR0](ext-gicr_ispendr0.md).<br>• If the interrupt is already pending because the corresponding interrupt signal is asserted. In this case, the interrupt remains pending if the interrupt signal is deasserted. |

The reset behavior of this field is:

- On a GIC reset, this field resets to an architecturally **UNKNOWN** value.

## Accessing GICR_ISPENDR0

When affinity routing is not enabled for the Security state of an interrupt in GICR_ISPENDR0, the corresponding bit is RAZ/WI and equivalent functionality is provided by [GICD_ISPENDR\<n\>](ext-gicd_ispendrn.md) with n=0.

This register only applies to SGIs (bits [15:0]) and PPIs (bits [31:16]). For SPIs, this functionality is provided by [GICD_ISPENDR\<n\>](ext-gicd_ispendrn.md).

When [GICD_CTLR](ext-gicd_ctlr.md).DS == 0, bits corresponding to Secure SGIs and PPIs are RAZ/WI to Non-secure accesses.

#### GICR_ISPENDR0 can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| GIC Redistributor | SGI_base | `0x0200` | GICR_ISPENDR0 |

Accesses to this register are **RW**.
