# GICD_ICPENDR<n>, n = 0 - 31 — Interrupt Clear-Pending Registers

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicd_icpendrn.html)

Removes the pending state from the corresponding interrupt.

### Configuration

These registers are available in all GIC configurations. If [GICD_CTLR](ext-gicd_ctlr.md).DS==0, these registers are Common.

The number of implemented [GICD_ICPENDR\<n\>](ext-gicd_icpendrn.md) registers is ([GICD_TYPER](ext-gicd_typer.md).ITLinesNumber+1). Registers are numbered from 0.

GICD_ICPENDR0 is Banked for each connected PE with [GICR_TYPER](ext-gicr_typer.md).Processor_Number < 8.

Accessing GICD_ICPENDR0 from a PE with [GICR_TYPER](ext-gicr_typer.md).Processor_Number > 7 is **CONSTRAINED UNPREDICTABLE**:

- Register is RAZ/WI.
- An **UNKNOWN** banked copy of the register is accessed.

### Attributes

GICD_ICPENDR\<n\> is a 32-bit register.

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

For SPIs and PPIs, removes the pending state from interrupt number 32n + x. Reads and writes have the following behavior:

| Clear_pending_bit\<x\> | Meaning |
| --- | --- |
| 0b0 | If read, indicates that the corresponding interrupt is not pending on any PE.<br>If written, has no effect. |
| 0b1 | If read, indicates that the corresponding interrupt is pending, or active and pending.<br>If written, changes the state of the corresponding interrupt from pending to inactive, or from active and pending to active. This has no effect in the following cases:<br>• If the interrupt is an SGI. In this case, the write is ignored. The pending state of an SGI can be cleared using [GICD_CPENDSGIR\<n\>](ext-gicd_cpendsgirn.md).<br>• If the interrupt is not pending and is not active and pending.<br>• If the interrupt is a level-sensitive interrupt that is pending or active and pending for a reason other than a write to [GICD_ISPENDR\<n\>](ext-gicd_ispendrn.md). In this case, if the interrupt signal continues to be asserted, the interrupt remains pending or active and pending. |

The reset behavior of this field is:

- On a GIC reset, this field resets to the expression `0x00000000`.

#### Additional information

For INTID m, when DIV and MOD are the integer division and modulo operations:

- The corresponding GICD_ICPENDR\<n\> number, n, is given by n = m DIV 32.
- The offset of the required GICD_ICPENDR is (`0x200` + (4*n)).
- The bit number of the required group modifier bit in this register is m MOD 32.

## Accessing GICD_ICPENDR<n>

Clear-pending bits for SGIs are RO/WI.

When affinity routing is enabled for the Security state of an interrupt:

- Bits corresponding to SGIs and PPIs are RAZ/WI, and equivalent functionality for SGIs and PPIs is provided by [GICR_ICPENDR0](ext-gicr_icpendr0.md).
- Bits corresponding to Group 0 and Group 1 Secure interrupts can only be cleared by Secure accesses.

Bits corresponding to unimplemented interrupts are RAZ/WI.

If [GICD_CTLR](ext-gicd_ctlr.md).DS==0, unless the [GICD_NSACR\<n\>](ext-gicd_nsacrn.md) registers permit Non-secure software to control Group 0 and Secure Group 1 interrupts, any bits that correspond to Group 0 or Secure Group 1 interrupts are accessible only by Secure accesses and are RAZ/WI to Non-secure accesses.

#### GICD_ICPENDR<n> can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| GIC Distributor | Dist_base | `0x0280` + (4 * n) | GICD_ICPENDR\<n\> |

Accesses to this register are **RW**.
