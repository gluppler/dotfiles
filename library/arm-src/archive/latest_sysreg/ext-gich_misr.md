# GICH_MISR — Maintenance Interrupt Status Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gich_misr.html)

Indicates which maintenance interrupts are asserted.

### Configuration

This register is present only when FEAT_GICv3_LEGACY is implemented and EL2 is implemented. Otherwise, direct accesses to GICH_MISR are **RES0**.

This register is available when the GIC implementation supports interrupt virtualization.

### Attributes

GICH_MISR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:8]` | RES0 |
| `[7]` | VGrp1D |
| `[6]` | VGrp1E |
| `[5]` | VGrp0D |
| `[4]` | VGrp0E |
| `[3]` | NP |
| `[2]` | LRENP |
| `[1]` | U |
| `[0]` | EOI |

#### Bits [31:8]

Reserved, **RES0**.

#### VGrp1D, bit [7]

vPE Group 1 Disabled.

| VGrp1D | Meaning |
| --- | --- |
| 0b0 | vPE Group 1 Disabled maintenance interrupt not asserted. |
| 0b1 | vPE Group 1 Disabled maintenance interrupt asserted. |

This maintenance interrupt is asserted when [GICH_HCR](ext-gich_hcr.md).VGrp1DIE == 1 and [GICH_VMCR](ext-gich_vmcr.md).VENG1 == 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### VGrp1E, bit [6]

vPE Group 1 Enabled.

| VGrp1E | Meaning |
| --- | --- |
| 0b0 | vPE Group 1 Enabled maintenance interrupt not asserted. |
| 0b1 | vPE Group 1 Enabled maintenance interrupt asserted. |

This maintenance interrupt is asserted when [GICH_HCR](ext-gich_hcr.md).VGrp1EIE == 1 and [GICH_VMCR](ext-gich_vmcr.md).VENG1 == 1.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### VGrp0D, bit [5]

vPE Group 0 Disabled.

| VGrp0D | Meaning |
| --- | --- |
| 0b0 | vPE Group 0 Disabled maintenance interrupt not asserted. |
| 0b1 | vPE Group 0 Disabled maintenance interrupt asserted. |

This maintenance interrupt is asserted when [GICH_HCR](ext-gich_hcr.md).VGrp0DIE == 1 and [GICH_VMCR](ext-gich_vmcr.md).VENG0 == 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### VGrp0E, bit [4]

vPE Group 0 Enabled.

| VGrp0E | Meaning |
| --- | --- |
| 0b0 | vPE Group 0 Enabled maintenance interrupt not asserted. |
| 0b1 | vPE Group 0 Enabled maintenance interrupt asserted. |

This maintenance interrupt is asserted when [GICH_HCR](ext-gich_hcr.md).VGrp0EIE == 1 and [GICH_VMCR](ext-gich_vmcr.md).VENG0 == 1.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### NP, bit [3]

No Pending.

| NP | Meaning |
| --- | --- |
| 0b0 | No Pending maintenance interrupt not asserted. |
| 0b1 | No Pending maintenance interrupt asserted. |

This maintenance interrupt is asserted when [GICH_HCR](ext-gich_hcr.md).NPIE == 1 and no List register is in the pending state.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### LRENP, bit [2]

List Register Entry Not Present.

| LRENP | Meaning |
| --- | --- |
| 0b0 | List Register Entry Not Present maintenance interrupt not asserted. |
| 0b1 | List Register Entry Not Present maintenance interrupt asserted. |

This maintenance interrupt is asserted when [GICH_HCR](ext-gich_hcr.md).LRENPIE == 1 and [GICH_HCR](ext-gich_hcr.md).EOICount is nonzero.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### U, bit [1]

Underflow.

| U | Meaning |
| --- | --- |
| 0b0 | Underflow maintenance interrupt not asserted. |
| 0b1 | Underflow maintenance interrupt asserted. |

This maintenance interrupt is asserted when [GICH_HCR](ext-gich_hcr.md).UIE == 1 and zero or one of the List register entries are marked as a valid interrupt.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### EOI, bit [0]

End Of Interrupt.

| EOI | Meaning |
| --- | --- |
| 0b0 | End Of Interrupt maintenance interrupt not asserted. |
| 0b1 | End Of Interrupt maintenance interrupt asserted. |

This maintenance interrupt is asserted when at least one bit in [GICH_EISR](ext-gich_eisr.md) == 1.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### Additional information

> A List register is in the pending state only if the corresponding [GICH_LR\<n\>](ext-gich_lrn.md) value is `0b01`, that is, pending. The active and pending state is not included.

## Accessing GICH_MISR

This register is used only when System register access is not enabled. When System register access is enabled:

- For AArch32 implementations, [ICH_MISR](AArch32-ich_misr.md) provides equivalent functionality.
- For AArch64 implementations, [ICH_MISR_EL2](AArch64-ich_misr_el2.md) provides equivalent functionality.

A maintenance interrupt is asserted only if at least one bit is set to 1 in this register and if [GICH_HCR](ext-gich_hcr.md).En == 1.

#### GICH_MISR can be accessed through the memory-mapped interfaces

| Component | Offset | Instance |
| --- | --- | --- |
| GIC Virtual interface control | `0x0010` | GICH_MISR |

Accessible as follows:

- When GICD_CTLR.DS == '0', accesses to this register are **RO**.
- When an access is Secure, accesses to this register are **RO**.
- When an access is Non-secure, accesses to this register are **RO**.
