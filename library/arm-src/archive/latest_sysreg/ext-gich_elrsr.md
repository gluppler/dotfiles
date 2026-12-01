# GICH_ELRSR — Empty List Register Status Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gich_elrsr.html)

Indicates which List registers contain valid interrupts.

### Configuration

This register is present only when FEAT_GICv3_LEGACY is implemented and EL2 is implemented. Otherwise, direct accesses to GICH_ELRSR are **RES0**.

This register is available when the GIC implementation supports interrupt virtualization.

### Attributes

GICH_ELRSR is a 32-bit register.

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

Status bit for List register \<n\>:

| Status\<n\> | Meaning |
| --- | --- |
| 0b0 | [GICH_LR\<n\>](ext-gich_lrn.md), if implemented, contains a valid interrupt. Using this List register can result in overwriting a valid interrupt. |
| 0b1 | [GICH_LR\<n\>](ext-gich_lrn.md) does not contain a valid interrupt. The List register is empty and can be used without overwriting a valid interrupt or losing an EOI maintenance interrupt. |

For any [GICH_LR\<n\>](ext-gich_lrn.md) register, the corresponding status bit is set to 1 if [GICH_LR\<n\>](ext-gich_lrn.md).State is `0b00` and either:

- [GICH_LR\<n\>](ext-gich_lrn.md).HW == 1.
- [GICH_LR\<n\>](ext-gich_lrn.md).EOI == 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to the expression `0x0001`.

## Accessing GICH_ELRSR

This register is used only when System register access is not enabled. When System register access is enabled:

- For AArch32 implementations, [ICH_ELRSR](AArch32-ich_elrsr.md) provides equivalent functionality.
- For AArch64 implementations, [ICH_ELRSR_EL2](AArch64-ich_elrsr_el2.md) provides equivalent functionality.

Bits corresponding to unimplemented List registers are **RES0**.

#### GICH_ELRSR can be accessed through the memory-mapped interfaces

| Component | Offset | Instance |
| --- | --- | --- |
| GIC Virtual interface control | `0x0030` | GICH_ELRSR |

Accessible as follows:

- When GICD_CTLR.DS == '0', accesses to this register are **RO**.
- When an access is Secure, accesses to this register are **RO**.
- When an access is Non-secure, accesses to this register are **RO**.
