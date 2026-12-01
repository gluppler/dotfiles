# CNTHCTL_EL2 — Counter-timer Hypervisor Control Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-cnthctl_el2.html)

Controls the generation of an event stream from the physical counter, and access from EL1 to the physical counter and the EL1 physical timer.

### Configuration

AArch64 System register CNTHCTL_EL2 bits [31:0] are architecturally mapped to AArch32 System register [CNTHCTL[31:0]](AArch32-cnthctl.md).

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to CNTHCTL_EL2 are **UNDEFINED**.

If EL2 is not implemented, this register is **RES0** from EL3.

Fields that control the generation of events from the event stream have an effect regardless of the current Exception level and whether EL2 is enabled in the current Security state.

All other fields have no effect if EL2 is not enabled in the current Security state.

### Attributes

CNTHCTL_EL2 is a 64-bit register.

## Field descriptions

### E2H1 variant when EffectiveHCR_EL2_E2H() == '1':

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:20]` | RES0 |
| `[19]` | CNTPMASK |
| `[18]` | CNTVMASK |
| `[17]` | EVNTIS |
| `[16]` | EL1NVVCT |
| `[15]` | EL1NVPCT |
| `[14]` | EL1TVCT |
| `[13]` | EL1TVT |
| `[12]` | ECV |
| `[11]` | EL1PTEN |
| `[10]` | EL1PCTEN |
| `[9]` | EL0PTEN |
| `[8]` | EL0VTEN |
| `[7:4]` | EVNTI |
| `[3]` | EVNTDIR |
| `[2]` | EVNTEN |
| `[1]` | EL0VCTEN |
| `[0]` | EL0PCTEN |

#### Bits [63:20]

Reserved, **RES0**.

#### CNTPMASK, bit [19] when FEAT_RME is implemented

| CNTPMASK | Meaning |
| --- | --- |
| 0b0 | This control has no effect on [CNTP_CTL_EL0](AArch64-cntp_ctl_el0.md).IMASK. |
| 0b1 | [CNTP_CTL_EL0](AArch64-cntp_ctl_el0.md).IMASK behaves as if set to 1 for all purposes other than a direct read of the field. |

This bit is **RES0** in Non-secure and Secure state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### CNTVMASK, bit [18] when FEAT_RME is implemented

| CNTVMASK | Meaning |
| --- | --- |
| 0b0 | This control has no effect on [CNTV_CTL_EL0](AArch64-cntv_ctl_el0.md).IMASK. |
| 0b1 | [CNTV_CTL_EL0](AArch64-cntv_ctl_el0.md).IMASK behaves as if set to 1 for all purposes other than a direct read of the field. |

This bit is **RES0** in Non-secure and Secure state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EVNTIS, bit [17] when FEAT_ECV is implemented

Controls the scale of the generation of the event stream.

| EVNTIS | Meaning |
| --- | --- |
| 0b0 | The CNTHCTL_EL2.EVNTI field applies to [CNTPCT_EL0](AArch64-cntpct_el0.md)[15:0]. |
| 0b1 | The CNTHCTL_EL2.EVNTI field applies to [CNTPCT_EL0](AArch64-cntpct_el0.md)[23:8]. |

This control applies regardless of the value of the CNTHCTL_EL2.ECV bit.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EL1NVVCT, bit [16] when FEAT_ECV is implemented

When [HCR_EL2](AArch64-hcr_el2.md).TGE is 0 and the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{NV2, NV1, NV} is {1, 0, 1}, traps EL1 accesses to the specified EL1 virtual timer registers using the EL02 descriptors to EL2 as follows:

Accesses to CNTV_CTL_EL02 and CNTV_CVAL_EL02 are trapped to EL2 and reported with EC syndrome value `0x18`.

| EL1NVVCT | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | EL1 accesses to the specified registers are trapped to EL2. |

If [HCR_EL2](AArch64-hcr_el2.md).TGE is 1 or the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{NV2, NV1, NV} is not {1, 0, 1}, this control does not cause any instructions to be trapped.

If EL3 is implemented and EL2 is not implemented, behavior is as if this bit is 0 other than for the purpose of a direct read.

This control applies regardless of the value of the CNTHCTL_EL2.ECV bit.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EL1NVPCT, bit [15] when FEAT_ECV is implemented

When [HCR_EL2](AArch64-hcr_el2.md).TGE is 0 and the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{NV2, NV1, NV} is {1, 0, 1}, traps EL1 accesses to the specified EL1 physical timer registers using the EL02 descriptors to EL2 as follows:

Accesses to CNTP_CTL_EL02 and CNTP_CVAL_EL02 are trapped to EL2 and reported with EC syndrome value `0x18`.

| EL1NVPCT | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | EL1 accesses to the specified registers are trapped to EL2. |

If [HCR_EL2](AArch64-hcr_el2.md).TGE is 1 or the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{NV2, NV1, NV} is not {1, 0, 1}, this control does not cause any instructions to be trapped.

If EL3 is implemented and EL2 is not implemented, behavior is as if this bit is 0 other than for the purpose of a direct read.

This control applies regardless of the value of the CNTHCTL_EL2.ECV bit.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EL1TVCT, bit [14] when FEAT_ECV is implemented

Traps EL0 and EL1 accesses to the EL1 virtual counter registers to EL2 when EL2 is enabled in the current Security state, as follows:

- In AArch64 state, accesses to [CNTVCT_EL0](AArch64-cntvct_el0.md) and [CNTVCTSS_EL0](AArch64-cntvctss_el0.md) are trapped to EL2 and reported using EC syndrome value `0x18`, unless they are trapped by [CNTKCTL_EL1](AArch64-cntkctl_el1.md).EL0VCTEN.
- In AArch32 state, accesses to [CNTVCT](AArch32-cntvct.md) are trapped to EL2 and reported with EC syndrome value `0x04`, unless they are trapped by [CNTKCTL_EL1](AArch64-cntkctl_el1.md).EL0VCTEN or [CNTKCTL](AArch32-cntkctl.md).PL0VCTEN.

| EL1TVCT | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | EL0 and EL1 accesses to the specified registers are trapped to EL2. |

If EL3 is implemented and EL2 is not implemented, behavior is as if this bit is 0 other than for the purpose of a direct read.

If [HCR_EL2](AArch64-hcr_el2.md).TGE is 1, this control does not cause any instructions to be trapped.

This control applies regardless of the value of the CNTHCTL_EL2.ECV bit.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EL1TVT, bit [13] when FEAT_ECV is implemented

When the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}, traps EL0 and EL1 accesses to the EL1 virtual timer registers to EL2, when EL2 is enabled for the current Security state, as follows:

- In AArch64 state, accesses to the following registers are trapped to EL2 and reported with EC syndrome value `0x18`, unless they are trapped by [CNTKCTL_EL1](AArch64-cntkctl_el1.md).EL0VTEN:
  - [CNTV_CTL_EL0](AArch64-cntv_ctl_el0.md).
  - [CNTV_CVAL_EL0](AArch64-cntv_cval_el0.md).
  - [CNTV_TVAL_EL0](AArch64-cntv_tval_el0.md).
- In AArch32 state, MRC and MCR accesses to the following registers are trapped to EL2 and reported using EC syndrome value `0x03`, and MCRR and MRRC accesses are trapped to EL2 and reported using EC syndrome value `0x04`, unless they are trapped by [CNTKCTL_EL1](AArch64-cntkctl_el1.md).EL0VTEN or [CNTKCTL](AArch32-cntkctl.md).PL0VTEN:
  - [CNTV_CTL](AArch32-cntv_ctl.md).
  - [CNTV_CVAL](AArch32-cntv_cval.md).
  - [CNTV_TVAL](AArch32-cntv_tval.md).

| EL1TVT | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | EL0 and EL1 accesses to the specified registers are trapped to EL2. |

If [HCR_EL2](AArch64-hcr_el2.md).TGE is 1, this control does not cause any instructions to be trapped.

If EL3 is implemented and EL2 is not implemented, behavior is as if this bit is 0 other than for the purpose of a direct read.

This control applies regardless of the value of the CNTHCTL_EL2.ECV bit.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### ECV, bit [12] when FEAT_ECV_POFF is implemented

Enables the Enhanced Counter Virtualization functionality registers.

When the Enhanced Counter Virtualization is enabled, the behavior is as follows:

- An MRS to [CNTPCT_EL0](AArch64-cntpct_el0.md) from either EL0 or EL1 that is not trapped will return the value (PCount\<63:0\> - [CNTPOFF_EL2](AArch64-cntpoff_el2.md)\<63:0\>).
- The EL1 physical timer interrupt is triggered when ((PCount\<63:0\> - [CNTPOFF_EL2](AArch64-cntpoff_el2.md)\<63:0\>) - PCVal\<63:0\>) is greater than or equal to 0.

PCount\<63:0\> is the physical count returned when [CNTPCT_EL0](AArch64-cntpct_el0.md) is read from EL2 or EL3.

PCVal\<63:0\> is the EL1 physical timer compare value for this timer.

| ECV | Meaning |
| --- | --- |
| 0b0 | Enhanced Counter Virtualization functionality is disabled. |
| 0b1 | Enhanced Counter Virtualization functionality is enabled. |

When [HCR_EL2](AArch64-hcr_el2.md).TGE is 1 or [SCR_EL3](AArch64-scr_el3.md).{NS, EEL2} is {0, 0}, the Effective value of this field is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EL1PTEN, bit [11]

When [HCR_EL2](AArch64-hcr_el2.md).TGE is 0, traps EL0 and EL1 accesses to the EL1 physical timer registers to EL2 when EL2 is enabled in the current Security state, as follows:

- In AArch64 state, accesses to the following registers are trapped to EL2 and reported with EC syndrome value `0x18`, unless they are trapped by [CNTKCTL_EL1](AArch64-cntkctl_el1.md).EL0PTEN:
  - [CNTP_CTL_EL0](AArch64-cntp_ctl_el0.md).
  - [CNTP_CVAL_EL0](AArch64-cntp_cval_el0.md).
  - [CNTP_TVAL_EL0](AArch64-cntp_tval_el0.md).
- In AArch32 state, MRC and MCR accesses to the following registers are trapped and reported using EC syndrome value `0x03` and MRRC and MCRR accesses are trapped and reported using EC syndrome value `0x04`, unless they are trapped by [CNTKCTL_EL1](AArch64-cntkctl_el1.md).EL0PTEN or [CNTKCTL](AArch32-cntkctl.md).PL0PTEN:
  - [CNTP_CTL](AArch32-cntp_ctl.md).
  - [CNTP_CVAL](AArch32-cntp_cval.md).
  - [CNTP_TVAL](AArch32-cntp_tval.md).

| EL1PTEN | Meaning |
| --- | --- |
| 0b0 | EL0 and EL1 accesses to the specified registers are trapped to EL2. |
| 0b1 | This control does not cause any instructions to be trapped. |

When [HCR_EL2](AArch64-hcr_el2.md).TGE is 1, this control does not cause any instructions to be trapped.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### EL1PCTEN, bit [10] (E2H1 variant)

When [HCR_EL2](AArch64-hcr_el2.md).TGE is 0, traps EL0 and EL1 accesses to the EL1 physical counter registers to EL2 when EL2 is enabled in the current Security state, as follows:

- In AArch64 state, accesses to [CNTPCT_EL0](AArch64-cntpct_el0.md) and [CNTPCTSS_EL0](AArch64-cntpctss_el0.md) are trapped to EL2 and reported with EC syndrome value `0x18`, unless they are trapped by [CNTKCTL_EL1](AArch64-cntkctl_el1.md).EL0PCTEN.
- In AArch32 state, MRRC or MCRR accesses to [CNTPCT](AArch32-cntpct.md) are trapped to EL2 and reported with EC syndrome value `0x04`, unless they are trapped by [CNTKCTL_EL1](AArch64-cntkctl_el1.md).EL0PCTEN or [CNTKCTL](AArch32-cntkctl.md).PL0PCTEN.

| EL1PCTEN | Meaning |
| --- | --- |
| 0b0 | EL0 and EL1 accesses to the specified registers are trapped to EL2. |
| 0b1 | This control does not cause any instructions to be trapped. |

When [HCR_EL2](AArch64-hcr_el2.md).TGE is 1, this control does not cause any instructions to be trapped.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### EL0PTEN, bit [9]

When [HCR_EL2](AArch64-hcr_el2.md).TGE is 1, traps EL0 accesses to the physical timer registers to EL2, as follows:

- In AArch64 state, accesses to the following registers are trapped to EL2 and reported with EC syndrome value `0x18`:
  - [CNTP_CTL_EL0](AArch64-cntp_ctl_el0.md).
  - [CNTP_CVAL_EL0](AArch64-cntp_cval_el0.md).
  - [CNTP_TVAL_EL0](AArch64-cntp_tval_el0.md).
- In AArch32 state, MRC and MCR accesses to the following registers are trapped and reported using EC syndrome value `0x03` and MRRC and MCRR accesses are trapped and reported using EC syndrome value `0x04`:
  - [CNTP_CTL](AArch32-cntp_ctl.md).
  - [CNTP_CVAL](AArch32-cntp_cval.md).
  - [CNTP_TVAL](AArch32-cntp_tval.md).

| EL0PTEN | Meaning |
| --- | --- |
| 0b0 | EL0 accesses to the specified registers are trapped to EL2. |
| 0b1 | This control does not cause any instructions to be trapped. |

When [HCR_EL2](AArch64-hcr_el2.md).TGE is 0, this control does not cause any instructions to be trapped.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### EL0VTEN, bit [8]

When [HCR_EL2](AArch64-hcr_el2.md).TGE is 1, traps EL0 accesses to the virtual timer registers to EL2 as follows:

- In AArch64 state, accesses to the following registers are trapped to EL2 and reported with EC syndrome value `0x18`:
  - [CNTV_CTL_EL0](AArch64-cntv_ctl_el0.md).
  - [CNTV_CVAL_EL0](AArch64-cntv_cval_el0.md).
  - [CNTV_TVAL_EL0](AArch64-cntv_tval_el0.md).
- In AArch32 state, MRC and MCR accesses to the following registers are trapped and reported using EC syndrome value `0x03` and MRRC and MCRR accesses are trapped and reported using EC syndrome value `0x04`:
  - [CNTV_CTL](AArch32-cntv_ctl.md).
  - [CNTV_CVAL](AArch32-cntv_cval.md).
  - [CNTV_TVAL](AArch32-cntv_tval.md).

| EL0VTEN | Meaning |
| --- | --- |
| 0b0 | EL0 accesses to the specified registers are trapped to EL2. |
| 0b1 | This control does not cause any instructions to be trapped. |

When [HCR_EL2](AArch64-hcr_el2.md).TGE is 0, this control does not cause any instructions to be trapped.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### EVNTI, bits [7:4]

Selects which bit of [CNTPCT_EL0](AArch64-cntpct_el0.md), as seen from EL2, is the trigger for the event stream generated from that counter when that stream is enabled.

If FEAT_ECV is implemented, and CNTHCTL_EL2.EVNTIS is 1, this field selects a trigger bit in the range 8 to 23 of [CNTPCT_EL0](AArch64-cntpct_el0.md).

Otherwise, this field selects a trigger bit in the range 0 to 15 of [CNTPCT_EL0](AArch64-cntpct_el0.md).

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### EVNTDIR, bit [3]

Controls which transition of the [CNTPCT_EL0](AArch64-cntpct_el0.md) trigger bit, as seen from EL2 and defined by EVNTI, generates an event when the event stream is enabled.

| EVNTDIR | Meaning |
| --- | --- |
| 0b0 | A 0 to 1 transition of the trigger bit triggers an event. |
| 0b1 | A 1 to 0 transition of the trigger bit triggers an event. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### EVNTEN, bit [2]

Enables the generation of an event stream from [CNTPCT_EL0](AArch64-cntpct_el0.md) as seen from EL2.

| EVNTEN | Meaning |
| --- | --- |
| 0b0 | Disables the event stream. |
| 0b1 | Enables the event stream. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### EL0VCTEN, bit [1]

When [HCR_EL2](AArch64-hcr_el2.md).TGE is 1, traps EL0 accesses to the frequency register and virtual counter registers to EL2, as follows:

- In AArch64 state, accesses to the following registers are trapped to EL2 and reported with EC syndrome value `0x18`:
  - [CNTVCT_EL0](AArch64-cntvct_el0.md).
  - [CNTVCTSS_EL0](AArch64-cntvctss_el0.md).
  - [CNTFRQ_EL0](AArch64-cntfrq_el0.md) if [CNTHCTL_EL2](AArch64-cnthctl_el2.md).EL0PCTEN is 0.
- In AArch32 state, MRC and MCR accesses to the following registers are trapped and reported using EC syndrome value `0x03` and MRRC and MCRR accesses are trapped and reported using EC syndrome value `0x04`:
  - [CNTVCT](AArch32-cntvct.md) and if [CNTHCTL](AArch32-cnthctl.md).EL0PCTEN is 0, [CNTFRQ](AArch32-cntfrq.md).

| EL0VCTEN | Meaning |
| --- | --- |
| 0b0 | EL0 accesses to the specified registers are trapped to EL2. |
| 0b1 | This control does not cause any instructions to be trapped. |

If [HCR_EL2](AArch64-hcr_el2.md).TGE is 0, the field is ignored for all purposes other than direct reads and writes of the register.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### EL0PCTEN, bit [0]

Traps EL0 accesses to the frequency register and physical counter registers to EL2, as follows:

- In AArch64 state, accesses to the following registers are trapped to EL2 and reported with EC syndrome value `0x18`:
  - [CNTPCT_EL0](AArch64-cntpct_el0.md).
  - [CNTPCTSS_EL0](AArch64-cntpctss_el0.md).
  - [CNTFRQ_EL0](AArch64-cntfrq_el0.md) if [CNTHCTL_EL2](AArch64-cnthctl_el2.md).EL0VCTEN is 0.
- In AArch32 state, MRC and MCR accesses to the following registers are trapped and reported using EC syndrome value `0x03` and MRRC and MCRR accesses are trapped and reported using EC syndrome value `0x04`:
  - [CNTPCT](AArch32-cntpct.md) and if [CNTHCTL_EL2](AArch64-cnthctl_el2.md).EL0VCTEN is 0, [CNTFRQ](AArch32-cntfrq.md).

| EL0PCTEN | Meaning |
| --- | --- |
| 0b0 | From AArch64 state: EL0 accesses to the specified registers are trapped to EL2. |
| 0b1 | This control does not cause any instructions to be trapped. |

If [HCR_EL2](AArch64-hcr_el2.md).TGE is 0, the control does not cause any instructions to be trapped for all purposes other than direct reads and writes of the register.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

### E2H0 variant otherwise:

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:20]` | RES0 |
| `[19]` | CNTPMASK |
| `[18]` | CNTVMASK |
| `[17]` | EVNTIS |
| `[16]` | EL1NVVCT |
| `[15]` | EL1NVPCT |
| `[14]` | EL1TVCT |
| `[13]` | EL1TVT |
| `[12]` | ECV |
| `[11:8]` | RES0 |
| `[7:4]` | EVNTI |
| `[3]` | EVNTDIR |
| `[2]` | EVNTEN |
| `[1]` | EL1PCEN |
| `[0]` | EL1PCTEN |

The following field descriptions apply in all Armv8.0 implementations.

The descriptions also explain the behavior when EL3 is implemented and EL2 is not implemented.

#### Bits [63:20]

Reserved, **RES0**.

#### CNTPMASK, bit [19] when FEAT_RME is implemented

| CNTPMASK | Meaning |
| --- | --- |
| 0b0 | This control has no effect on [CNTP_CTL_EL0](AArch64-cntp_ctl_el0.md).IMASK. |
| 0b1 | [CNTP_CTL_EL0](AArch64-cntp_ctl_el0.md).IMASK behaves as if set to 1 for all purposes other than a direct read of the field. |

This bit is **RES0** in Non-secure and Secure state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### CNTVMASK, bit [18] when FEAT_RME is implemented

| CNTVMASK | Meaning |
| --- | --- |
| 0b0 | This control has no effect on [CNTV_CTL_EL0](AArch64-cntv_ctl_el0.md).IMASK. |
| 0b1 | [CNTV_CTL_EL0](AArch64-cntv_ctl_el0.md).IMASK behaves as if set to 1 for all purposes other than a direct read of the field. |

This bit is **RES0** in Non-secure and Secure state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EVNTIS, bit [17] when FEAT_ECV is implemented

Controls the scale of the generation of the event stream.

| EVNTIS | Meaning |
| --- | --- |
| 0b0 | The CNTHCTL_EL2.EVNTI field applies to [CNTPCT_EL0](AArch64-cntpct_el0.md)[15:0]. |
| 0b1 | The CNTHCTL_EL2.EVNTI field applies to [CNTPCT_EL0](AArch64-cntpct_el0.md)[23:8]. |

This control applies regardless of the value of the CNTHCTL_EL2.ECV bit.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EL1NVVCT, bit [16] when FEAT_ECV is implemented

When the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{NV2, NV1, NV} is {1, 0, 1}, traps EL1 accesses to the specified EL1 virtual timer registers using the EL02 descriptors to EL2 as follows:

Accesses to CNTV_CTL_EL02 and CNTV_CVAL_EL02 are trapped to EL2 and reported with EC syndrome value `0x18`.

| EL1NVVCT | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | EL1 accesses to the specified registers are trapped to EL2. |

If the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{NV2, NV1, NV} is not {1, 0, 1}, this control does not cause any instructions to be trapped.

If EL3 is implemented and EL2 is not implemented, behavior is as if this bit is 0 other than for the purpose of a direct read.

This control applies regardless of the value of the CNTHCTL_EL2.ECV bit.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EL1NVPCT, bit [15] when FEAT_ECV is implemented

When the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{NV2, NV1, NV} is {1, 0, 1}, traps EL1 accesses to the specified EL1 physical timer registers using the EL02 descriptors to EL2 as follows:

Accesses to CNTP_CTL_EL02 and CNTP_CVAL_EL02 are trapped to EL2 and reported with EC syndrome value `0x18`.

| EL1NVPCT | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | EL1 accesses to the specified registers are trapped to EL2. |

If the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{NV2, NV1, NV} is not {1, 0, 1}, this control does not cause any instructions to be trapped.

If EL3 is implemented and EL2 is not implemented, behavior is as if this bit is 0 other than for the purpose of a direct read.

This control applies regardless of the value of the CNTHCTL_EL2.ECV bit.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EL1TVCT, bit [14] when FEAT_ECV is implemented

Traps EL0 and EL1 accesses to the EL1 virtual counter registers to EL2, when EL2 is enabled in the current Security state, as follows:

- In AArch64 state, accesses to [CNTVCT_EL0](AArch64-cntvct_el0.md) and [CNTVCTSS_EL0](AArch64-cntvctss_el0.md) are trapped to EL2 and reported using EC syndrome value `0x18`, unless they are trapped by [CNTKCTL_EL1](AArch64-cntkctl_el1.md).EL0VCTEN.
- In AArch32 state, accesses to [CNTVCT](AArch32-cntvct.md) are trapped to EL2 and reported using EC syndrome value `0x04`, unless they are trapped by [CNTKCTL_EL1](AArch64-cntkctl_el1.md).EL0VCTEN or [CNTKCTL](AArch32-cntkctl.md).PL0VCTEN.

| EL1TVCT | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | EL0 and EL1 accesses to the specified registers are trapped to EL2. |

If EL3 is implemented and EL2 is not implemented, behavior is as if this bit is 0 other than for the purpose of a direct read.

This control applies regardless of the value of the CNTHCTL_EL2.ECV bit.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EL1TVT, bit [13] when FEAT_ECV is implemented

If the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}, then traps EL0 and EL1 accesses to the EL1 virtual timer registers to EL2, when EL2 is enabled for the current Security state, as follows:

- In AArch64 state, accesses to the following registers are trapped to EL2 and reported with EC syndrome value `0x18`, unless they are trapped by [CNTKCTL_EL1](AArch64-cntkctl_el1.md).EL0VTEN:
  - [CNTV_CTL_EL0](AArch64-cntv_ctl_el0.md).
  - [CNTV_CVAL_EL0](AArch64-cntv_cval_el0.md).
  - [CNTV_TVAL_EL0](AArch64-cntv_tval_el0.md).
- In AArch32 state, MRC and MCR accesses to the following registers are trapped and reported using EC syndrome value `0x03` and MRRC and MCRR accesses are trapped and reported using EC syndrome value `0x04`, unless they are trapped by [CNTKCTL_EL1](AArch64-cntkctl_el1.md).EL0VTEN or [CNTKCTL](AArch32-cntkctl.md).PL0VTEN:
  - [CNTV_CTL](AArch32-cntv_ctl.md).
  - [CNTV_CVAL](AArch32-cntv_cval.md).
  - [CNTV_TVAL](AArch32-cntv_tval.md).

| EL1TVT | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | EL0 and EL1 accesses to the specified registers are trapped to EL2. |

If EL3 is implemented and EL2 is not implemented, behavior is as if this bit is 0 other than for the purpose of a direct read.

This control applies regardless of the value of the CNTHCTL_EL2.ECV bit.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### ECV, bit [12] when FEAT_ECV_POFF is implemented

Enables the Enhanced Counter Virtualization functionality registers.

When the Enhanced Counter Virtualization is enabled, the behavior is as follows:

- An MRS to [CNTPCT_EL0](AArch64-cntpct_el0.md) from either EL0 or EL1 that is not trapped will return the value (PCount\<63:0\> - [CNTPOFF_EL2](AArch64-cntpoff_el2.md)\<63:0\>).
- The EL1 physical timer interrupt is triggered when ((PCount\<63:0\> - [CNTPOFF_EL2](AArch64-cntpoff_el2.md)\<63:0\>) - PCVal\<63:0\>) is greater than or equal to 0.

PCount is the physical count returned when [CNTPCT_EL0](AArch64-cntpct_el0.md) is read from EL2 or EL3.

PCVal\<63:0\> is the EL1 physical timer compare value for this timer.

| ECV | Meaning |
| --- | --- |
| 0b0 | Enhanced Counter Virtualization functionality is disabled. |
| 0b1 | Enhanced Counter Virtualization functionality is enabled. |

When [SCR_EL3](AArch64-scr_el3.md).{NS, EEL2} is {0, 0} or if FEAT_ECV_POFF is not implemented, the Effective value of this field is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [11:8]

Reserved, **RES0**.

#### EVNTI, bits [7:4]

Selects which bit of [CNTPCT_EL0](AArch64-cntpct_el0.md), as seen from EL2,is the trigger for the event stream generated from that counter when that stream is enabled.

If FEAT_ECV is implemented, and CNTHCTL_EL2.EVNTIS is 1, this field selects a trigger bit in the range 8 to 23 of [CNTPCT_EL0](AArch64-cntpct_el0.md).

Otherwise, this field selects a trigger bit in the range 0 to 15 of [CNTPCT_EL0](AArch64-cntpct_el0.md).

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### EVNTDIR, bit [3]

Controls which transition of the [CNTPCT_EL0](AArch64-cntpct_el0.md) trigger bit, as seen from EL2 and defined by EVNTI, generates an event when the event stream is enabled.

| EVNTDIR | Meaning |
| --- | --- |
| 0b0 | A 0 to 1 transition of the trigger bit triggers an event. |
| 0b1 | A 1 to 0 transition of the trigger bit triggers an event. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### EVNTEN, bit [2]

Enables the generation of an event stream from [CNTPCT_EL0](AArch64-cntpct_el0.md) as seen from EL2.

| EVNTEN | Meaning |
| --- | --- |
| 0b0 | Disables the event stream. |
| 0b1 | Enables the event stream. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### EL1PCEN, bit [1]

Traps EL0 and EL1 accesses to the EL1 physical timer registers to EL2 when EL2 is enabled in the current Security state, as follows:

- In AArch64 state, accesses to [CNTP_CTL_EL0](AArch64-cntp_ctl_el0.md), [CNTP_CVAL_EL0](AArch64-cntp_cval_el0.md), [CNTP_TVAL_EL0](AArch64-cntp_tval_el0.md) are trapped to EL2, reported using EC syndrome value `0x18`, unless they are trapped by [CNTKCTL_EL1](AArch64-cntkctl_el1.md).EL0PTEN.
- In AArch32 state, MRC or MCR accesses to the following registers are trapped to EL2 and reported using EC syndrome value `0x03`, and MRRC and MCRR accesses are trapped to EL2, reported using EC syndrome value `0x04`, unless they are trapped by [CNTKCTL_EL1](AArch64-cntkctl_el1.md).EL0PTEN or [CNTKCTL](AArch32-cntkctl.md).PL0PTEN:
  - [CNTP_CTL](AArch32-cntp_ctl.md), [CNTP_CVAL](AArch32-cntp_cval.md), [CNTP_TVAL](AArch32-cntp_tval.md).

| EL1PCEN | Meaning |
| --- | --- |
| 0b0 | EL0 and EL1 accesses to the specified registers are trapped to EL2. |
| 0b1 | This control does not cause any instructions to be trapped. |

If EL3 is implemented and EL2 is not implemented, behavior is as if this bit is 1 other than for the purpose of a direct read.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### EL1PCTEN, bit [0] (E2H0 variant)

Traps EL0 and EL1 accesses to the EL1 physical counter registers to EL2 when EL2 is enabled in the current Security state, as follows:

- In AArch64 state, accesses to [CNTPCT_EL0](AArch64-cntpct_el0.md) and [CNTPCTSS_EL0](AArch64-cntpctss_el0.md) are trapped to EL2 and reported using EC syndrome value `0x18`, unless they are trapped by [CNTKCTL_EL1](AArch64-cntkctl_el1.md).EL0PCTEN.
- In AArch32 state, MRRC or MCRR accesses to [CNTPCT](AArch32-cntpct.md) are trapped to EL2 and reported using EC syndrome value `0x04`, unless they are trapped by [CNTKCTL_EL1](AArch64-cntkctl_el1.md).EL0PCTEN or [CNTKCTL](AArch32-cntkctl.md).PL0PCTEN.

| EL1PCTEN | Meaning |
| --- | --- |
| 0b0 | EL0 and EL1 accesses to the specified registers are trapped to EL2. |
| 0b1 | This control does not cause any instructions to be trapped. |

If EL3 is implemented and EL2 is not implemented, behavior is as if this bit is 1 other than for the purpose of a direct read.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

When the Effective value of [HCR_EL2](AArch64-hcr_el2.md).E2H is 1, without explicit synchronization, accesses from EL2 using the accessor name CNTHCTL_EL2 or CNTKCTL_EL1 are not guaranteed to be ordered with respect to accesses using the other accessor name.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, CNTHCTL_EL2
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b1110, CRm = 0b0001, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    X{64}(t) = CNTHCTL_EL2();
elsif PSTATE.EL == EL3 then
    X{64}(t) = CNTHCTL_EL2();
end;
```

```asm
MSR CNTHCTL_EL2, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b1110, CRm = 0b0001, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    CNTHCTL_EL2() = X{64}(t);
elsif PSTATE.EL == EL3 then
    CNTHCTL_EL2() = X{64}(t);
end;
```

#### When FEAT_VHE is implemented

```asm
MRS <Xt>, CNTKCTL_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b1110, CRm = 0b0001, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    X{64}(t) = CNTKCTL_EL1();
elsif PSTATE.EL == EL2 then
    if ELIsInHost(EL2) then
        X{64}(t) = CNTHCTL_EL2_VHE(CNTHCTL_EL2());
    else
        X{64}(t) = CNTKCTL_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = CNTKCTL_EL1();
end;
```

#### When FEAT_VHE is implemented

```asm
MSR CNTKCTL_EL1, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b1110, CRm = 0b0001, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    CNTKCTL_EL1() = X{64}(t);
elsif PSTATE.EL == EL2 then
    if ELIsInHost(EL2) then
        CNTHCTL_EL2() = CNTHCTL_EL2_VHE(X{64}(t));
    else
        CNTKCTL_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    CNTKCTL_EL1() = X{64}(t);
end;
```
