# GICH_EISR — End Interrupt Status Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gich_eisr.html)

Indicates which List registers have outstanding EOI maintenance interrupts.

### Configuration

This register is present only when FEAT_GICv3_LEGACY is implemented and EL2 is implemented. Otherwise, direct accesses to GICH_EISR are **RES0**.

This register is available when the GIC implementation supports interrupt virtualization.

### Attributes

GICH_EISR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:16]` | RES0 |
| `[15]` | Status15 |
| `[14]` | Status14 |
| `[13]` | Status13 |
| `[12]` | Status12 |
| `[11]` | Status11 |
| `[10]` | Status10 |
| `[9]` | Status9 |
| `[8]` | Status8 |
| `[7]` | Status7 |
| `[6]` | Status6 |
| `[5]` | Status5 |
| `[4]` | Status4 |
| `[3]` | Status3 |
| `[2]` | Status2 |
| `[1]` | Status1 |
| `[0]` | Status0 |

#### Bits [31:16]

Reserved, **RES0**.

#### Status<n>, bit [n], for n = 15 to 0

EOI maintenance interrupt status for List register \<n\>:

| Status\<n\> | Meaning |
| --- | --- |
| 0b0 | [GICH_LR\<n\>](ext-gich_lrn.md) does not have an EOI maintenance interrupt. |
| 0b1 | [GICH_LR\<n\>](ext-gich_lrn.md) has an EOI maintenance interrupt that has not been handled. |

For any [GICH_LR\<n\>](ext-gich_lrn.md) register, the corresponding status bit is set to 1 if all of the following are true:

- [GICH_LR\<n\>](ext-gich_lrn.md).State is `0b00`.
- [GICH_LR\<n\>](ext-gich_lrn.md).HW == 0.
- [GICH_LR\<n\>](ext-gich_lrn.md).EOI == 1.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Accessing GICH_EISR

This register is used only when System register access is not enabled. When System register access is enabled:

- For AArch32 implementations, [ICH_EISR](AArch32-ich_eisr.md) provides equivalent functionality.
- For AArch64 implementations, [ICH_EISR_EL2](AArch64-ich_eisr_el2.md) provides equivalent functionality.

Bits corresponding to unimplemented List registers are RAZ.

#### GICH_EISR can be accessed through the memory-mapped interfaces

| Component | Offset | Instance |
| --- | --- | --- |
| GIC Virtual interface control | `0x0020` | GICH_EISR |

Accessible as follows:

- When GICD_CTLR.DS == '0', accesses to this register are **RO**.
- When an access is Secure, accesses to this register are **RO**.
- When an access is Non-secure, accesses to this register are **RO**.
