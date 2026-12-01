# GICD_ISENABLER<n>, n = 0 - 31 — Interrupt Set-Enable Registers

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicd_isenablern.html)

Enables forwarding of the corresponding interrupt to the CPU interfaces.

### Configuration

These registers are available in all GIC configurations. If [GICD_CTLR](ext-gicd_ctlr.md).DS==0, these registers are Common.

The number of implemented GICD_ISENABLER\<n\> registers is ([GICD_TYPER](ext-gicd_typer.md).ITLinesNumber+1). Registers are numbered from 0.

GICD_ISENABLER0 is Banked for each connected PE with [GICR_TYPER](ext-gicr_typer.md).Processor_Number < 8.

Accessing GICD_ISENABLER0 from a PE with [GICR_TYPER](ext-gicr_typer.md).Processor_Number > 7 is **CONSTRAINED UNPREDICTABLE**:

- Register is RAZ/WI.
- An **UNKNOWN** banked copy of the register is accessed.

### Attributes

GICD_ISENABLER\<n\> is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | Set_enable_bit31 |
| `[30]` | Set_enable_bit30 |
| `[29]` | Set_enable_bit29 |
| `[28]` | Set_enable_bit28 |
| `[27]` | Set_enable_bit27 |
| `[26]` | Set_enable_bit26 |
| `[25]` | Set_enable_bit25 |
| `[24]` | Set_enable_bit24 |
| `[23]` | Set_enable_bit23 |
| `[22]` | Set_enable_bit22 |
| `[21]` | Set_enable_bit21 |
| `[20]` | Set_enable_bit20 |
| `[19]` | Set_enable_bit19 |
| `[18]` | Set_enable_bit18 |
| `[17]` | Set_enable_bit17 |
| `[16]` | Set_enable_bit16 |
| `[15]` | Set_enable_bit15 |
| `[14]` | Set_enable_bit14 |
| `[13]` | Set_enable_bit13 |
| `[12]` | Set_enable_bit12 |
| `[11]` | Set_enable_bit11 |
| `[10]` | Set_enable_bit10 |
| `[9]` | Set_enable_bit9 |
| `[8]` | Set_enable_bit8 |
| `[7]` | Set_enable_bit7 |
| `[6]` | Set_enable_bit6 |
| `[5]` | Set_enable_bit5 |
| `[4]` | Set_enable_bit4 |
| `[3]` | Set_enable_bit3 |
| `[2]` | Set_enable_bit2 |
| `[1]` | Set_enable_bit1 |
| `[0]` | Set_enable_bit0 |

#### Set_enable_bit<x>, bit [x], for x = 31 to 0

For SPIs and PPIs, controls the forwarding of interrupt number 32n + x to the CPU interfaces. Reads and writes have the following behavior:

| Set_enable_bit\<x\> | Meaning |
| --- | --- |
| 0b0 | If read, indicates that forwarding of the corresponding interrupt is disabled.<br>If written, has no effect. |
| 0b1 | If read, indicates that forwarding of the corresponding interrupt is enabled.<br>If written, enables forwarding of the corresponding interrupt.<br>After a write of 1 to this bit, a subsequent read of this bit returns 1. |

For SGIs, the behavior of this bit is **IMPLEMENTATION DEFINED**.

The reset behavior of this field is:

- On a GIC reset, this field resets to an architecturally **UNKNOWN** value.

#### Additional information

For INTID m, when DIV and MOD are the integer division and modulo operations:

- The corresponding GICD_ISENABLER\<n\> number, n, is given by n = m DIV 32.
- The offset of the required GICD_ISENABLER is (`0x100` + (4*n)).
- The bit number of the required group modifier bit in this register is m MOD 32.

At start-up, and after a reset, a PE can use this register to discover which peripheral INTIDs the GIC supports. If [GICD_CTLR](ext-gicd_ctlr.md).DS==0 in a system that supports EL3, the PE must do this for the Secure view of the available interrupts, and Non-secure software running on the PE must do this discovery after the Secure software has configured interrupts as Group 0/Secure Group 1 and Non-secure Group 1.

## Accessing GICD_ISENABLER<n>

For SGIs and PPIs:

- When ARE is 1 for the Security state of an interrupt, the field for that interrupt is **RES0** and an implementation is permitted to make the field RAZ/WI in this case.
- Equivalent functionality is provided by GICR_ISENABLER0.

Bits corresponding to unimplemented interrupts are RAZ/WI.

When [GICD_CTLR](ext-gicd_ctlr.md).DS==0, bits corresponding to Group 0 or Secure Group 1 interrupts are RAZ/WI to Non-secure accesses.

It is **IMPLEMENTATION DEFINED** whether implemented SGIs are permanently enabled, or can be enabled and disabled by writes to [GICD_ISENABLER\<n\>](ext-gicd_isenablern.md) and [GICD_ICENABLER\<n\>](ext-gicd_icenablern.md) where n=0.

For SPIs and PPIs, each bit controls the forwarding of the corresponding interrupt from the Distributor to the CPU interfaces.

#### GICD_ISENABLER<n> can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| GIC Distributor | Dist_base | `0x0100` + (4 * n) | GICD_ISENABLER\<n\> |

Accesses to this register are **RW**.
