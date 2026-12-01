# GICV_EOIR — Virtual Machine End Of Interrupt Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicv_eoir.html)

A write to this register performs a priority drop for the specified Group 0 virtual interrupt and, if [GICV_CTLR](ext-gicv_ctlr.md).EOImode == 0, also deactivates the interrupt.

This register corresponds to the physical CPU interface register [GICC_EOIR](ext-gicc_eoir.md).

### Configuration

This register is present only when FEAT_GICv3_LEGACY is implemented and EL2 is implemented. Otherwise, direct accesses to GICV_EOIR are **RES0**.

This register is available when the GIC implementation supports interrupt virtualization.

### Attributes

GICV_EOIR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:25]` | RES0 |
| `[24:0]` | INTID |

#### Bits [31:25]

Reserved, **RES0**.

#### INTID, bits [24:0]

The INTID of the signaled interrupt.

> INTIDs 1020-1023 are reserved and convey additional information such as spurious interrupts.

When affinity routing is not enabled:

- Bits [23:13] are **RES0**.
- For SGIs, bits [12:10] identify the CPU interface corresponding to the source PE. For all other interrupts these bits are **RES0**.

#### Additional information

The behavior of this register depends on the setting of [GICV_CTLR](ext-gicv_ctlr.md).EOImode:

| [GICV_CTLR](ext-gicv_ctlr.md).EOImode | Behavior |
| --- | --- |
| `0b0` | Both the priority drop and the deactivate interrupt effects occur |
| `0b1` | Only the priority drop effect occurs. |

A successful EOI request means that:

- The highest priority bit in [GICH_APR\<n\>](ext-gich_aprn.md) is cleared, causing the running priority to drop.
- If the appropriate [GICV_CTLR](ext-gicv_ctlr.md).EOImode bit == 0, the interrupt is deactivated in the corresponding List register [GICH_LR\<n\>](ext-gich_lrn.md). If [GICH_LR\<n\>](ext-gich_lrn.md).HW == 1, indicating the INTID corresponds to a hardware interrupt, a deactivate request is also sent to the physical Distributor, identifying the physical INTID from the corresponding field in the List register. This effect is identical to a Non-secure write to [GICC_DIR](ext-gicc_dir.md) from the PE having that physical INTID. This means that if the corresponding physical interrupt is marked as Group 0, and [GICD_CTLR](ext-gicd_ctlr.md).DS == 0, the deactivation request is ignored. See [GICC_EOIR](ext-gicc_eoir.md) for more information.

> Only Group 1 interrupts can target the hypervisor, and therefore only Group 1 interrupts are deactivated in the Distributor.

## Accessing GICV_EOIR

This register is used only when System register access is not enabled. When System register access is enabled:

- For AArch32 implementations, [ICC_EOIR0](AArch32-icc_eoir0.md) provides equivalent functionality.
- For AArch64 implementations, [ICC_EOIR0_EL1](AArch64-icc_eoir0_el1.md) provides equivalent functionality.

This register is used for Group 0 interrupts only. [GICV_AEOIR](ext-gicv_aeoir.md) provides equivalent functionality for Group 1 interrupts.

When affinity routing is enabled, it is a programming error to use memory-mapped registers to access the GIC.

#### GICV_EOIR can be accessed through the memory-mapped interfaces

| Component | Offset | Instance |
| --- | --- | --- |
| GIC Virtual CPU interface | `0x0010` | GICV_EOIR |

Accessible as follows:

- When GICD_CTLR.DS == '0', accesses to this register are **WO**.
- When an access is Secure, accesses to this register are **WO**.
- When an access is Non-secure, accesses to this register are **WO**.
