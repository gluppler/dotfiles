# GICH_VMCR — Virtual Machine Control Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gich_vmcr.html)

Enables the hypervisor to save and restore the virtual machine view of the GIC state. This register is updated when a virtual machine updates the virtual CPU interface registers.

### Configuration

This register is present only when FEAT_GICv3_LEGACY is implemented and EL2 is implemented. Otherwise, direct accesses to GICH_VMCR are **RES0**.

This register is available when the GIC implementation supports interrupt virtualization.

### Attributes

GICH_VMCR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:24]` | VPMR |
| `[23:21]` | VBPR0 |
| `[20:18]` | VBPR1 |
| `[17:10]` | RES0 |
| `[9]` | VEOIM |
| `[8:5]` | RES0 |
| `[4]` | VCBPR |
| `[3]` | VFIQEn |
| `[2]` | VAckCtl |
| `[1]` | VENG1 |
| `[0]` | VENG0 |

#### VPMR, bits [31:24]

Virtual priority mask. The priority mask level for the CPU interface. If the priority of an interrupt is higher than the value indicated by this field, the interface signals the interrupt to the PE.

This alias field is updated when a VM updates [GICV_PMR](ext-gicv_pmr.md).Priority.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### VBPR0, bits [23:21]

Virtual Binary Point Register, Group 0. Defines the point at which the priority value fields split into two parts, the Group priority field and the subpriority field. The Group priority field determines Group 0 interrupt preemption, and also determines Group 1 interrupt preemption if GICH_VMCR.VCBPR == 1.

This alias field is updated when a VM updates [GICV_BPR](ext-gicv_bpr.md).Binary_Point.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### VBPR1, bits [20:18]

Virtual Binary Point Register, Group 1. Defines the point at which the priority value fields split into two parts, the Group priority field and the subpriority field. The Group priority field determines Group 1 interrupt preemption if GICH_VMCR.VCBPR == 0.

This alias field is updated when a VM updates [GICV_ABPR](ext-gicv_abpr.md).Binary_Point.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [17:10]

Reserved, **RES0**.

#### VEOIM, bit [9]

Virtual EOImode. Possible values of this bit are:

| VEOIM | Meaning |
| --- | --- |
| 0b0 | A write of an INTID to [GICV_EOIR](ext-gicv_eoir.md) or [GICV_AEOIR](ext-gicv_aeoir.md) drops the priority of the interrupt with that INTID, and also deactivates that interrupt. |
| 0b1 | A write of an INTID to [GICV_EOIR](ext-gicv_eoir.md) or [GICV_AEOIR](ext-gicv_aeoir.md) only drops the priority of the interrupt with that INTID. Software must write to [GICV_DIR](ext-gicv_dir.md) to deactivate the interrupt. |

This alias field is updated when a VM updates [GICV_CTLR](ext-gicv_ctlr.md).EOImode.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [8:5]

Reserved, **RES0**.

#### VCBPR, bit [4]

Virtual Common Binary Point Register. Possible values of this bit are:

| VCBPR | Meaning |
| --- | --- |
| 0b0 | [GICV_ABPR](ext-gicv_abpr.md) determines the preemption group for Group 1 interrupts. |
| 0b1 | [GICV_BPR](ext-gicv_bpr.md) determines the preemption group for Group 1 interrupts. |

This alias field is updated when a VM updates [GICV_CTLR](ext-gicv_ctlr.md).CBPR.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### VFIQEn, bit [3]

Virtual FIQ enable. Possible values of this bit are:

| VFIQEn | Meaning |
| --- | --- |
| 0b0 | Group 0 virtual interrupts are presented as virtual IRQs. |
| 0b1 | Group 0 virtual interrupts are presented as virtual FIQs. |

This alias field is updated when a VM updates [GICV_CTLR](ext-gicv_ctlr.md).FIQEn.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### VAckCtl, bit [2]

Virtual AckCtl. Possible values of this bit are:

| VAckCtl | Meaning |
| --- | --- |
| 0b0 | If the highest priority pending interrupt is Group 1, a read of [GICV_IAR](ext-gicv_iar.md) or [GICV_HPPIR](ext-gicv_hppir.md) returns an INTID of 1022. |
| 0b1 | If the highest priority pending interrupt is Group 1, a read of [GICV_IAR](ext-gicv_iar.md) or [GICV_HPPIR](ext-gicv_hppir.md) returns the INTID of the corresponding interrupt. |

This alias field is updated when a VM updates [GICV_CTLR](ext-gicv_ctlr.md).AckCtl.

This field is supported for backward compatibility with GICv2. Arm deprecates the use of this field.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### VENG1, bit [1]

Virtual interrupt enable, Group 1. Possible values of this bit are:

| VENG1 | Meaning |
| --- | --- |
| 0b0 | Group 1 virtual interrupts are disabled. |
| 0b1 | Group 1 virtual interrupts are enabled. |

This alias field is updated when a VM updates [GICV_CTLR](ext-gicv_ctlr.md).EnableGrp1.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### VENG0, bit [0]

Virtual interrupt enable, Group 0. Possible values of this bit are:

| VENG0 | Meaning |
| --- | --- |
| 0b0 | Group 0 virtual interrupts are disabled. |
| 0b1 | Group 0 virtual interrupts are enabled. |

This alias field is updated when a VM updates [GICV_CTLR](ext-gicv_ctlr.md).EnableGrp0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Additional information

> A List register is in the pending state only if the corresponding [GICH_LR\<n\>](ext-gich_lrn.md) value is `0b01`, that is, pending. The active and pending state is not included.

## Accessing GICH_VMCR

This register is used only when System register access is not enabled. When System register access is enabled:

- For AArch32 implementations, [ICH_VMCR](AArch32-ich_vmcr.md) provides equivalent functionality.
- For AArch64 implementations, [ICH_VMCR_EL2](AArch64-ich_vmcr_el2.md) provides equivalent functionality.

#### GICH_VMCR can be accessed through the memory-mapped interfaces

| Component | Offset | Instance |
| --- | --- | --- |
| GIC Virtual interface control | `0x0008` | GICH_VMCR |

Accessible as follows:

- When GICD_CTLR.DS == '0', accesses to this register are **RW**.
- When an access is Secure, accesses to this register are **RW**.
- When an access is Non-secure, accesses to this register are **RW**.
