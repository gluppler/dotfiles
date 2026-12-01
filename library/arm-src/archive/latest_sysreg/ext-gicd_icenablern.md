# GICD_ICENABLER<n>, n = 0 - 31 — Interrupt Clear-Enable Registers

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicd_icenablern.html)

Disables forwarding of the corresponding interrupt to the CPU interfaces.

### Configuration

These registers are available in all GIC configurations. If [GICD_CTLR](ext-gicd_ctlr.md).DS==0, these registers are Common.

The number of implemented [GICD_ICENABLER\<n\>](ext-gicd_icenablern.md) registers is ([GICD_TYPER](ext-gicd_typer.md).ITLinesNumber+1). Registers are numbered from 0.

GICD_ICENABLER0 is Banked for each connected PE with [GICR_TYPER](ext-gicr_typer.md).Processor_Number < 8.

Accessing GICD_ICENABLER0 from a PE with [GICR_TYPER](ext-gicr_typer.md).Processor_Number > 7 is **CONSTRAINED UNPREDICTABLE**:

- Register is RAZ/WI.
- An **UNKNOWN** banked copy of the register is accessed.

### Attributes

GICD_ICENABLER\<n\> is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | Clear_enable_bit31 |
| `[30]` | Clear_enable_bit30 |
| `[29]` | Clear_enable_bit29 |
| `[28]` | Clear_enable_bit28 |
| `[27]` | Clear_enable_bit27 |
| `[26]` | Clear_enable_bit26 |
| `[25]` | Clear_enable_bit25 |
| `[24]` | Clear_enable_bit24 |
| `[23]` | Clear_enable_bit23 |
| `[22]` | Clear_enable_bit22 |
| `[21]` | Clear_enable_bit21 |
| `[20]` | Clear_enable_bit20 |
| `[19]` | Clear_enable_bit19 |
| `[18]` | Clear_enable_bit18 |
| `[17]` | Clear_enable_bit17 |
| `[16]` | Clear_enable_bit16 |
| `[15]` | Clear_enable_bit15 |
| `[14]` | Clear_enable_bit14 |
| `[13]` | Clear_enable_bit13 |
| `[12]` | Clear_enable_bit12 |
| `[11]` | Clear_enable_bit11 |
| `[10]` | Clear_enable_bit10 |
| `[9]` | Clear_enable_bit9 |
| `[8]` | Clear_enable_bit8 |
| `[7]` | Clear_enable_bit7 |
| `[6]` | Clear_enable_bit6 |
| `[5]` | Clear_enable_bit5 |
| `[4]` | Clear_enable_bit4 |
| `[3]` | Clear_enable_bit3 |
| `[2]` | Clear_enable_bit2 |
| `[1]` | Clear_enable_bit1 |
| `[0]` | Clear_enable_bit0 |

#### Clear_enable_bit<x>, bit [x], for x = 31 to 0

For SPIs and PPIs, controls the forwarding of interrupt number 32n + x to the CPU interfaces. Reads and writes have the following behavior:

| Clear_enable_bit\<x\> | Meaning |
| --- | --- |
| 0b0 | If read, indicates that forwarding of the corresponding interrupt is disabled.<br>If written, has no effect. |
| 0b1 | If read, indicates that forwarding of the corresponding interrupt is enabled.<br>If written, disables forwarding of the corresponding interrupt.<br>After a write of 1 to this bit, a subsequent read of this bit returns 0. |

For SGIs, the behavior of this bit is **IMPLEMENTATION DEFINED**.

The reset behavior of this field is:

- On a GIC reset, this field resets to an architecturally **UNKNOWN** value.

#### Additional information

For INTID m, when DIV and MOD are the integer division and modulo operations:

- The corresponding GICD_ICENABLER\<n\> number, n, is given by n = m DIV 32.
- The offset of the required GICD_ICENABLER is (`0x180` + (4*n)).
- The bit number of the required group modifier bit in this register is m MOD 32.

> Writing a 1 to a GICD_ICENABLER\<n\> bit only disables the forwarding of the corresponding interrupt from the Distributor to any CPU interface. It does not prevent the interrupt from changing state, for example becoming pending or active and pending if it is already active.

## Accessing GICD_ICENABLER<n>

For SGIs and PPIs:

- When ARE is 1 for the Security state of an interrupt, the field for that interrupt is **RES0** and an implementation is permitted to make the field RAZ/WI in this case.
- Equivalent functionality is provided by GICR_ICENABLER0.

Bits corresponding to unimplemented interrupts are RAZ/WI.

When [GICD_CTLR](ext-gicd_ctlr.md).DS==0, bits corresponding to Group 0 and Secure Group 1 interrupts are RAZ/WI to Non-secure accesses.

It is **IMPLEMENTATION DEFINED** whether implemented SGIs are permanently enabled, or can be enabled and disabled by writes to [GICD_ISENABLER\<n\>](ext-gicd_isenablern.md) and [GICD_ICENABLER\<n\>](ext-gicd_icenablern.md) where n=0.

Completion of a write to this register does not guarantee that the effects of the write are visible throughout the affinity hierarchy. To ensure an enable has been cleared, software must write to the register with bits set to 1 to clear the required enables. Software must then poll [GICD_CTLR](ext-gicd_ctlr.md).S_ACCESS.RWP until it has the value zero.

#### GICD_ICENABLER<n> can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| GIC Distributor | Dist_base | `0x0180` + (4 * n) | GICD_ICENABLER\<n\> |

Accesses to this register are **RW**.
