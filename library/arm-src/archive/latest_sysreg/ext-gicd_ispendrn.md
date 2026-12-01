# GICD_ISPENDR<n>, n = 0 - 31 — Interrupt Set-Pending Registers

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicd_ispendrn.html)

Adds the pending state to the corresponding interrupt.

### Configuration

These registers are available in all GIC configurations. If [GICD_CTLR](ext-gicd_ctlr.md).DS==0, these registers are Common.

The number of implemented [GICD_ISPENDR\<n\>](ext-gicd_ispendrn.md) registers is ([GICD_TYPER](ext-gicd_typer.md).ITLinesNumber+1). Registers are numbered from 0.

GICD_ISPENDR0 is Banked for each connected PE with [GICR_TYPER](ext-gicr_typer.md).Processor_Number < 8.

Accessing GICD_ISPENDR0 from a PE with [GICR_TYPER](ext-gicr_typer.md).Processor_Number > 7 is **CONSTRAINED UNPREDICTABLE**:

- Register is RAZ/WI.
- An **UNKNOWN** banked copy of the register is accessed.

### Attributes

GICD_ISPENDR\<n\> is a 32-bit register.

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

For SPIs and PPIs, adds the pending state to interrupt number 32n + x. Reads and writes have the following behavior:

| Set_pending_bit\<x\> | Meaning |
| --- | --- |
| 0b0 | If read, indicates that the corresponding interrupt is not pending on any PE.<br>If written, has no effect. |
| 0b1 | If read, indicates that the corresponding interrupt is pending, or active and pending.<br>If written, changes the state of the corresponding interrupt from inactive to pending, or from active to active and pending. This has no effect in the following cases:<br>• If the interrupt is an SGI. The pending state of an SGI can be set using [GICD_SPENDSGIR\<n\>](ext-gicd_spendsgirn.md).<br>• If the interrupt is not inactive and is not active.<br>• If the interrupt is already pending because of a write to [GICD_ISPENDR\<n\>](ext-gicd_ispendrn.md).<br>• If the interrupt is already pending because the corresponding interrupt signal is asserted. In this case, the interrupt remains pending if the interrupt signal is deasserted. |

The reset behavior of this field is:

- On a GIC reset, this field resets to the expression `0x00000000`.

## Accessing GICD_ISPENDR<n>

Set-pending bits for SGIs are read-only and ignore writes. The Set-pending bits for SGIs are provided as [GICD_SPENDSGIR\<n\>](ext-gicd_spendsgirn.md).

When affinity routing is enabled for the Security state of an interrupt:

- Bits corresponding to SGIs and PPIs are RAZ/WI, and equivalent functionality for SGIs and PPIs is provided by GICR_ISPENDR0.
- Bits corresponding to Group 0 and Group 1 Secure interrupts can only be set by Secure accesses.

Bits corresponding to unimplemented interrupts are RAZ/WI.

If [GICD_CTLR](ext-gicd_ctlr.md).DS==0, unless the [GICD_NSACR\<n\>](ext-gicd_nsacrn.md) registers permit Non-secure software to control Group 0 and Secure Group 1 interrupts, any bits that correspond to Group 0 or Secure Group 1 interrupts are accessible only by Secure accesses and are RAZ/WI to Non-secure accesses.

#### GICD_ISPENDR<n> can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| GIC Distributor | Dist_base | `0x0200` + (4 * n) | GICD_ISPENDR\<n\> |

Accesses to this register are **RW**.
