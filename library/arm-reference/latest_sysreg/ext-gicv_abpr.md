# GICV_ABPR — Virtual Machine Aliased Binary Point Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicv_abpr.html)

Defines the point at which the priority value fields split into two parts, the group priority field and the subpriority field. The group priority field determines Group 1 interrupt preemption.

This register corresponds to [GICC_ABPR](ext-gicc_abpr.md) in the physical CPU interface.

> [GICH_LR\<n\>](ext-gich_lrn.md).Group determines whether a virtual interrupt is Group 0 or Group 1.

### Configuration

This register is present only when FEAT_GICv3_LEGACY is implemented and EL2 is implemented. Otherwise, direct accesses to GICV_ABPR are **RES0**.

This register is available when the GIC implementation supports interrupt virtualization.

### Attributes

GICV_ABPR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:3]` | RES0 |
| `[2:0]` | Binary_Point |

#### Bits [31:3]

Reserved, **RES0**.

#### Binary_Point, bits [2:0]

Controls how the 8-bit interrupt priority field is split into a group priority field, that determines interrupt preemption, and a subpriority field.

For information about how this field determines the interrupt priority bits assigned to the group priority field, see 'Priority grouping' in Arm® Generic Interrupt Controller Architecture Specification, GIC architecture version 3.0 and version 4.0 (ARM IHI 0069).

The reset behavior of this field is:

- On a Warm reset, this field resets to `'000'`.

#### Additional information

The Binary_Point field of this register is aliased to [GICH_VMCR](ext-gich_vmcr.md).VBPR1.

## Accessing GICV_ABPR

This register is used only when System register access is not enabled. When System register access is enabled:

- For AArch32 implementations, [ICC_BPR1](AArch32-icc_bpr1.md) provides equivalent functionality.
- For AArch64 implementations, [ICC_BPR1_EL1](AArch64-icc_bpr1_el1.md) provides equivalent functionality.

The value contained in this register is one greater than the actual applied binary point value, as described in 'Priority grouping' in Arm® Generic Interrupt Controller Architecture Specification, GIC architecture version 3.0 and version 4.0 (ARM IHI 0069).

This register is used for Group 1 interrupts when [GICV_CTLR](ext-gicv_ctlr.md).CBPR == 0. [GICV_BPR](ext-gicv_bpr.md) provides equivalent functionality for Group 0 interrupts, and for Group 1 interrupts when [GICV_CTLR](ext-gicv_ctlr.md).CBPR == 1.

#### GICV_ABPR can be accessed through the memory-mapped interfaces

| Component | Offset | Instance |
| --- | --- | --- |
| GIC Virtual CPU interface | `0x001C` | GICV_ABPR |

Accessible as follows:

- When GICD_CTLR.DS == '0', accesses to this register are **RW**.
- When an access is Secure, accesses to this register are **RW**.
- When an access is Non-secure, accesses to this register are **RW**.
