# GICR_IGROUPR<n>E, n = 1 - 2 — Interrupt Group Registers

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicr_igrouprne.html)

Controls whether the corresponding PPI is in Group 0 or Group 1.

### Configuration

This register is present only when GICv3.1 is implemented. Otherwise, direct accesses to GICR_IGROUPR\<n\>E are **RES0**.

When [GICD_CTLR](ext-gicd_ctlr.md).DS==0, this register is Secure.

A copy of this register is provided for each Redistributor.

### Attributes

GICR_IGROUPR\<n\>E is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | Group_status_bit31 |
| `[30]` | Group_status_bit30 |
| `[29]` | Group_status_bit29 |
| `[28]` | Group_status_bit28 |
| `[27]` | Group_status_bit27 |
| `[26]` | Group_status_bit26 |
| `[25]` | Group_status_bit25 |
| `[24]` | Group_status_bit24 |
| `[23]` | Group_status_bit23 |
| `[22]` | Group_status_bit22 |
| `[21]` | Group_status_bit21 |
| `[20]` | Group_status_bit20 |
| `[19]` | Group_status_bit19 |
| `[18]` | Group_status_bit18 |
| `[17]` | Group_status_bit17 |
| `[16]` | Group_status_bit16 |
| `[15]` | Group_status_bit15 |
| `[14]` | Group_status_bit14 |
| `[13]` | Group_status_bit13 |
| `[12]` | Group_status_bit12 |
| `[11]` | Group_status_bit11 |
| `[10]` | Group_status_bit10 |
| `[9]` | Group_status_bit9 |
| `[8]` | Group_status_bit8 |
| `[7]` | Group_status_bit7 |
| `[6]` | Group_status_bit6 |
| `[5]` | Group_status_bit5 |
| `[4]` | Group_status_bit4 |
| `[3]` | Group_status_bit3 |
| `[2]` | Group_status_bit2 |
| `[1]` | Group_status_bit1 |
| `[0]` | Group_status_bit0 |

#### Group_status_bit<x>, bit [x], for x = 31 to 0

Group status bit.

| Group_status_bit\<x\> | Meaning |
| --- | --- |
| 0b0 | When [GICD_CTLR](ext-gicd_ctlr.md).DS==1, the corresponding interrupt is Group 0.<br>When [GICD_CTLR](ext-gicd_ctlr.md).DS==0, the corresponding interrupt is Secure. |
| 0b1 | When [GICD_CTLR](ext-gicd_ctlr.md).DS==1, the corresponding interrupt is Group 1.<br>When [GICD_CTLR](ext-gicd_ctlr.md).DS==0, the corresponding interrupt is Non-secure Group 1. |

The reset behavior of this field is:

- On a GIC reset, this field resets to an architecturally **UNKNOWN** value.

#### Additional information

If affinity routing is enabled for the Security state of an interrupt, the bit that corresponds to the interrupt is concatenated with the equivalent bit in GICR_IGRPMODR\<n\>E to form a 2-bit field that defines an interrupt group. The encoding of this field is described in GICR_IGRPMODR\<n\>E.

If affinity routing is disabled for the Security state of an interrupt, the bit is **RES0**.

For INTID m, when DIV and MOD are the integer division and modulo operations:

- The corresponding GICR_IGROUPR\<n\>E number, n, is given by n = (m-1024) DIV 32.
- The offset of the required GICR_IGROUPR\<n\>E is (`0x080` + (4*n)).
- The bit number of the required group modifier bit in this register is (m-1024) MOD 32.

## Accessing GICR_IGROUPR<n>E

When affinity routing is not enabled for the Security state of an interrupt in GICR_IGROUPR\<n\>E, the corresponding bit is **RES0**.

When [GICD_CTLR](ext-gicd_ctlr.md).DS==0, the register is RAZ/WI to Non-secure accesses.

Bits corresponding to unimplemented interrupts are RAZ/WI.

#### GICR_IGROUPR<n>E can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| GIC Redistributor | SGI_base | `0x0080` + (4 * n) | GICR_IGROUPR\<n\>E |

Accesses to this register are **RW**.
