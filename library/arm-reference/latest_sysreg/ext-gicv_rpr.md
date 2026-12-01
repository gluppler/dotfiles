# GICV_RPR — Virtual Machine Running Priority Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicv_rpr.html)

This register indicates the running priority of the virtual CPU interface.

This register corresponds to the physical CPU interface register [GICC_RPR](ext-gicc_rpr.md).

### Configuration

This register is present only when FEAT_GICv3_LEGACY is implemented and EL2 is implemented. Otherwise, direct accesses to GICV_RPR are **RES0**.

This register is available when the GIC implementation supports interrupt virtualization.

### Attributes

GICV_RPR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:8]` | RES0 |
| `[7:0]` | Priority |

#### Bits [31:8]

Reserved, **RES0**.

#### Priority, bits [7:0]

The current running priority on the virtual CPU interface. This is the group priority of the current active interrupt.

If there are no active interrupts on the CPU interface, or all active interrupts have undergone a priority drop, the value returned is the Idle priority.

The priority returned is the group priority as if the BPR was set to the minimum value.

## Accessing GICV_RPR

This register is used only when System register access is not enabled. When System register access is enabled:

- For AArch32 implementations, [ICC_RPR](AArch32-icc_rpr.md) provides equivalent functionality.
- For AArch64 implementations, [ICC_RPR_EL1](AArch64-icc_rpr_el1.md) provides equivalent functionality.

Depending on the implementation, if no bits are set to 1 in [GICH_APR\<n\>](ext-gich_aprn.md), indicating no active virtual interrupts in the virtual CPU interface, the priority reads as `0xFF` or `0xF8` to reflect the number of supported interrupt priority bits defined by [GICH_VTR](ext-gich_vtr.md).PRIbits.

#### GICV_RPR can be accessed through the memory-mapped interfaces

| Component | Offset | Instance |
| --- | --- | --- |
| GIC Virtual CPU interface | `0x0014` | GICV_RPR |

Accessible as follows:

- When GICD_CTLR.DS == '0', accesses to this register are **RO**.
- When an access is Secure, accesses to this register are **RO**.
- When an access is Non-secure, accesses to this register are **RO**.
