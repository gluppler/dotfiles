# GICR_ISPENDR<n>E, n = 1 - 2 — Interrupt Set-Pending Registers

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicr_ispendrne.html)

Adds the pending state to the corresponding PPI.

### Configuration

This register is present only when GICv3.1 is implemented. Otherwise, direct accesses to GICR_ISPENDR\<n\>E are **RES0**.

A copy of this register is provided for each Redistributor.

### Attributes

GICR_ISPENDR\<n\>E is a 32-bit register.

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

For the extended PPIs, adds the pending state to interrupt number x. Reads and writes have the following behavior:

| Set_pending_bit\<x\> | Meaning |
| --- | --- |
| 0b0 | If read, indicates that the corresponding interrupt is not pending on this PE.<br>If written, has no effect. |
| 0b1 | If read, indicates that the corresponding interrupt is pending, or active and pending on this PE.<br>If written, changes the state of the corresponding interrupt from inactive to pending, or from active to active and pending.<br>This has no effect in the following cases:<br>• If the interrupt is already pending because of a write to GICR_ISPENDR\<n\>E.<br>• If the interrupt is already pending because the corresponding interrupt signal is asserted. In this case, the interrupt remains pending if the interrupt signal is deasserted. |

The reset behavior of this field is:

- On a GIC reset, this field resets to an architecturally **UNKNOWN** value.

#### Additional information

For INTID m, when DIV and MOD are the integer division and modulo operations:

- The corresponding GICR_ISPENDR\<n\>E number, n, is given by n = (m-1024) DIV 32.
- The offset of the required GICR_ISPENDR\<n\>E is (`0x200` + (4*n)).
- The bit number of the required group modifier bit in this register is (m-1024) MOD 32.

## Accessing GICR_ISPENDR<n>E

When affinity routing is not enabled for the Security state of an interrupt in GICR_ISPENDR\<n\>E, the corresponding bit is **RES0**.

When [GICD_CTLR](ext-gicd_ctlr.md).DS==0, bits corresponding to Secure PPIs are RAZ/WI to Non-secure accesses.

Bits corresponding to unimplemented interrupts are RAZ/WI.

#### GICR_ISPENDR<n>E can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| GIC Redistributor | SGI_base | `0x0200` + (4 * n) | GICR_ISPENDR\<n\>E |

Accesses to this register are **RW**.
