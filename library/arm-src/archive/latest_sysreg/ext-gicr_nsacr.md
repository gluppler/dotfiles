# GICR_NSACR — Non-secure Access Control Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicr_nsacr.html)

Enables Secure software to permit Non-secure software to create SGIs targeting the PE connected to this Redistributor by writing to [ICC_SGI1R_EL1](AArch64-icc_sgi1r_el1.md), [ICC_ASGI1R_EL1](AArch64-icc_asgi1r_el1.md) or [ICC_SGI0R_EL1](AArch64-icc_sgi0r_el1.md).

For more information, see 'Forwarding an SGI to a target PE' in Arm® Generic Interrupt Controller Architecture Specification, GIC architecture version 3.0 and version 4.0 (ARM IHI 0069).

### Configuration

For a description on when a write to [ICC_SGI0R_EL1](AArch64-icc_sgi0r_el1.md), [ICC_SGI1R_EL1](AArch64-icc_sgi1r_el1.md) or [ICC_ASGI1R_EL1](AArch64-icc_asgi1r_el1.md) is permitted to generate an interrupt, see 'Use of control registers for SGI forwarding' in Arm® Generic Interrupt Controller Architecture Specification, GIC architecture version 3.0 and version 4.0 (ARM IHI 0069).

### Attributes

GICR_NSACR is a 32-bit register.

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

Configures the level of Non-secure access permitted when the SGI is in Secure Group 0 or Secure Group 1, as defined from [GICR_IGROUPR0](ext-gicr_igroupr0.md) and [GICR_IGRPMODR0](ext-gicr_igrpmodr0.md). A field is provided for each SGI. The possible values of each 2-bit field are:

| NS_access\<x\> | Meaning |
| --- | --- |
| 0b00 | Non-secure writes are not permitted to generate Secure Group 0 SGIs or Secure Group 1 SGIs. |
| 0b01 | Non-secure writes are permitted to generate a Secure Group 0 SGI. |
| 0b10 | As `0b01`, but additionally Non-secure writes to are permitted to generate a Secure Group 1 SGI. |
| 0b11 | Reserved.<br>If the field is programmed to the reserved value, then the hardware will treat the field as if it has been programmed to an **IMPLEMENTATION DEFINED** choice of the valid values. However, to maintain the principle that as the value increases additional accesses are permitted Arm strongly recommends that implementations treat this value as `0b10`. It is **IMPLEMENTATION DEFINED** whether the value read back is the value programmed or the valid value chosen. |

The reset behavior of this field is:

- On a GIC reset, this field resets to an architecturally **UNKNOWN** value.

## Accessing GICR_NSACR

This register is used when affinity routing is enabled. When affinity routing is not enabled for the Security state of the interrupt, [GICD_NSACR\<n\>](ext-gicd_nsacrn.md) with n=0 provides equivalent functionality.

This register does not support PPIs.

#### GICR_NSACR can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| GIC Redistributor | SGI_base | `0x0E00` | GICR_NSACR |

Accessible as follows:

- When GICD_CTLR.DS == '1', accesses to this register are **RAZ/WI**.
- When GICD_CTLR.DS == '0' and an access is Secure, accesses to this register are **RW**.
- When GICD_CTLR.DS == '0' and an access is Non-secure, accesses to this register are **RAZ/WI**.
- When GICD_CTLR.DS == '0', FEAT_RME is implemented, and an access is Root, accesses to this register are **RW**.
- When GICD_CTLR.DS == '0', FEAT_RME is implemented, and an access is Realm, accesses to this register are **RAZ/WI**.
