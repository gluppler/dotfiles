# GICR_IGROUPR0 — Interrupt Group Register 0

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicr_igroupr0.html)

Controls whether the corresponding SGI or PPI is in Group 0 or Group 1.

### Configuration

This register is available in all GIC configurations. If the GIC implementation supports two Security states, this register is Secure.

A copy of this register is provided for each Redistributor.

### Attributes

GICR_IGROUPR0 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | Redistributor_group_status_bit31 |
| `[30]` | Redistributor_group_status_bit30 |
| `[29]` | Redistributor_group_status_bit29 |
| `[28]` | Redistributor_group_status_bit28 |
| `[27]` | Redistributor_group_status_bit27 |
| `[26]` | Redistributor_group_status_bit26 |
| `[25]` | Redistributor_group_status_bit25 |
| `[24]` | Redistributor_group_status_bit24 |
| `[23]` | Redistributor_group_status_bit23 |
| `[22]` | Redistributor_group_status_bit22 |
| `[21]` | Redistributor_group_status_bit21 |
| `[20]` | Redistributor_group_status_bit20 |
| `[19]` | Redistributor_group_status_bit19 |
| `[18]` | Redistributor_group_status_bit18 |
| `[17]` | Redistributor_group_status_bit17 |
| `[16]` | Redistributor_group_status_bit16 |
| `[15]` | Redistributor_group_status_bit15 |
| `[14]` | Redistributor_group_status_bit14 |
| `[13]` | Redistributor_group_status_bit13 |
| `[12]` | Redistributor_group_status_bit12 |
| `[11]` | Redistributor_group_status_bit11 |
| `[10]` | Redistributor_group_status_bit10 |
| `[9]` | Redistributor_group_status_bit9 |
| `[8]` | Redistributor_group_status_bit8 |
| `[7]` | Redistributor_group_status_bit7 |
| `[6]` | Redistributor_group_status_bit6 |
| `[5]` | Redistributor_group_status_bit5 |
| `[4]` | Redistributor_group_status_bit4 |
| `[3]` | Redistributor_group_status_bit3 |
| `[2]` | Redistributor_group_status_bit2 |
| `[1]` | Redistributor_group_status_bit1 |
| `[0]` | Redistributor_group_status_bit0 |

#### Redistributor_group_status_bit<x>, bit [x], for x = 31 to 0

Group status bit. In this register:

- Bits [31:16] are group status bits for PPIs.
- Bits [15:0] are group status bits for SGIs.

| Redistributor_group_status_bit\<x\> | Meaning |
| --- | --- |
| 0b0 | When [GICD_CTLR](ext-gicd_ctlr.md).DS==1, the corresponding interrupt is Group 0.<br>When [GICD_CTLR](ext-gicd_ctlr.md).DS==0, the corresponding interrupt is Secure. |
| 0b1 | When [GICD_CTLR](ext-gicd_ctlr.md).DS==1, the corresponding interrupt is Group 1.<br>When [GICD_CTLR](ext-gicd_ctlr.md).DS==0, the corresponding interrupt is Non-secure Group 1. |

When [GICD_CTLR](ext-gicd_ctlr.md).DS == 0, the bit that corresponds to the interrupt is concatenated with the equivalent bit in [GICR_IGRPMODR0](ext-gicr_igrpmodr0.md) to form a 2-bit field that defines an interrupt group. The encoding of this field is at [GICR_IGRPMODR0](ext-gicr_igrpmodr0.md).

The reset behavior of this field is:

- On a GIC reset, this field resets to an architecturally **UNKNOWN** value.

#### Additional information

The considerations for the reset value of this register are the same as those for [GICD_IGROUPR\<n\>](ext-gicd_igrouprn.md) with n=0.

## Accessing GICR_IGROUPR0

When affinity routing is not enabled for the Security state of an interrupt in GICR_IGROUPR0, the corresponding bit is **RES0** and equivalent functionality is provided by [GICD_IGROUPR\<n\>](ext-gicd_igrouprn.md) with n=0.

When [GICD_CTLR](ext-gicd_ctlr.md).DS == 0, the register is RAZ/WI to Non-secure accesses.

Bits corresponding to unimplemented interrupts are RAZ/WI.

> Implementations must ensure that an interrupt that is pending at the time of the write uses either the old value or the new value and must ensure that the interrupt is neither lost nor handled more than one time. The effect of the change must be visible in finite time.

#### GICR_IGROUPR0 can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| GIC Redistributor | SGI_base | `0x0080` | GICR_IGROUPR0 |

Accesses to this register are **RW**.
