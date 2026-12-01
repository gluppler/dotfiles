# GICR_ICFGR<n>E, n = 2 - 5 — Interrupt configuration registers

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicr_icfgrne.html)

Determines whether the corresponding PPI in the extended PPI range is edge-triggered or level-sensitive.

### Configuration

This register is present only when GICv3.1 is implemented. Otherwise, direct accesses to GICR_ICFGR\<n\>E are **RES0**.

A copy of this register is provided for each Redistributor.

### Attributes

GICR_ICFGR\<n\>E is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:30]` | Int_config15 |
| `[29:28]` | Int_config14 |
| `[27:26]` | Int_config13 |
| `[25:24]` | Int_config12 |
| `[23:22]` | Int_config11 |
| `[21:20]` | Int_config10 |
| `[19:18]` | Int_config9 |
| `[17:16]` | Int_config8 |
| `[15:14]` | Int_config7 |
| `[13:12]` | Int_config6 |
| `[11:10]` | Int_config5 |
| `[9:8]` | Int_config4 |
| `[7:6]` | Int_config3 |
| `[5:4]` | Int_config2 |
| `[3:2]` | Int_config1 |
| `[1:0]` | Int_config0 |

#### Int_config<x>, bits [2x+1:2x], for x = 15 to 0

Indicates whether the interrupt is level-sensitive or edge-triggered.

Int_config[0] (bit [2x]) is **RES0**.

| Int_config\<x\> | Meaning |
| --- | --- |
| 0b00 | The corresponding interrupt is level-sensitive. |
| 0b10 | The corresponding interrupt is edge-triggered. |

The reset behavior of this field is:

- On a GIC reset, this field resets to an architecturally **UNKNOWN** value.

#### Additional information

For each supported extended PPI, it is **IMPLEMENTATION DEFINED** whether software can program the corresponding Int_config field.

## Accessing GICR_ICFGR<n>E

When affinity routing is not enabled for the Security state of an interrupt in GICR_ICFGR\<n\>E, the corresponding bit is **RES0**.

When [GICD_CTLR](ext-gicd_ctlr.md).DS==0, a register bit that corresponds to a Group 0 or Secure Group 1 interrupt is RAZ/WI to Non-secure accesses.

Bits corresponding to unimplemented interrupts are RAZ/WI.

#### GICR_ICFGR<n>E can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| GIC Redistributor | SGI_base | `0x0C00` + (4 * n) | GICR_ICFGR\<n\>E |

Accesses to this register are **RW**.
