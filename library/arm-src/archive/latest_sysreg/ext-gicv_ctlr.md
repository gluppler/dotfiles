# GICV_CTLR — Virtual Machine Control Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicv_ctlr.html)

Controls the behavior of virtual interrupts.

This register corresponds to the physical CPU interface register [GICC_CTLR](ext-gicc_ctlr.md).

### Configuration

This register is present only when FEAT_GICv3_LEGACY is implemented and EL2 is implemented. Otherwise, direct accesses to GICV_CTLR are **RES0**.

This register is available when a GIC implementation supports interrupt virtualization.

### Attributes

GICV_CTLR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:10]` | RES0 |
| `[9]` | EOImode |
| `[8:5]` | RES0 |
| `[4]` | CBPR |
| `[3]` | FIQEn |
| `[2]` | AckCtl |
| `[1]` | EnableGrp1 |
| `[0]` | EnableGrp0 |

#### Bits [31:10]

Reserved, **RES0**.

#### EOImode, bit [9]

Controls the behavior associated with the [GICV_EOIR](ext-gicv_eoir.md), [GICV_AEOIR](ext-gicv_aeoir.md), and [GICV_DIR](ext-gicv_dir.md) registers:

| EOImode | Meaning |
| --- | --- |
| 0b0 | Writes to [GICV_EOIR](ext-gicv_eoir.md) and [GICV_AEOIR](ext-gicv_aeoir.md) perform priority drop and deactivate interrupt operations simultaneously. Behavior on a write to [GICV_DIR](ext-gicv_dir.md) is unpredictable.<br>When it has completed processing the interrupt, the virtual machine writes to [GICV_EOIR](ext-gicv_eoir.md) or [GICV_AEOIR](ext-gicv_aeoir.md) to deactivate the interrupt. The write updates the List registers and causes the virtual CPU interface to signal the interrupt completion to the physical Distributor. |
| 0b1 | Writes to [GICV_EOIR](ext-gicv_eoir.md) and [GICV_AEOIR](ext-gicv_aeoir.md) perform priority drop operation only. Writes to [GICV_DIR](ext-gicv_dir.md) perform deactivate interrupt operation only.<br>When it has completed processing the interrupt, the virtual machine writes to [GICV_DIR](ext-gicv_dir.md) to deactivate the interrupt. The write updates the List registers and causes the virtual CPU interface to signal the interrupt completion to the Distributor. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [8:5]

Reserved, **RES0**.

#### CBPR, bit [4]

Controls whether [GICV_BPR](ext-gicv_bpr.md) affects both Group 0 and Group 1 interrupts:

| CBPR | Meaning |
| --- | --- |
| 0b0 | [GICV_BPR](ext-gicv_bpr.md) affects Group 0 virtual interrupts only. [GICV_ABPR](ext-gicv_abpr.md) affects Group 1 virtual interrupts only. |
| 0b1 | [GICV_BPR](ext-gicv_bpr.md) affects both Group 0 and Group 1 virtual interrupts. |

For more information, see 'Priority grouping' in Arm® Generic Interrupt Controller Architecture Specification, GIC architecture version 3.0 and version 4.0 (ARM IHI 0069).

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### FIQEn, bit [3]

FIQ Enable. Controls whether Group 0 virtual interrupts are presented as virtual FIQs:

| FIQEn | Meaning |
| --- | --- |
| 0b0 | Group 0 virtual interrupts are presented as virtual IRQs. |
| 0b1 | Group 0 virtual interrupts are presented as virtual FIQs. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### AckCtl, bit [2]

Arm deprecates use of this bit. Arm strongly recommends that software is written to operate with this bit always cleared to 0.

Acknowledge control. When the highest priority interrupt is Group 1, determines whether [GICV_IAR](ext-gicv_iar.md) causes the CPU interface to acknowledge the interrupt or returns the spurious identifier 1022, and whether [GICV_HPPIR](ext-gicv_hppir.md) returns the interrupt ID or the special identifier 1022.

| AckCtl | Meaning |
| --- | --- |
| 0b0 | If the highest priority pending interrupt is Group 1, a read of [GICV_IAR](ext-gicv_iar.md) or [GICV_HPPIR](ext-gicv_hppir.md) returns an interrupt ID of 1022. |
| 0b1 | If the highest priority pending interrupt is Group 1, a read of [GICV_IAR](ext-gicv_iar.md) or [GICV_HPPIR](ext-gicv_hppir.md) returns the interrupt ID of the corresponding interrupt. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### EnableGrp1, bit [1]

Enables the signaling of Group 1 virtual interrupts by the virtual CPU interface to the virtual machine:

| EnableGrp1 | Meaning |
| --- | --- |
| 0b0 | Signaling of Group 1 interrupts is disabled. |
| 0b1 | Signaling of Group 1 interrupts is enabled. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### EnableGrp0, bit [0]

Enables the signaling of Group 0 virtual interrupts by the virtual CPU interface to the virtual machine:

| EnableGrp0 | Meaning |
| --- | --- |
| 0b0 | Signaling of Group 0 interrupts is disabled. |
| 0b1 | Signaling of Group 0 interrupts is enabled. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Accessing GICV_CTLR

This register is used only when System register access is not enabled. When System register access is enabled:

- For AArch32 implementations, [ICC_CTLR](AArch32-icc_ctlr.md) provides equivalent functionality.
- For AArch64 implementations, [ICC_CTLR_EL1](AArch64-icc_ctlr_el1.md) provides equivalent functionality.

#### GICV_CTLR can be accessed through the memory-mapped interfaces

| Component | Offset | Instance |
| --- | --- | --- |
| GIC Virtual CPU interface | `0x0000` | GICV_CTLR |

Accessible as follows:

- When GICD_CTLR.DS == '0', accesses to this register are **RW**.
- When an access is Secure, accesses to this register are **RW**.
- When an access is Non-secure, accesses to this register are **RW**.
