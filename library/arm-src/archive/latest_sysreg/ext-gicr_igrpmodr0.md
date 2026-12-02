# GICR_IGRPMODR0 — Interrupt Group Modifier Register 0

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicr_igrpmodr0.html)

When [GICD_CTLR](ext-gicd_ctlr.md).DS==0, this register together with the [GICR_IGROUPR0](ext-gicr_igroupr0.md) register, controls whether the corresponding interrupt is in:

- Secure Group 0.
- Non-secure Group 1.
- When System register access is enabled, Secure Group 1.

### Configuration

When [GICD_CTLR](ext-gicd_ctlr.md).DS==0, this register is Secure.

A copy of this register is provided for each Redistributor.

### Attributes

GICR_IGRPMODR0 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | Group_modifier_bit31 |
| `[30]` | Group_modifier_bit30 |
| `[29]` | Group_modifier_bit29 |
| `[28]` | Group_modifier_bit28 |
| `[27]` | Group_modifier_bit27 |
| `[26]` | Group_modifier_bit26 |
| `[25]` | Group_modifier_bit25 |
| `[24]` | Group_modifier_bit24 |
| `[23]` | Group_modifier_bit23 |
| `[22]` | Group_modifier_bit22 |
| `[21]` | Group_modifier_bit21 |
| `[20]` | Group_modifier_bit20 |
| `[19]` | Group_modifier_bit19 |
| `[18]` | Group_modifier_bit18 |
| `[17]` | Group_modifier_bit17 |
| `[16]` | Group_modifier_bit16 |
| `[15]` | Group_modifier_bit15 |
| `[14]` | Group_modifier_bit14 |
| `[13]` | Group_modifier_bit13 |
| `[12]` | Group_modifier_bit12 |
| `[11]` | Group_modifier_bit11 |
| `[10]` | Group_modifier_bit10 |
| `[9]` | Group_modifier_bit9 |
| `[8]` | Group_modifier_bit8 |
| `[7]` | Group_modifier_bit7 |
| `[6]` | Group_modifier_bit6 |
| `[5]` | Group_modifier_bit5 |
| `[4]` | Group_modifier_bit4 |
| `[3]` | Group_modifier_bit3 |
| `[2]` | Group_modifier_bit2 |
| `[1]` | Group_modifier_bit1 |
| `[0]` | Group_modifier_bit0 |

#### Group_modifier_bit<x>, bit [x], for x = 31 to 0

Group modifier bit. In implementations where affinity routing is enabled for the Security state of an interrupt, the bit that corresponds to the interrupt is concatenated with the equivalent bit in [GICR_IGROUPR0](ext-gicr_igroupr0.md) to form a 2-bit field that defines an interrupt group:

| Group modifier bit | Group status bit | Definition | Short name |
| --- | --- | --- | --- |
| `0b0` | `0b0` | Secure Group 0 | G0S |
| `0b0` | `0b1` | Non-secure Group 1 | G1NS |
| `0b1` | `0b0` | Secure Group 1 | G1S |
| `0b1` | `0b1` | Reserved, treated as Non-secure Group 1 | - |

The reset behavior of this field is:

- On a GIC reset, this field resets to an architecturally **UNKNOWN** value.

## Accessing GICR_IGRPMODR0

When affinity routing is not enabled for the Security state of an interrupt in GICR_IGRPMODR0, the corresponding bit is **RES0** and equivalent functionality is provided by [GICD_IGRPMODR\<n\>](ext-gicd_igrpmodrn.md) with n=0.

This register only applies to SGIs (bits [15:0]) and PPIs (bits [31:16]). For SPIs, this functionality is provided by [GICD_IGRPMODR\<n\>](ext-gicd_igrpmodrn.md).

When [GICD_CTLR](ext-gicd_ctlr.md).S_ACCESS.ARE_S == 0 or [GICD_CTLR](ext-gicd_ctlr.md).DS == 1, GICR_IGRPMODR0 is **RES0**. An implementation can make this register RAZ/WI in this case.

When [GICD_CTLR](ext-gicd_ctlr.md).DS==0, the register is RAZ/WI to Non-secure accesses.

Bits corresponding to unimplemented interrupts are RAZ/WI.

> Implementations must ensure that an interrupt that is pending at the time of the write uses either the old value or the new value and must ensure that the interrupt is neither lost nor handled more than one time. The effect of the change must be visible in finite time.

#### GICR_IGRPMODR0 can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| GIC Redistributor | SGI_base | `0x0D00` | GICR_IGRPMODR0 |

Accesses to this register are **RW**.
