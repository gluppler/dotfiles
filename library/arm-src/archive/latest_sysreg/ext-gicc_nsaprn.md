# GICC_NSAPR<n>, n = 0 - 3 — CPU Interface Non-secure Active Priorities Registers

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicc_nsaprn.html)

Provides information about Group 1 interrupt active priorities.

### Configuration

This register is present only when FEAT_GICv3_LEGACY is implemented. Otherwise, direct accesses to GICC_NSAPR\<n\> are **RES0**.

The contents of these registers are **IMPLEMENTATION DEFINED** with the one architectural requirement that the value `0x00000000` is consistent with no interrupts being active.

When [GICD_CTLR](ext-gicd_ctlr.md).DS==0, these registers are RAZ/WI to Non-secure accesses.

GICC_NSAPR1 is implemented only in implementations that support 6 or more bits of priority. GICC_NSAPR2 and GICC_NSAPR3 are implemented only in implementations that support 7 bits of priority.

### Attributes

GICC_NSAPR\<n\> is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:0]` | IMPLEMENTATION DEFINED |

#### IMPLEMENTATION DEFINED, bits [31:0]

**IMPLEMENTATION DEFINED**.

The reset behavior of this field is:

- On a Warm reset, this field resets to the expression `0x00000000`.

## Accessing GICC_NSAPR<n>

#### GICC_NSAPR<n> can be accessed through the memory-mapped interfaces

| Component | Offset | Instance |
| --- | --- | --- |
| GIC CPU interface | `0x00E0` + (4 * n) | GICC_NSAPR\<n\> |

Accessible as follows:

- When GICD_CTLR.DS == '0', accesses to this register are **RW**.
- When an access is Secure, accesses to this register are **RW**.
- When an access is Non-secure, accesses to this register are **RW**.
