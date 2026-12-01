# GICC_CTLR — CPU Interface Control Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicc_ctlr.html)

Controls the CPU interface, including enabling of interrupt groups, interrupt signal bypass, binary point registers used, and separation of priority drop and interrupt deactivation.

> If the GIC implementation supports two Security states, independent EOI controls are provided for accesses from each Security state. Secure accesses handle both Group 0 and Group 1 interrupts, and Non-secure accesses handle Group 1 interrupts only.

### Configuration

This register is present only when FEAT_GICv3_LEGACY is implemented. Otherwise, direct accesses to GICC_CTLR are **RES0**.

In a GIC implementation that supports two Security states:

- This register is Banked.
- The register bit assignments are different in the Secure and Non-secure copies.

### Attributes

GICC_CTLR is a 32-bit register.

## Field descriptions

### DS0_NS variant when GICD_CTLR.DS==0, Non-secure access:

| Bits | Field |
| --- | --- |
| `[31:10]` | RES0 |
| `[9]` | EOImodeNS |
| `[8:7]` | RES0 |
| `[6]` | IRQBypDisGrp1 |
| `[5]` | FIQBypDisGrp1 |
| `[4:1]` | RES0 |
| `[0]` | EnableGrp1 |

#### Bits [31:10]

Reserved, **RES0**.

#### EOImodeNS, bit [9] (DS0_NS variant)

Controls the behavior of Non-secure accesses to [GICC_EOIR](ext-gicc_eoir.md), [GICC_AEOIR](ext-gicc_aeoir.md), and [GICC_DIR](ext-gicc_dir.md).

| EOImodeNS | Meaning |
| --- | --- |
| 0b0 | [GICC_EOIR](ext-gicc_eoir.md) and [GICC_AEOIR](ext-gicc_aeoir.md) provide both priority drop and interrupt deactivation functionality. Accesses to [GICC_DIR](ext-gicc_dir.md) are **UNPREDICTABLE**. |
| 0b1 | [GICC_EOIR](ext-gicc_eoir.md) and [GICC_AEOIR](ext-gicc_aeoir.md) provide priority drop functionality only. [GICC_DIR](ext-gicc_dir.md) provides interrupt deactivation functionality. |

> An implementation is permitted to make this bit RAO/WI.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### Bits [8:7]

Reserved, **RES0**.

#### IRQBypDisGrp1, bit [6] (DS0_NS variant)

When the signaling of IRQs by the CPU interface is disabled, this field partly controls whether the bypass IRQ signal is signaled to the PE for Group 1:

| IRQBypDisGrp1 | Meaning |
| --- | --- |
| 0b0 | The bypass IRQ signal is signaled to the PE. |
| 0b1 | The bypass IRQ signal is not signaled to the PE. |

If System register access is enabled for EL3 and [ICC_SRE_EL3](AArch64-icc_sre_el3.md).DIB == 1, this field is RAO/WI.

If System register access is enabled for EL1, this field is ignored.

If an implementation does not support legacy interrupts, this bit is permitted to be RAO/WI.

For more information, see 'Interrupt bypass support' in Arm® Generic Interrupt Controller Architecture Specification, GIC architecture version 3.0 and version 4.0 (ARM IHI 0069).

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### FIQBypDisGrp1, bit [5] (DS0_NS variant)

When the signaling of FIQs by the CPU interface is disabled, this field partly controls whether the bypass FIQ signal is signaled to the PE for Group 1:

| FIQBypDisGrp1 | Meaning |
| --- | --- |
| 0b0 | The bypass FIQ signal is signaled to the PE. |
| 0b1 | The bypass FIQ signal is not signaled to the PE. |

If System register access is enabled for EL3 and [ICC_SRE_EL3](AArch64-icc_sre_el3.md).DFB == 1, this field is RAO/WI.

If System register access is enabled for EL1, this field is ignored.

If an implementation does not support legacy interrupts, this bit is permitted to be RAO/WI.

For more information, see 'Interrupt bypass support' in Arm® Generic Interrupt Controller Architecture Specification, GIC architecture version 3.0 and version 4.0 (ARM IHI 0069).

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### Bits [4:1]

Reserved, **RES0**.

#### EnableGrp1, bit [0] (DS0_NS variant)

This Non-secure field enables the signaling of Group 1 interrupts by the CPU interface to a target PE:

| EnableGrp1 | Meaning |
| --- | --- |
| 0b0 | Group 1 interrupt signaling is disabled. |
| 0b1 | Group 1 interrupt signaling is enabled. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

### DS0_S variant when GICD_CTLR.DS==0, Secure access:

| Bits | Field |
| --- | --- |
| `[31:11]` | RES0 |
| `[10]` | EOImodeNS |
| `[9]` | EOImodeS |
| `[8]` | IRQBypDisGrp1 |
| `[7]` | FIQBypDisGrp1 |
| `[6]` | IRQBypDisGrp0 |
| `[5]` | FIQBypDisGrp0 |
| `[4]` | CBPR |
| `[3]` | FIQEn |
| `[2]` | RES0 |
| `[1]` | EnableGrp1 |
| `[0]` | EnableGrp0 |

#### Bits [31:11]

Reserved, **RES0**.

#### EOImodeNS, bit [10] (DS0_S variant)

Controls the behavior of Non-secure accesses to [GICC_EOIR](ext-gicc_eoir.md), [GICC_AEOIR](ext-gicc_aeoir.md), and [GICC_DIR](ext-gicc_dir.md).

| EOImodeNS | Meaning |
| --- | --- |
| 0b0 | [GICC_EOIR](ext-gicc_eoir.md) and [GICC_AEOIR](ext-gicc_aeoir.md) provide both priority drop and interrupt deactivation functionality. Accesses to [GICC_DIR](ext-gicc_dir.md) are **UNPREDICTABLE**. |
| 0b1 | [GICC_EOIR](ext-gicc_eoir.md) and [GICC_AEOIR](ext-gicc_aeoir.md) provide priority drop functionality only. [GICC_DIR](ext-gicc_dir.md) provides interrupt deactivation functionality. |

> An implementation is permitted to make this bit RAO/WI.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### EOImodeS, bit [9]

Controls the behavior of Secure accesses to [GICC_EOIR](ext-gicc_eoir.md), [GICC_AEOIR](ext-gicc_aeoir.md), and [GICC_DIR](ext-gicc_dir.md).

| EOImodeS | Meaning |
| --- | --- |
| 0b0 | [GICC_EOIR](ext-gicc_eoir.md) and [GICC_AEOIR](ext-gicc_aeoir.md) provide both priority drop and interrupt deactivation functionality. Accesses to [GICC_DIR](ext-gicc_dir.md) are **UNPREDICTABLE**. |
| 0b1 | [GICC_EOIR](ext-gicc_eoir.md) and [GICC_AEOIR](ext-gicc_aeoir.md) provide priority drop functionality only. [GICC_DIR](ext-gicc_dir.md) provides interrupt deactivation functionality. |

> An implementation is permitted to make this bit RAO/WI.

This field shares state with GICC_CTLR.DS1.EOImode.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### IRQBypDisGrp1, bit [8] (DS0_S variant)

When the signaling of IRQs by the CPU interface is disabled, this field partly controls whether the bypass IRQ signal is signaled to the PE for Group 1:

| IRQBypDisGrp1 | Meaning |
| --- | --- |
| 0b0 | The bypass IRQ signal is signaled to the PE. |
| 0b1 | The bypass IRQ signal is not signaled to the PE. |

If System register access is enabled for EL3 and [ICC_SRE_EL3](AArch64-icc_sre_el3.md).DIB == 1, this field is RAO/WI.

If System register access is enabled for EL1, this field is ignored.

If an implementation does not support legacy interrupts, this bit is permitted to be RAO/WI.

For more information, see 'Interrupt bypass support' in Arm® Generic Interrupt Controller Architecture Specification, GIC architecture version 3.0 and version 4.0 (ARM IHI 0069).

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### FIQBypDisGrp1, bit [7] (DS0_S variant)

When the signaling of FIQs by the CPU interface is disabled, this field partly controls whether the bypass FIQ signal is signaled to the PE for Group 1:

| FIQBypDisGrp1 | Meaning |
| --- | --- |
| 0b0 | The bypass FIQ signal is signaled to the PE. |
| 0b1 | The bypass FIQ signal is not signaled to the PE. |

If System register access is enabled for EL3 and [ICC_SRE_EL3](AArch64-icc_sre_el3.md).DFB == 1, this field is RAO/WI.

If System register access is enabled for EL1, this field is ignored.

If an implementation does not support legacy interrupts, this bit is permitted to be RAO/WI.

For more information, see 'Interrupt bypass support' in Arm® Generic Interrupt Controller Architecture Specification, GIC architecture version 3.0 and version 4.0 (ARM IHI 0069).

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### IRQBypDisGrp0, bit [6]

When the signaling of IRQs by the CPU interface is disabled, this field partly controls whether the bypass IRQ signal is signaled to the PE for Group 0:

| IRQBypDisGrp0 | Meaning |
| --- | --- |
| 0b0 | The bypass IRQ signal is signaled to the PE. |
| 0b1 | The bypass IRQ signal is not signaled to the PE. |

If System register access is enabled for EL3 and [ICC_SRE_EL3](AArch64-icc_sre_el3.md).DIB == 1, this field is RAO/WI.

If System register access is enabled for EL1, this field is ignored.

If an implementation does not support legacy interrupts, this bit is permitted to be RAO/WI.

For more information, see 'Interrupt bypass support' in Arm® Generic Interrupt Controller Architecture Specification, GIC architecture version 3.0 and version 4.0 (ARM IHI 0069).

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### FIQBypDisGrp0, bit [5]

When the signaling of FIQs by the CPU interface is disabled, this field partly controls whether the bypass FIQ signal is signaled to the PE for Group 0:

| FIQBypDisGrp0 | Meaning |
| --- | --- |
| 0b0 | The bypass FIQ signal is signaled to the PE. |
| 0b1 | The bypass FIQ signal is not signaled to the PE. |

If System register access is enabled for EL3 and [ICC_SRE_EL3](AArch64-icc_sre_el3.md).DIB == 1, this field is RAO/WI.

If System register access is enabled for EL1, this field is ignored.

If an implementation does not support legacy interrupts, this bit is permitted to be RAO/WI.

For more information, see 'Interrupt bypass support' in Arm® Generic Interrupt Controller Architecture Specification, GIC architecture version 3.0 and version 4.0 (ARM IHI 0069).

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### CBPR, bit [4]

Controls whether [GICC_BPR](ext-gicc_bpr.md) provides common control of preemption to Group 0 and Group 1 interrupts:

| CBPR | Meaning |
| --- | --- |
| 0b0 | [GICC_BPR](ext-gicc_bpr.md) determines preemption for Group 0 interrupts only.<br>[GICC_ABPR](ext-gicc_abpr.md) determines preemption for Group 1 interrupts. |
| 0b1 | [GICC_BPR](ext-gicc_bpr.md) determines preemption for both Group 0 and Group 1 interrupts. |

This field is an alias of [ICC_CTLR_EL3](AArch64-icc_ctlr_el3.md).CBPR_EL1NS.

In a GIC that supports two Security states, when CBPR == 1:

- A Non-secure read of [GICC_BPR](ext-gicc_bpr.md) returns the value of Secure [GICC_BPR](ext-gicc_bpr.md).Binary_Point, incremented by 1, and saturated to `0b111`.
- Non-secure writes of [GICC_BPR](ext-gicc_bpr.md) are ignored.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### FIQEn, bit [3]

Controls whether the CPU interface signals Group 0 interrupts to a target PE using the FIQ or IRQ signal:

| FIQEn | Meaning |
| --- | --- |
| 0b0 | Group 0 interrupts are signaled using the IRQ signal. |
| 0b1 | Group 0 interrupts are signaled using the FIQ signal. |

Group 1 interrupts are signaled using the IRQ signal only.

If an implementation supports two Security states, this bit is permitted to be RAO/WI.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### Bit [2]

Reserved, **RES0**.

#### EnableGrp1, bit [1] (DS0_S variant)

This Non-secure field enables the signaling of Group 1 interrupts by the CPU interface to a target PE:

| EnableGrp1 | Meaning |
| --- | --- |
| 0b0 | Group 1 interrupt signaling is disabled. |
| 0b1 | Group 1 interrupt signaling is enabled. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### EnableGrp0, bit [0]

Enables the signaling of Group 0 interrupts by the CPU interface to a target PE:

| EnableGrp0 | Meaning |
| --- | --- |
| 0b0 | Group 0 interrupt signaling is disabled. |
| 0b1 | Group 0 interrupt signaling is enabled. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

### DS1 variant when GICD_CTLR.DS == '1':

| Bits | Field |
| --- | --- |
| `[31:10]` | RES0 |
| `[9]` | EOImode |
| `[8]` | IRQBypDisGrp1 |
| `[7]` | FIQBypDisGrp1 |
| `[6]` | IRQBypDisGrp0 |
| `[5]` | FIQBypDisGrp0 |
| `[4]` | CBPR |
| `[3]` | FIQEn |
| `[2]` | RES0 |
| `[1]` | EnableGrp1 |
| `[0]` | EnableGrp0 |

#### Bits [31:10]

Reserved, **RES0**.

#### EOImode, bit [9]

Controls the behavior of accesses to [GICC_EOIR](ext-gicc_eoir.md), [GICC_AEOIR](ext-gicc_aeoir.md), and [GICC_DIR](ext-gicc_dir.md).

| EOImode | Meaning |
| --- | --- |
| 0b0 | [GICC_EOIR](ext-gicc_eoir.md) and [GICC_AEOIR](ext-gicc_aeoir.md) provide both priority drop and interrupt deactivation functionality. Accesses to [GICC_DIR](ext-gicc_dir.md) are **UNPREDICTABLE**. |
| 0b1 | [GICC_EOIR](ext-gicc_eoir.md) and [GICC_AEOIR](ext-gicc_aeoir.md) provide priority drop functionality only. [GICC_DIR](ext-gicc_dir.md) provides interrupt deactivation functionality. |

> An implementation is permitted to make this bit RAO/WI.

This field shares state with GICC_CTLR.DS0_S.EOImodeS.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### IRQBypDisGrp1, bit [8] (DS1 variant)

When the signaling of IRQs by the CPU interface is disabled, this field partly controls whether the bypass IRQ signal is signaled to the PE for Group 1:

| IRQBypDisGrp1 | Meaning |
| --- | --- |
| 0b0 | The bypass IRQ signal is signaled to the PE. |
| 0b1 | The bypass IRQ signal is not signaled to the PE. |

If System register access is enabled for EL3 and [ICC_SRE_EL3](AArch64-icc_sre_el3.md).DIB == 1, this field is RAO/WI.

If System register access is enabled for EL1, this field is ignored.

If an implementation does not support legacy interrupts, this bit is permitted to be RAO/WI.

For more information, see 'Interrupt bypass support' in Arm® Generic Interrupt Controller Architecture Specification, GIC architecture version 3.0 and version 4.0 (ARM IHI 0069).

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### FIQBypDisGrp1, bit [7] (DS1 variant)

When the signaling of FIQs by the CPU interface is disabled, this field partly controls whether the bypass FIQ signal is signaled to the PE for Group 1:

| FIQBypDisGrp1 | Meaning |
| --- | --- |
| 0b0 | The bypass FIQ signal is signaled to the PE. |
| 0b1 | The bypass FIQ signal is not signaled to the PE. |

If System register access is enabled for EL3 and [ICC_SRE_EL3](AArch64-icc_sre_el3.md).DFB == 1, this field is RAO/WI.

If System register access is enabled for EL1, this field is ignored.

If an implementation does not support legacy interrupts, this bit is permitted to be RAO/WI.

For more information, see 'Interrupt bypass support' in Arm® Generic Interrupt Controller Architecture Specification, GIC architecture version 3.0 and version 4.0 (ARM IHI 0069).

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### IRQBypDisGrp0, bit [6]

When the signaling of IRQs by the CPU interface is disabled, this field partly controls whether the bypass IRQ signal is signaled to the PE for Group 0:

| IRQBypDisGrp0 | Meaning |
| --- | --- |
| 0b0 | The bypass IRQ signal is signaled to the PE. |
| 0b1 | The bypass IRQ signal is not signaled to the PE. |

If System register access is enabled for EL3 and [ICC_SRE_EL3](AArch64-icc_sre_el3.md).DIB == 1, this field is RAO/WI.

If System register access is enabled for EL1, this field is ignored.

If an implementation does not support legacy interrupts, this bit is permitted to be RAO/WI.

For more information, see 'Interrupt bypass support' in Arm® Generic Interrupt Controller Architecture Specification, GIC architecture version 3.0 and version 4.0 (ARM IHI 0069).

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### FIQBypDisGrp0, bit [5]

When the signaling of FIQs by the CPU interface is disabled, this field partly controls whether the bypass FIQ signal is signaled to the PE for Group 0:

| FIQBypDisGrp0 | Meaning |
| --- | --- |
| 0b0 | The bypass FIQ signal is signaled to the PE. |
| 0b1 | The bypass FIQ signal is not signaled to the PE. |

If System register access is enabled for EL3 and [ICC_SRE_EL3](AArch64-icc_sre_el3.md).DIB == 1, this field is RAO/WI.

If System register access is enabled for EL1, this field is ignored.

If an implementation does not support legacy interrupts, this bit is permitted to be RAO/WI.

For more information, see 'Interrupt bypass support' in Arm® Generic Interrupt Controller Architecture Specification, GIC architecture version 3.0 and version 4.0 (ARM IHI 0069).

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### CBPR, bit [4]

Controls whether [GICC_BPR](ext-gicc_bpr.md) provides common control of preemption to Group 0 and Group 1 interrupts:

| CBPR | Meaning |
| --- | --- |
| 0b0 | [GICC_BPR](ext-gicc_bpr.md) determines preemption for Group 0 interrupts only.<br>[GICC_ABPR](ext-gicc_abpr.md) determines preemption for Group 1 interrupts. |
| 0b1 | [GICC_BPR](ext-gicc_bpr.md) determines preemption for both Group 0 and Group 1 interrupts. |

This field is an alias of [ICC_CTLR_EL3](AArch64-icc_ctlr_el3.md).CBPR_EL1NS.

In a GIC that supports two Security states, when CBPR == 1:

- A Non-secure read of [GICC_BPR](ext-gicc_bpr.md) returns the value of Secure [GICC_BPR](ext-gicc_bpr.md).Binary_Point, incremented by 1, and saturated to `0b111`.
- Non-secure writes of [GICC_BPR](ext-gicc_bpr.md) are ignored.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### FIQEn, bit [3]

Controls whether the CPU interface signals Group 0 interrupts to a target PE using the FIQ or IRQ signal:

| FIQEn | Meaning |
| --- | --- |
| 0b0 | Group 0 interrupts are signaled using the IRQ signal. |
| 0b1 | Group 0 interrupts are signaled using the FIQ signal. |

Group 1 interrupts are signaled using the IRQ signal only.

If an implementation supports two Security states, this bit is permitted to be RAO/WI.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### Bit [2]

Reserved, **RES0**.

#### EnableGrp1, bit [1] (DS1 variant)

This Non-secure field enables the signaling of Group 1 interrupts by the CPU interface to a target PE:

| EnableGrp1 | Meaning |
| --- | --- |
| 0b0 | Group 1 interrupt signaling is disabled. |
| 0b1 | Group 1 interrupt signaling is enabled. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### EnableGrp0, bit [0]

Enables the signaling of Group 0 interrupts by the CPU interface to a target PE:

| EnableGrp0 | Meaning |
| --- | --- |
| 0b0 | Group 0 interrupt signaling is disabled. |
| 0b1 | Group 0 interrupt signaling is enabled. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

## Accessing GICC_CTLR

This register is used only when System register access is not enabled. When System register access is enabled:

- For AArch32 implementations, [ICC_CTLR](AArch32-icc_ctlr.md) and [ICC_MCTLR](AArch32-icc_mctlr.md) provide equivalent functionality.
- For AArch64 implementations, [ICC_CTLR_EL1](AArch64-icc_ctlr_el1.md) and [ICC_CTLR_EL3](AArch64-icc_ctlr_el3.md) provide equivalent functionality.

#### GICC_CTLR can be accessed through the memory-mapped interfaces

| Component | Offset | Instance |
| --- | --- | --- |
| GIC CPU interface | `0x0000` | GICC_CTLR |

Accessible as follows:

- When GICD_CTLR.DS == '0', accesses to this register are **RW**.
- When an access is Secure, accesses to this register are **RW**.
- When an access is Non-secure, accesses to this register are **RW**.
