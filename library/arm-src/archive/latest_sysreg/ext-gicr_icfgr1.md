# GICR_ICFGR1 — Interrupt Configuration Register 1

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicr_icfgr1.html)

Determines whether the corresponding PPI is edge-triggered or level-sensitive.

### Configuration

A copy of this register is provided for each Redistributor.

For each supported PPI, it is **IMPLEMENTATION DEFINED** whether software can program the corresponding Int_config field.

Changing Int_config when the interrupt is individually enabled is **UNPREDICTABLE**.

Changing the interrupt configuration between level-sensitive and edge-triggered (in either direction) at a time when there is a pending interrupt will leave the interrupt in an **UNKNOWN** pending state.

### Attributes

GICR_ICFGR1 is a 32-bit register.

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

| Int_config\<x\> | Meaning |
| --- | --- |
| 0b00 | Corresponding interrupt is level-sensitive. |
| 0b10 | Corresponding interrupt is edge-triggered. |

Int_config[0] (bit [2x]) is **RES0**.

The reset behavior of this field is:

- On a GIC reset, this field resets to an architecturally **UNKNOWN** value.

## Accessing GICR_ICFGR1

This register is used when affinity routing is enabled.

When affinity routing is disabled for the Security state of an interrupt, the field for that interrupt is **RES0** and an implementation is permitted to make the field RAZ/WI in this case. Equivalent functionality is provided by GICD_ICFGR\<n\> with n=1.

When [GICD_CTLR](ext-gicd_ctlr.md).DS==0, a register bit that corresponds to a Group 0 or Secure Group 1 interrupt is RAZ/WI to Non-secure accesses.

#### GICR_ICFGR1 can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| GIC Redistributor | SGI_base | `0x0C04` | GICR_ICFGR1 |

Accesses to this register are **RW**.
