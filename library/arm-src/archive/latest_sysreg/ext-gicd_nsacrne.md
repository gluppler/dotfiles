# GICD_NSACR<n>E, n = 0 - 63 — Non-secure Access Control Registers

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicd_nsacrne.html)

Enables Secure software to permit Non-secure software on a particular PE to create and control Group 0 interrupts.

### Configuration

This register is present only when GICv3.1 is implemented. Otherwise, direct accesses to GICD_NSACR\<n\>E are **RES0**.

When [GICD_TYPER](ext-gicd_typer.md).ESPI==0, these registers are **RES0**.

When [GICD_TYPER](ext-gicd_typer.md).ESPI==1, the number of implemented GICD_ICFGR\<n\>E registers is (([GICD_TYPER](ext-gicd_typer.md).ESPI_range+1)*2). Registers are numbered from 0.

### Attributes

GICD_NSACR\<n\>E is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:30]` | NS_access15 |
| `[29:28]` | NS_access14 |
| `[27:26]` | NS_access13 |
| `[25:24]` | NS_access12 |
| `[23:22]` | NS_access11 |
| `[21:20]` | NS_access10 |
| `[19:18]` | NS_access9 |
| `[17:16]` | NS_access8 |
| `[15:14]` | NS_access7 |
| `[13:12]` | NS_access6 |
| `[11:10]` | NS_access5 |
| `[9:8]` | NS_access4 |
| `[7:6]` | NS_access3 |
| `[5:4]` | NS_access2 |
| `[3:2]` | NS_access1 |
| `[1:0]` | NS_access0 |

#### NS_access<x>, bits [2x+1:2x], for x = 15 to 0

Controls Non-secure access of the interrupt with ID 16n + x.

If the corresponding interrupt does not support configurable Non-secure access, the field is RAZ/WI.

Otherwise, the field is RW and determines the level of Non-secure control permitted if the interrupt is a Secure interrupt. If the interrupt is a Non-secure interrupt, this field is ignored.

The possible values of each 2-bit field are:

| NS_access\<x\> | Meaning |
| --- | --- |
| 0b00 | No Non-secure access is permitted to fields associated with the corresponding interrupt. |
| 0b01 | Non-secure read and write access is permitted to set-pending bits in [GICD_ISPENDR\<n\>E](ext-gicd_ispendrne.md) associated with the corresponding interrupt. A Non-secure write access to [GICD_SETSPI_NSR](ext-gicd_setspi_nsr.md) is permitted to set the pending state of the corresponding interrupt. |
| 0b10 | As `0b01`, but adds Non-secure read and write access permission to fields associated with the corresponding interrupt in the [GICD_ICPENDR\<n\>E](ext-gicd_icpendrne.md) registers. A Non-secure write access to [GICD_CLRSPI_NSR](ext-gicd_clrspi_nsr.md) is permitted to clear the pending state of the corresponding interrupt. Also adds Non-secure read access permission to fields associated with the corresponding interrupt in the [GICD_ISACTIVER\<n\>E](ext-gicd_isactiverne.md) and [GICD_ICACTIVER\<n\>E](ext-gicd_icactiverne.md) registers. |
| 0b11 | This encoding is treated as `0b10`, but adds Non-secure read and write access permission to GICD_IROUTER\<n\>E fields associated with the corresponding interrupt. |

The reset behavior of this field is:

- On a GIC reset, this field resets to the expression `0x00000000`.

#### Additional information

For interrupt ID m, when DIV and MOD are the integer division and modulo operations:

- The corresponding GICD_NSACR\<n\>E number, n, is given by n = (m - 4096) DIV 16.
- The offset of the required GICD_NSACR\<n\>E register is (`0x3600` + (4*n)).

## Accessing GICD_NSACR<n>E

#### GICD_NSACR<n>E can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| GIC Distributor | Dist_base | `0x3600` + (4 * n) | GICD_NSACR\<n\>E |

Accessible as follows:

- When GICD_CTLR.DS == '1', accesses to this register are **RAZ/WI**.
- When GICD_CTLR.DS == '0' and an access is Secure, accesses to this register are **RW**.
- When GICD_CTLR.DS == '0' and an access is Non-secure, accesses to this register are **RAZ/WI**.
- When GICD_CTLR.DS == '0', FEAT_RME is implemented, and an access is Root, accesses to this register are **RW**.
- When GICD_CTLR.DS == '0', FEAT_RME is implemented, and an access is Realm, accesses to this register are **RAZ/WI**.
