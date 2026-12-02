# GICC_APR<n>, n = 0 - 3 — CPU Interface Active Priorities Registers

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicc_aprn.html)

Provides information about interrupt active priorities.

### Configuration

This register is present only when FEAT_GICv3_LEGACY is implemented. Otherwise, direct accesses to GICC_APR\<n\> are **RES0**.

The contents of these registers are **IMPLEMENTATION DEFINED** with the one architectural requirement that the value `0x00000000` is consistent with no interrupts being active.

When [GICD_CTLR](ext-gicd_ctlr.md).DS == 0, these registers are Banked, and Non-secure accesses do not affect Secure operation. The Secure copies of these registers hold active priorities for Group 0 interrupts, and the Non-secure copies provide a Non-secure view of the active priorities for Group 1 interrupts.

GICC_APR1 is implemented only in implementations that support 6 or more bits of priority. GICC_APR2 and GICC_APR3 are implemented only in implementations that support 7 bits of priority.

When [GICD_CTLR](ext-gicd_ctlr.md).DS==1, these registers hold the active priorities for Group 0 interrupts, and the active priorities for Group 1 interrupts are held by the [GICC_NSAPR\<n\>](ext-gicc_nsaprn.md) registers.

### Attributes

GICC_APR\<n\> is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:0]` | IMPLEMENTATION DEFINED |

#### IMPLEMENTATION DEFINED, bits [31:0]

**IMPLEMENTATION DEFINED**.

The reset behavior of this field is:

- On a Warm reset, this field resets to the expression `0x00000000`.

## Accessing GICC_APR<n>

These registers are used only when System register access is not enabled. When System register access is enabled the following registers provide equivalent functionality:

- In AArch64:
  - For Group 0, [ICC_AP0R\<n\>_EL1](AArch64-icc_ap0rn_el1.md).
  - For Group 1, [ICC_AP1R\<n\>_EL1](AArch64-icc_ap1rn_el1.md).
- In AArch32:
  - For Group 0, [ICC_AP0R\<n\>](AArch32-icc_ap0rn.md).
  - For Group 1, [ICC_AP1R\<n\>](AArch32-icc_ap1rn.md).

#### GICC_APR<n> can be accessed through the memory-mapped interfaces

| Component | Offset | Instance |
| --- | --- | --- |
| GIC CPU interface | `0x00D0` + (4 * n) | GICC_APR\<n\> |

Accessible as follows:

- When GICD_CTLR.DS == '0', accesses to this register are **RW**.
- When an access is Secure, accesses to this register are **RW**.
- When an access is Non-secure, accesses to this register are **RW**.
