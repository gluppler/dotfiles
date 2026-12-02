# PMUSERENR_EL0 — Performance Monitors User Enable Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-pmuserenr_el0.html)

Enables or disables EL0 access to the Performance Monitors.

### Configuration

AArch64 System register PMUSERENR_EL0 bits [31:0] are architecturally mapped to AArch32 System register [PMUSERENR[31:0]](AArch32-pmuserenr.md).

This register is present only when FEAT_PMUv3 is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to PMUSERENR_EL0 are **UNDEFINED**.

### Attributes

PMUSERENR_EL0 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:7]` | RES0 |
| `[6]` | TID |
| `[5]` | IR |
| `[4]` | UEN |
| `[3]` | ER |
| `[2]` | CR |
| `[1]` | SW |
| `[0]` | EN |

#### Bits [63:7]

Reserved, **RES0**.

#### TID, bit [6] when FEAT_PMUv3p9 is implemented

Trap ID registers. Traps EL0 read access to common event identification registers.

| TID | Meaning |
| --- | --- |
| 0b0 | Accesses to PMCEID\<n\>_EL0 and PMCEID\<n\> are not trapped by this mechanism. |
| 0b1 | EL0 read accesses to PMCEID\<n\>_EL0 and PMCEID\<n\> are trapped. |

In AArch64 state, the register accesses affected by this control are:

- `MRS` reads of [PMCEID0_EL0](AArch64-pmceid0_el0.md) and [PMCEID1_EL0](AArch64-pmceid1_el0.md).

In AArch32 state, the register accesses affected by this control are:

- `MRC` reads of [PMCEID0](AArch32-pmceid0.md), [PMCEID1](AArch32-pmceid1.md), [PMCEID2](AArch32-pmceid2.md), and [PMCEID3](AArch32-pmceid3.md).

When trapped, reads generate an exception to EL1, or to EL2 when EL2 is implemented and enabled for the current Security state and [HCR_EL2](AArch64-hcr_el2.md).TGE is 1, and:

- AArch64 `MRS` reads are reported using EC syndrome value `0x18`.
- AArch32 `MRC` reads are reported using EC syndrome value `0x03`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### IR, bit [5] when FEAT_PMUv3_ICNTR is implemented

Instruction counter Read-only. When PMUSERENR_EL0.UEN is 1, controls whether EL0 writes to instruction counter are ignored.

| IR | Meaning |
| --- | --- |
| 0b0 | EL0 accesses are not affected by this mechanism. |
| 0b1 | If the Effective value of [PMUSERENR_EL0](AArch64-pmuserenr_el0.md).UEN is 1, then all of the following apply at EL0:<br>• Writes to [PMICNTR_EL0](AArch64-pmicntr_el0.md) are ignored.<br>• The controls associated with instruction counter are RAZ/WI.<br>• Writes to [PMZR_EL0](AArch64-pmzr_el0.md).F0 are ignored. |

The controls associated with [PMICNTR_EL0](AArch64-pmicntr_el0.md) that are accessible at EL0 are [PMCNTENSET_EL0](AArch64-pmcntenset_el0.md).F0, [PMCNTENCLR_EL0](AArch64-pmcntenclr_el0.md).F0, [PMOVSSET_EL0](AArch64-pmovsset_el0.md).F0, and [PMOVSCLR_EL0](AArch64-pmovsclr_el0.md).F0.

Ignored writes are not trapped and do not generate an exception.

This field is ignored by the PE when any of the following are true:

- PMUSERENR_EL0.UEN is 0.
- The access generates an exception.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### UEN, bit [4] when FEAT_PMUv3p9 is implemented

User Enable, with access controlled by [PMUACR_EL1](AArch64-pmuacr_el1.md). Enables EL0 read/write access to PMU System registers, other than [PMCR_EL0](AArch64-pmcr_el0.md).

| UEN | Meaning |
| --- | --- |
| 0b0 | If FEAT_PMUv3_ICNTR is implemented, then EL0 accesses to [PMICFILTR_EL0](AArch64-pmicfiltr_el0.md) and [PMICNTR_EL0](AArch64-pmicntr_el0.md) are trapped.<br>EL0 accesses to the other specified PMU System registers, [PMCR_EL0](AArch64-pmcr_el0.md), and [PMCR](AArch32-pmcr.md) are trapped, unless enabled by PMUSERENR_EL0.{ER,CR,SW,EN}. |
| 0b1 | EL0 accesses to the specified PMU System registers are enabled, unless trapped by another control. The behavior of permitted accesses is controlled by PMUSERENR_EL0.{ IR, ER,CR,SW} and [PMUACR_EL1](AArch64-pmuacr_el1.md).<br>EL0 accesses to [PMCR_EL0](AArch64-pmcr_el0.md) and [PMCR](AArch32-pmcr.md) are trapped. |

In AArch64 state, the register accesses affected by this control are:

- `MRS` or `MSR` accesses to the following registers:
  - [PMCCFILTR_EL0](AArch64-pmccfiltr_el0.md), [PMCCNTR_EL0](AArch64-pmccntr_el0.md), [PMCNTENCLR_EL0](AArch64-pmcntenclr_el0.md), [PMCNTENSET_EL0](AArch64-pmcntenset_el0.md), [PMEVCNTR\<n\>_EL0](AArch64-pmevcntrn_el0.md), [PMEVTYPER\<n\>_EL0](AArch64-pmevtypern_el0.md), [PMOVSCLR_EL0](AArch64-pmovsclr_el0.md), [PMOVSSET_EL0](AArch64-pmovsset_el0.md), [PMSELR_EL0](AArch64-pmselr_el0.md), [PMXEVCNTR_EL0](AArch64-pmxevcntr_el0.md), and [PMXEVTYPER_EL0](AArch64-pmxevtyper_el0.md).
  - If FEAT_PMUv3_ICNTR is implemented, [PMICFILTR_EL0](AArch64-pmicfiltr_el0.md) and [PMICNTR_EL0](AArch64-pmicntr_el0.md).
- `MRS` reads of [PMCEID0_EL0](AArch64-pmceid0_el0.md) and [PMCEID1_EL0](AArch64-pmceid1_el0.md).
- `MSR` writes to [PMSWINC_EL0](AArch64-pmswinc_el0.md) and [PMZR_EL0](AArch64-pmzr_el0.md).

In AArch32 state, the register accesses affected by this control are:

- `MRC` or `MCR` accesses to [PMCCFILTR](AArch32-pmccfiltr.md), [PMCCNTR](AArch32-pmccntr.md), [PMCNTENCLR](AArch32-pmcntenclr.md), [PMCNTENSET](AArch32-pmcntenset.md), [PMEVCNTR\<n\>](AArch32-pmevcntrn.md), [PMEVTYPER\<n\>](AArch32-pmevtypern.md), [PMOVSR](AArch32-pmovsr.md), [PMOVSSET](AArch32-pmovsset.md), [PMSELR](AArch32-pmselr.md), [PMXEVCNTR](AArch32-pmxevcntr.md), and [PMXEVTYPER](AArch32-pmxevtyper.md).
- `MRC` reads of [PMCEID0](AArch32-pmceid0.md), [PMCEID1](AArch32-pmceid1.md), [PMCEID2](AArch32-pmceid2.md), and [PMCEID3](AArch32-pmceid3.md).
- `MCR` writes to [PMSWINC](AArch32-pmswinc.md).
- `MRRC` or `MCRR` accesses to [PMCCNTR](AArch32-pmccntr.md).

When trapped, reads and writes generate an exception to EL1, or to EL2 when EL2 is implemented and enabled for the current Security state and [HCR_EL2](AArch64-hcr_el2.md).TGE is 1, and:

- AArch64 `MRS` and `MSR` accesses are reported using EC syndrome value `0x18`.
- AArch32 `MRC` and `MCR` accesses are reported using EC syndrome value `0x03`.
- AArch32 `MRRC` and `MCRR` accesses are reported using EC syndrome value `0x04`.

This field is ignored by the PE and treated as zero when EL1 is using AArch32.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### ER, bit [3] when FEAT_PMUv3p9 is implemented

Event counters Read enable or Read-only.

When PMUSERENR_EL0.{UEN,EN} is {0,0}, PMUSERENR_EL0.ER enables EL0 reads of the event counters and EL0 reads and writes of the select register.

When PMUSERENR_EL0.UEN is 1, EL0 reads of the event counters and EL0 writes to [PMZR_EL0](AArch64-pmzr_el0.md) are enabled by PMUSERENR_EL0.UEN, unless trapped by another control, and PMUSERENR_EL0.ER controls the behavior of EL0 writes to the event counters and [PMZR_EL0](AArch64-pmzr_el0.md).

| ER | Meaning |
| --- | --- |
| 0b0 | When PMUSERENR_EL0.UEN == 0, EL0 reads of the event counters and EL0 reads and writes of the select register are disabled, unless enabled by PMUSERENR_EL0.EN.<br>When PMUSERENR_EL0.UEN == 1, permitted EL0 writes are not affected by this mechanism. |
| 0b1 | When PMUSERENR_EL0.UEN == 0, EL0 reads of the event counters and EL0 reads and writes of the select register are enabled, unless trapped by another control.<br>When PMUSERENR_EL0.UEN == 1, permitted EL0 writes to the event counters and [PMZR_EL0](AArch64-pmzr_el0.md).P[30:0] are ignored. |

In AArch64 state, the register accesses affected by this control are:

- When PMUSERENR_EL0.{UEN,EN} is {0,0}:
  - `MRS` reads of [PMEVCNTR\<n\>_EL0](AArch64-pmevcntrn_el0.md) and [PMXEVCNTR_EL0](AArch64-pmxevcntr_el0.md).
  - `MRS` and `MSR` accesses to [PMSELR_EL0](AArch64-pmselr_el0.md).
- When PMUSERENR_EL0.UEN is 1, `MSR` writes to [PMZR_EL0](AArch64-pmzr_el0.md).P\<n\>, [PMEVCNTR\<n\>_EL0](AArch64-pmevcntrn_el0.md), and [PMXEVCNTR_EL0](AArch64-pmxevcntr_el0.md).

In AArch32 state, the register accesses affected by this control are:

- When PMUSERENR_EL0.{UEN,EN} is {0,0}:
  - `MRC` reads of [PMEVCNTR\<n\>](AArch32-pmevcntrn.md) and [PMXEVCNTR](AArch32-pmxevcntr.md).
  - `MRC` and `MCR` accesses to [PMSELR](AArch32-pmselr.md).
- When PMUSERENR_EL0.UEN is 1, `MCR` writes to [PMEVCNTR\<n\>](AArch32-pmevcntrn.md) and [PMXEVCNTR](AArch32-pmxevcntr.md).

When disabled, reads and writes generate an exception to EL1, or to EL2 when EL2 is implemented and enabled for the current Security state and [HCR_EL2](AArch64-hcr_el2.md).TGE is 1, and:

- AArch64 `MRS` and `MSR` accesses are reported using EC syndrome value `0x18`.
- AArch32 `MRC` and `MCR` accesses are reported using EC syndrome value `0x03`.

Ignored writes are not trapped and do not generate an exception.

This field is ignored by the PE when PMUSERENR_EL0.{UEN,EN} == {0,1}.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Event counters Read enable.

When PMUSERENR_EL0.EN is 0, PMUSERENR_EL0.ER enables EL0 reads of the event counters and EL0 reads and writes of the select register.

| ER | Meaning |
| --- | --- |
| 0b0 | EL0 reads of the event counters and EL0 reads and writes of the select register are disabled, unless enabled by PMUSERENR_EL0.EN. |
| 0b1 | EL0 reads of the event counters and EL0 reads and writes of the select register are enabled, unless trapped by another control. |

In AArch64 state, the register accesses affected by this control are:

- `MRS` reads of [PMEVCNTR\<n\>_EL0](AArch64-pmevcntrn_el0.md) and [PMXEVCNTR_EL0](AArch64-pmxevcntr_el0.md).
- `MRS` and `MSR` accesses to [PMSELR_EL0](AArch64-pmselr_el0.md).

In AArch32 state, the register accesses affected by this control are:

- `MRC` reads of [PMEVCNTR\<n\>](AArch32-pmevcntrn.md) and [PMXEVCNTR](AArch32-pmxevcntr.md).
- `MRC` and `MCR` accesses to [PMSELR](AArch32-pmselr.md).

When disabled, reads and writes generate an exception to EL1, or to EL2 when EL2 is implemented and enabled for the current Security state and [HCR_EL2](AArch64-hcr_el2.md).TGE is 1, and:

- AArch64 `MRS` and `MSR` accesses are reported using EC syndrome value `0x18`.
- AArch32 `MRC` and `MCR` accesses are reported using EC syndrome value `0x03`.

This field is ignored by the PE when PMUSERENR_EL0.EN == 1.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### CR, bit [2] when FEAT_PMUv3p9 is implemented

Cycle counter Read enable or Read-only.

When PMUSERENR_EL0.{UEN,EN} is {0,0}, PMUSERENR_EL0.CR enables EL0 reads of the cycle counter.

When PMUSERENR_EL0.UEN is 1, EL0 reads of the cycle counter and EL0 writes to [PMZR_EL0](AArch64-pmzr_el0.md) are enabled by PMUSERENR_EL0.UEN, unless trapped by another control, and PMUSERENR_EL0.CR controls the behavior of EL0 writes to the cycle counter and [PMZR_EL0](AArch64-pmzr_el0.md).

| CR | Meaning |
| --- | --- |
| 0b0 | When PMUSERENR_EL0.UEN == 0, EL0 reads of the cycle counter are disabled, unless enabled by PMUSERENR_EL0.EN.<br>When PMUSERENR_EL0.UEN == 1, permitted EL0 writes are not affected by this mechanism. |
| 0b1 | When PMUSERENR_EL0.UEN == 0, EL0 reads of the cycle counter are enabled, unless trapped by another control.<br>When PMUSERENR_EL0.UEN == 1, permitted EL0 writes to the cycle counter and [PMZR_EL0](AArch64-pmzr_el0.md).C are ignored. |

In AArch64 state, the register accesses affected by this control are:

- When PMUSERENR_EL0.{UEN,EN} is {0,0}, `MRS` reads of [PMCCNTR_EL0](AArch64-pmccntr_el0.md).
- When PMUSERENR_EL0.UEN is 1, `MSR` writes to [PMZR_EL0](AArch64-pmzr_el0.md).C and [PMCCNTR_EL0](AArch64-pmccntr_el0.md).

In AArch32 state, the register accesses affected by this control are:

- When PMUSERENR_EL0.{UEN,EN} is {0,0}:
  - `MRC` reads of [PMCCNTR](AArch32-pmccntr.md).
  - `MRRC` reads of [PMCCNTR](AArch32-pmccntr.md).
- When PMUSERENR_EL0.UEN is 1:
  - `MCR` writes to [PMCCNTR](AArch32-pmccntr.md).
  - `MCRR` writes to [PMCCNTR](AArch32-pmccntr.md).

When disabled, reads generate an exception to EL1, or to EL2 when EL2 is implemented and enabled for the current Security state and [HCR_EL2](AArch64-hcr_el2.md).TGE is 1, and:

- AArch64 `MRS` reads are reported using EC syndrome value `0x18`.
- AArch32 `MRC` reads are reported using EC syndrome value `0x03`.
- AArch32 `MRRC` reads are reported using EC syndrome value `0x04`.

Ignored writes are not trapped and do not generate an exception.

This field is ignored by the PE when PMUSERENR_EL0.{UEN,EN} == {0,1}.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Cycle counter Read enable.

When PMUSERENR_EL0.EN is 0, PMUSERENR_EL0.CR enables EL0 reads of the cycle counter.

| CR | Meaning |
| --- | --- |
| 0b0 | EL0 reads of the cycle counter are disabled, unless enabled by PMUSERENR_EL0.EN. |
| 0b1 | EL0 reads of the cycle counter are enabled, unless trapped by another control. |

In AArch64 state, the register accesses affected by this control are:

- `MRS` reads of [PMCCNTR_EL0](AArch64-pmccntr_el0.md).

In AArch32 state, the register accesses affected by this control are:

- `MRC` reads of [PMCCNTR](AArch32-pmccntr.md).
- `MRRC` reads of [PMCCNTR](AArch32-pmccntr.md).

When disabled, reads generate an exception to EL1, or to EL2 when EL2 is implemented and enabled for the current Security state and [HCR_EL2](AArch64-hcr_el2.md).TGE is 1, and:

- AArch64 `MRS` reads are reported using EC syndrome value `0x18`.
- AArch32 `MRC` reads are reported using EC syndrome value `0x03`.
- AArch32 `MRRC` reads are reported using EC syndrome value `0x04`.

This field is ignored by the PE when PMUSERENR_EL0.EN == 1.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### SW, bit [1] when FEAT_PMUv3p9 is implemented

Software increment register Write enable.

When PMUSERENR_EL0.UEN is 0, PMUSERENR_EL0.SW enables EL0 writes to the Software increment register.

When PMUSERENR_EL0.UEN is 1, EL0 writes to the Software increment register are enabled by PMUSERENR_EL0.UEN, unless trapped by another control, and PMUSERENR_EL0.SW controls the behavior of EL0 writes to the Software increment register.

| SW | Meaning |
| --- | --- |
| 0b0 | When PMUSERENR_EL0.UEN == 0, EL0 writes to the Software increment register are disabled, unless enabled by PMUSERENR_EL0.EN.<br>When PMUSERENR_EL0.UEN == 1, permitted EL0 writes are not affected by this mechanism. |
| 0b1 | When PMUSERENR_EL0.UEN == 0, EL0 writes to the Software increment register are enabled, unless trapped by another control.<br>When PMUSERENR_EL0.UEN == 1, permitted EL0 writes to the Software increment register ignore the value of [PMUACR_EL1](AArch64-pmuacr_el1.md). |

In AArch64 state, the register accesses affected by this control are:

- `MSR` writes to [PMSWINC_EL0](AArch64-pmswinc_el0.md).

In AArch32 state, the register accesses affected by this control are:

- `MCR` writes to [PMSWINC](AArch32-pmswinc.md).

When disabled, writes generate an exception to EL1, or to EL2 when EL2 is implemented and enabled for the current Security state and [HCR_EL2](AArch64-hcr_el2.md).TGE is 1, and:

- AArch64 `MSR` writes are reported using EC syndrome value `0x18`.
- AArch32 `MCR` writes are reported using EC syndrome value `0x03`.

This field is ignored by the PE when PMUSERENR_EL0.{UEN,EN} == {0,1}.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Software increment register Write enable.

When PMUSERENR_EL0.EN is 0, PMUSERENR_EL0.SW enables EL0 writes to the Software increment register.

| SW | Meaning |
| --- | --- |
| 0b0 | EL0 writes to the Software increment register are disabled, unless enabled by PMUSERENR_EL0.EN. |
| 0b1 | EL0 writes to the Software increment register are enabled, unless trapped by another control. |

In AArch64 state, the register accesses affected by this control are:

- `MSR` writes to [PMSWINC_EL0](AArch64-pmswinc_el0.md).

In AArch32 state, the register accesses affected by this control are:

- `MCR` writes to [PMSWINC](AArch32-pmswinc.md).

When disabled, writes generate an exception to EL1, or to EL2 when EL2 is implemented and enabled for the current Security state and [HCR_EL2](AArch64-hcr_el2.md).TGE is 1, and:

- AArch64 `MSR` writes are reported using EC syndrome value `0x18`.
- AArch32 `MCR` writes are reported using EC syndrome value `0x03`.

This field is ignored by the PE when PMUSERENR_EL0.EN == 1.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### EN, bit [0]

Enable.

Enables EL0 read/write access to PMU System registers, other than the instruction counter.

| EN | Meaning |
| --- | --- |
| 0b0 | EL0 accesses to the specified PMU System registers are trapped, unless enabled by PMUSERENR_EL0.{UEN,ER,CR,SW}. |
| 0b1 | EL0 accesses to the specified PMU System registers are enabled, unless trapped by another control. |

In AArch64 state, the register accesses affected by this control are:

- `MRS` or `MSR` accesses to [PMCCFILTR_EL0](AArch64-pmccfiltr_el0.md), [PMCCNTR_EL0](AArch64-pmccntr_el0.md), [PMCNTENCLR_EL0](AArch64-pmcntenclr_el0.md), [PMCNTENSET_EL0](AArch64-pmcntenset_el0.md), [PMCR_EL0](AArch64-pmcr_el0.md), [PMEVCNTR\<n\>_EL0](AArch64-pmevcntrn_el0.md), [PMEVTYPER\<n\>_EL0](AArch64-pmevtypern_el0.md), [PMOVSCLR_EL0](AArch64-pmovsclr_el0.md), [PMOVSSET_EL0](AArch64-pmovsset_el0.md), [PMSELR_EL0](AArch64-pmselr_el0.md), [PMXEVCNTR_EL0](AArch64-pmxevcntr_el0.md), and [PMXEVTYPER_EL0](AArch64-pmxevtyper_el0.md).
- `MRS` reads of [PMCEID0_EL0](AArch64-pmceid0_el0.md) and [PMCEID1_EL0](AArch64-pmceid1_el0.md).
- `MSR` writes to the following registers:
  - [PMSWINC_EL0](AArch64-pmswinc_el0.md).
  - If FEAT_PMUv3p9 is implemented, [PMZR_EL0](AArch64-pmzr_el0.md).

> When FEAT_PMUv3_ICNTR is implemented, this field does not affect `MRS` and `MSR` accesses to [PMICNTR_EL0](AArch64-pmicntr_el0.md) and [PMICFILTR_EL0](AArch64-pmicfiltr_el0.md).

In AArch32 state, the register accesses affected by this control are:

- `MRC` or `MCR` accesses to [PMCCFILTR](AArch32-pmccfiltr.md), [PMCCNTR](AArch32-pmccntr.md), [PMCNTENCLR](AArch32-pmcntenclr.md), [PMCNTENSET](AArch32-pmcntenset.md), [PMCR](AArch32-pmcr.md), [PMEVCNTR\<n\>](AArch32-pmevcntrn.md), [PMEVTYPER\<n\>](AArch32-pmevtypern.md), [PMOVSR](AArch32-pmovsr.md), [PMOVSSET](AArch32-pmovsset.md), [PMSELR](AArch32-pmselr.md), [PMXEVCNTR](AArch32-pmxevcntr.md), and [PMXEVTYPER](AArch32-pmxevtyper.md).
- `MRC` reads of the following registers:
  - [PMCEID0](AArch32-pmceid0.md) and [PMCEID1](AArch32-pmceid1.md).
  - If FEAT_PMUv3p1 is implemented, [PMCEID2](AArch32-pmceid2.md) and [PMCEID3](AArch32-pmceid3.md).
- `MCR` writes to [PMSWINC](AArch32-pmswinc.md).
- `MRRC` or `MCRR` accesses to [PMCCNTR](AArch32-pmccntr.md).

When trapped, reads and writes generate an exception to EL1, or to EL2 when EL2 is implemented and enabled for the current Security state and [HCR_EL2](AArch64-hcr_el2.md).TGE is 1, and:

- AArch64 `MRS` and `MSR` accesses are reported using EC syndrome value `0x18`.
- AArch32 `MRC` and `MCR` accesses are reported using EC syndrome value `0x03`.
- AArch32 `MRRC` and `MCRR` accesses are reported using EC syndrome value `0x04`.

This field is ignored by the PE when FEAT_PMUv3p9 is implemented and PMUSERENR_EL0.UEN == 1.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, PMUSERENR_EL0
```

Encoding: `(op0 = 0b11, op1 = 0b011, CRn = 0b1001, CRm = 0b1110, op2 = 0b000)`

```asl
if !(IsFeatureImplemented(FEAT_PMUv3) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && MDCR_EL3().TPM == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    if EL2Enabled() && EffectivelyAtEL0NotInHost() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGRTR_EL2().PMUSERENR_EL0 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && MDCR_EL2().TPM == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && MDCR_EL3().TPM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = PMUSERENR_EL0();
    end;
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGRTR_EL2().PMUSERENR_EL0 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && MDCR_EL2().TPM == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && MDCR_EL3().TPM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = PMUSERENR_EL0();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && MDCR_EL3().TPM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = PMUSERENR_EL0();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = PMUSERENR_EL0();
end;
```

```asm
MSR PMUSERENR_EL0, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b011, CRn = 0b1001, CRm = 0b1110, op2 = 0b000)`

```asl
if !(IsFeatureImplemented(FEAT_PMUv3) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().TPM == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGWTR_EL2().PMUSERENR_EL0 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && MDCR_EL2().TPM == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && MDCR_EL3().TPM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        PMUSERENR_EL0() = X{64}(t);
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && MDCR_EL3().TPM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        PMUSERENR_EL0() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    PMUSERENR_EL0() = X{64}(t);
end;
```
