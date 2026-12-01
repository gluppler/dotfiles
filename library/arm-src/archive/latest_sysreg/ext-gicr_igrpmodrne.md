# GICR_IGRPMODR<n>E, n = 1 - 2 — Interrupt Group Modifier Registers

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicr_igrpmodrne.html)

When [GICD_CTLR](ext-gicd_ctlr.md).DS==0, this register together with the GICR_IGROUPR\<n\>E registers, controls whether the corresponding interrupt is in:

- Secure Group 0.
- Non-secure Group 1.
- When System register access is enabled, Secure Group 1.

### Configuration

This register is present only when GICv3.1 is implemented. Otherwise, direct accesses to GICR_IGRPMODR\<n\>E are **RES0**.

When [GICD_CTLR](ext-gicd_ctlr.md).DS==0, this register is Secure.

A copy of this register is provided for each Redistributor.

### Attributes

GICR_IGRPMODR\<n\>E is a 32-bit register.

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

Group modifier bit. In implementations where affinity routing is enabled for the Security state of an interrupt, the bit that corresponds to the interrupt is concatenated with the equivalent bit in [GICR_IGROUPR\<n\>E](ext-gicr_igrouprne.md) to form a 2-bit field that defines an interrupt group:

| Group modifier bit | Group status bit | Definition | Short name |
| --- | --- | --- | --- |
| `0b0` | `0b0` | Secure Group 0 | G0S |
| `0b0` | `0b1` | Non-secure Group 1 | G1NS |
| `0b1` | `0b0` | Secure Group 1 | G1S |
| `0b1` | `0b1` | Reserved, treated as Non-secure Group 1 | - |

The reset behavior of this field is:

- On a GIC reset, this field resets to an architecturally **UNKNOWN** value.

#### Additional information

For INTID m, when DIV and MOD are the integer division and modulo operations:

- The corresponding GICR_IGRPMODR\<n\>E number, n, is given by n = (m-1024) DIV 32.
- The offset of the required GICR_IGRPMODR\<n\>E is (`0xD00` + (4*n)).
- The bit number of the required group modifier bit in this register is (m-1024) MOD 32.

## Accessing GICR_IGRPMODR<n>E

When affinity routing is not enabled for the Security state of an interrupt in GICR_IGRPMODR\<n\>E, the corresponding bit is **RES0**.

When [GICD_CTLR](ext-gicd_ctlr.md).DS==0, the register is RAZ/WI to Non-secure accesses.

Bits corresponding to unimplemented interrupts are RAZ/WI.

#### GICR_IGRPMODR<n>E can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| GIC Redistributor | SGI_base | `0x0D00` + (4 * n) | GICR_IGRPMODR\<n\>E |

Accesses to this register are **RW**.
