# GICC_DIR — CPU Interface Deactivate Interrupt Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicc_dir.html)

When interrupt priority drop is separated from interrupt deactivation, a write to this register deactivates the specified interrupt.

### Configuration

This register is present only when FEAT_GICv3_LEGACY is implemented. Otherwise, direct accesses to GICC_DIR are **RES0**.

### Attributes

GICC_DIR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:24]` | RES0 |
| `[23:0]` | INTID |

#### Bits [31:24]

Reserved, **RES0**.

#### INTID, bits [23:0]

The INTID of the signaled interrupt.

> INTIDs 1020-1023 are reserved and convey additional information such as spurious interrupts.

When affinity routing is not enabled:

- Bits [23:13] are **RES0**.
- For SGIs, bits [12:10] identify the CPU interface corresponding to the source PE. For all other interrupts these bits are **RES0**.

## Accessing GICC_DIR

This register is used only when System register access is not enabled. When System register access is enabled:

- For AArch32 implementations, [ICC_DIR](AArch32-icc_dir.md) provides equivalent functionality.
- For AArch64 implementations, [ICC_DIR_EL1](AArch64-icc_dir_el1.md) provides equivalent functionality.

Writes to this register have an effect only in the following cases:

- When [GICD_CTLR](ext-gicd_ctlr.md).DS == 1, if [GICC_CTLR](ext-gicc_ctlr.md).DS1.EOImode == 1.
- In GIC implementations that support two Security states:
  - If the access is Secure and [GICC_CTLR](ext-gicc_ctlr.md).DS0_S.EOImodeS == 1.
  - If the access is Non-secure and [GICC_CTLR](ext-gicc_ctlr.md).DS0_NS.EOImodeNS == 1.

The following writes must be ignored:

- Writes to this register when the corresponding [GICC_CTLR](ext-gicc_ctlr.md).DS1.EOImode, [GICC_CTLR](ext-gicc_ctlr.md).DS0_S.EOImodeS, or [GICC_CTLR](ext-gicc_ctlr.md).DS0_NS.EOImodeNS field is 0. In systems that support system error generation, an implementation might generate a system error.
- Writes to this register when the corresponding [GICC_CTLR](ext-gicc_ctlr.md).DS1.EOImode, [GICC_CTLR](ext-gicc_ctlr.md).DS0_S.EOImodeS, or [GICC_CTLR](ext-gicc_ctlr.md).DS0_NS.EOImodeNS field is 0 and the corresponding interrupt is not active. In systems that support system error generation, an implementation might generate a system error. In implementations using the GIC Stream Protocol Interface, these writes correspond to a Deactivate packet for an interrupt that is not active. For more information, see 'Deactivate (ICC)' in Arm® Generic Interrupt Controller Architecture Specification, GIC architecture version 3.0 and version 4.0 (ARM IHI 0069).

If the corresponding [GICC_CTLR](ext-gicc_ctlr.md).DS1.EOImode, [GICC_CTLR](ext-gicc_ctlr.md).DS0_S.EOImodeS, or [GICC_CTLR](ext-gicc_ctlr.md).DS0_NS.EOImodeNS field is 1 and this register is written to without a corresponding write to [GICC_EOIR](ext-gicc_eoir.md) or [GICC_AEOIR](ext-gicc_aeoir.md), the interrupt is deactivated but the bit corresponding to it in the active priorities registers remains set.

When affinity routing is enabled for a Security state, it is a programming error to use memory-mapped registers to access the GIC.

#### GICC_DIR can be accessed through the memory-mapped interfaces

| Component | Offset | Instance |
| --- | --- | --- |
| GIC CPU interface | `0x1000` | GICC_DIR |

Accessible as follows:

- When GICD_CTLR.DS == '0', accesses to this register are **WO**.
- When an access is Secure, accesses to this register are **WO**.
- When an access is Non-secure, accesses to this register are **WO**.
