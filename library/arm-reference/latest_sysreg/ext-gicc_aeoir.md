# GICC_AEOIR — CPU Interface Aliased End Of Interrupt Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicc_aeoir.html)

A write to this register performs priority drop for the specified Group 1 interrupt and, if the appropriate [GICC_CTLR](ext-gicc_ctlr.md).DS0_S.EOImodeS or [GICC_CTLR](ext-gicc_ctlr.md).DS0_NS.EOImodeNS field == 0, also deactivates the interrupt.

### Configuration

This register is present only when FEAT_GICv3_LEGACY is implemented. Otherwise, direct accesses to GICC_AEOIR are **RES0**.

When [GICD_CTLR](ext-gicd_ctlr.md).DS==0, this register is an alias of the Non-secure view of [GICC_EOIR](ext-gicc_eoir.md). A Secure access to this register is identical to a Non-secure access to [GICC_EOIR](ext-gicc_eoir.md).

### Attributes

GICC_AEOIR is a 32-bit register.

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

## Accessing GICC_AEOIR

A write to this register must correspond to the most recently acknowledged Group 1 interrupt. If a value other than the last value read from [GICC_AIAR](ext-gicc_aiar.md) is written to this register, the effect is **UNPREDICTABLE**.

This register is used only when System register access is not enabled. When System register access is enabled:

- For AArch32 implementations, [ICC_EOIR1](AArch32-icc_eoir1.md) provides equivalent functionality.
- For AArch64 implementations, [ICC_EOIR1_EL1](AArch64-icc_eoir1_el1.md) provides equivalent functionality.

When affinity routing is enabled for a Security state, it is a programming error to use memory-mapped registers to access the GIC.

#### GICC_AEOIR can be accessed through the memory-mapped interfaces

| Component | Offset | Instance |
| --- | --- | --- |
| GIC CPU interface | `0x0024` | GICC_AEOIR |

Accessible as follows:

- When GICD_CTLR.DS == '0', accesses to this register are **WO**.
- When an access is Secure, accesses to this register are **WO**.
- When an access is Non-secure, accesses to this register are **WO**.
