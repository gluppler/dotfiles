# CNTKCTL_EL1 — Counter-timer Kernel Control Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-cntkctl_el1.html)

When the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is {1, 1}, this register does not cause any event stream from the virtual counter to be generated, and does not control access to the counters and timers. The access to counters and timers at EL0 is controlled by [CNTHCTL_EL2](AArch64-cnthctl_el2.md).

When FEAT_VHE is not implemented, or when the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}, this register controls the generation of an event stream from the virtual counter, and access from EL0 to the physical counter, virtual counter, EL1 physical timers, and the virtual timer.

### Configuration

AArch64 System register CNTKCTL_EL1 bits [31:0] are architecturally mapped to AArch32 System register [CNTKCTL[31:0]](AArch32-cntkctl.md).

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to CNTKCTL_EL1 are **UNDEFINED**.

### Attributes

CNTKCTL_EL1 is a 64-bit register.

## Field descriptions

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

#### CNTPMASK, bit [19] when FEAT_RME is implemented and FEAT_NV2p1 is implemented

Reserved for software use in nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### CNTVMASK, bit [18] when FEAT_RME is implemented and FEAT_NV2p1 is implemented

Reserved for software use in nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EVNTIS, bit [17] when FEAT_ECV is implemented

Controls the scale of the generation of the event stream.

| EVNTIS | Meaning |
| --- | --- |
| 0b0 | The CNTKCTL_EL1.EVNTI field applies to [CNTVCT_EL0](AArch64-cntvct_el0.md)[15:0]. |
| 0b1 | The CNTKCTL_EL1.EVNTI field applies to [CNTVCT_EL0](AArch64-cntvct_el0.md)[23:8]. |

This control applies regardless of the value of the [CNTHCTL_EL2](AArch64-cnthctl_el2.md).ECV bit.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EL1NVVCT, bit [16] when FEAT_ECV is implemented and FEAT_NV2p1 is implemented

Reserved for software use in nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EL1NVPCT, bit [15] when FEAT_ECV is implemented and FEAT_NV2p1 is implemented

Reserved for software use in nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EL1TVCT, bit [14] when FEAT_ECV is implemented and FEAT_NV2p1 is implemented

Reserved for software use in nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EL1TVT, bit [13] when FEAT_ECV is implemented and FEAT_NV2p1 is implemented

Reserved for software use in nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### ECV, bit [12] when FEAT_ECV is implemented and FEAT_NV2p1 is implemented

Reserved for software use in nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EL1PTEN, bit [11] when FEAT_NV2p1 is implemented

Reserved for software use in nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EL1PCTEN, bit [10] when FEAT_NV2p1 is implemented

Reserved for software use in nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EL0PTEN, bit [9]

Traps EL0 accesses to the physical timer registers to EL1, or to EL2 when it is implemented and enabled for the current Security state and [HCR_EL2](AArch64-hcr_el2.md).TGE is 1, as follows:

- In AArch64 state, the following registers are trapped and reported using EC syndrome value `0x18`:
  - [CNTP_CTL_EL0](AArch64-cntp_ctl_el0.md), [CNTP_CVAL_EL0](AArch64-cntp_cval_el0.md), and [CNTP_TVAL_EL0](AArch64-cntp_tval_el0.md).
- In AArch32 state, MRC and MCR accesses to the following registers are trapped and reported using EC syndrome value `0x03`, MRRC and MCRR accesses are trapped and reported using EC syndrome value `0x04`:
  - [CNTP_CTL](AArch32-cntp_ctl.md), [CNTP_CVAL](AArch32-cntp_cval.md), [CNTP_TVAL](AArch32-cntp_tval.md).

| EL0PTEN | Meaning |
| --- | --- |
| 0b0 | EL0 accesses to the physical timer registers are trapped to EL1. |
| 0b1 | This control does not cause any instructions to be trapped. |

When the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is {1, 1}, this control does not cause any instructions to be trapped.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### EL0VTEN, bit [8]

Traps EL0 accesses to the virtual timer registers to EL1, or to EL2 when it is implemented and enabled for the current Security state and [HCR_EL2](AArch64-hcr_el2.md).TGE is 1, as follows:

- In AArch64 state, accesses to the following registers are trapped and reported using EC syndrome value `0x18`:
  - [CNTV_CTL_EL0](AArch64-cntv_ctl_el0.md), [CNTV_CVAL_EL0](AArch64-cntv_cval_el0.md), and [CNTV_TVAL_EL0](AArch64-cntv_tval_el0.md).
- In AArch32 state, MRC and MCR accesses to the following registers are trapped and reported using EC syndrome value `0x03`, MRRC and MCRR accesses are trapped using EC syndrome value `0x04`:
  - [CNTV_CTL](AArch32-cntv_ctl.md), [CNTV_CVAL](AArch32-cntv_cval.md), and [CNTV_TVAL](AArch32-cntv_tval.md).

| EL0VTEN | Meaning |
| --- | --- |
| 0b0 | EL0 accesses to the virtual timer registers are trapped. |
| 0b1 | This control does not cause any instructions to be trapped. |

When the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is {1, 1}, this control does not cause any instructions to be trapped.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### EVNTI, bits [7:4]

Selects which bit of [CNTVCT_EL0](AArch64-cntvct_el0.md), as seen from EL1, is the trigger for the event stream generated from that counter when that stream is enabled.

If FEAT_ECV is implemented, and CNTKCTL_EL1.EVNTIS is 1, this field selects a trigger bit in the range 8 to 23 of [CNTVCT_EL0](AArch64-cntvct_el0.md).

Otherwise, this field selects a trigger bit in the range 0 to 15 of [CNTVCT_EL0](AArch64-cntvct_el0.md).

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### EVNTDIR, bit [3]

Controls which transition of the [CNTVCT_EL0](AArch64-cntvct_el0.md) trigger bit, as seen from EL1 and defined by EVNTI, generates an event when the event stream is enabled.

| EVNTDIR | Meaning |
| --- | --- |
| 0b0 | A 0 to 1 transition of the trigger bit triggers an event. |
| 0b1 | A 1 to 0 transition of the trigger bit triggers an event. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### EVNTEN, bit [2]

When FEAT_VHE is not implemented, or the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}, enables the generation of an event stream from [CNTVCT_EL0](AArch64-cntvct_el0.md) as seen from EL1.

| EVNTEN | Meaning |
| --- | --- |
| 0b0 | Disables the event stream. |
| 0b1 | Enables the event stream. |

When the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is {1, 1}, this control does not enable the event stream.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### EL0VCTEN, bit [1]

Traps EL0 accesses to the frequency register and virtual counter registers to EL1, or to EL2 when it is implemented and enabled for the current Security state and [HCR_EL2](AArch64-hcr_el2.md).TGE is 1, as follows:

- In AArch64 state, accesses to the following registers are trapped and reported using EC syndrome value `0x18`:
  - [CNTVCT_EL0](AArch64-cntvct_el0.md).
  - [CNTVCTSS_EL0](AArch64-cntvctss_el0.md).
  - If CNTKCTL_EL1.EL0PCTEN is 0, [CNTFRQ_EL0](AArch64-cntfrq_el0.md).
- In AArch32 state, MRC and MCR accesses to the following registers are trapped and reported using EC syndrome value `0x03`, MRRC and MCRR accesses are trapped and reported using EC syndrome value `0x04`:
  - [CNTVCT](AArch32-cntvct.md) and if CNTKCTL_EL1.EL0PCTEN is 0, [CNTFRQ](AArch32-cntfrq.md).

| EL0VCTEN | Meaning |
| --- | --- |
| 0b0 | EL0 accesses to the frequency register and virtual counter registers are trapped. |
| 0b1 | This control does not cause any instructions to be trapped. |

When the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is {1, 1}, this control does not cause any instructions to be trapped.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### EL0PCTEN, bit [0]

Traps EL0 accesses to the frequency register and physical counter register to EL1, or to EL2 when it is implemented and enabled for the current Security state and [HCR_EL2](AArch64-hcr_el2.md).TGE is 1, as follows:

- In AArch64 state, the following registers are trapped and reported using EC syndrome value `0x18`:
  - [CNTPCT_EL0](AArch64-cntpct_el0.md)
  - [CNTPCTSS_EL0](AArch64-cntpctss_el0.md)
  - If CNTKCTL_EL1.EL0VCTEN is 0, [CNTFRQ_EL0](AArch64-cntfrq_el0.md).
- In AArch32 state, MCR or MRC accesses the following registers are trapped and reported using EC syndrome value `0x03`, MCRR or MRRC accesses are trapped and reported using EC syndrome value `0x04`:
  - [CNTPCT](AArch32-cntpct.md) and if CNTKCTL_EL1.EL0VCTEN is 0, [CNTFRQ](AArch32-cntfrq.md).

| EL0PCTEN | Meaning |
| --- | --- |
| 0b0 | EL0 accesses to the frequency register and physical counter register are trapped. |
| 0b1 | This control does not cause any instructions to be trapped. |

When the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is {1, 1}, this control does not cause any instructions to be trapped.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

When the Effective value of [HCR_EL2](AArch64-hcr_el2.md).E2H is 1, without explicit synchronization, accesses from EL3 using the accessor name CNTKCTL_EL1 or CNTKCTL_EL12 are not guaranteed to be ordered with respect to accesses using the other accessor name.

Accesses to this register use the following encodings in the System register encoding space:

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

#### When FEAT_VHE is implemented

```asm
MRS <Xt>, CNTKCTL_EL12
```

Encoding: `(op0 = 0b11, op1 = 0b101, CRn = 0b1110, CRm = 0b0001, op2 = 0b000)`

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
    if ELIsInHost(EL2) then
        X{64}(t) = CNTKCTL_EL1();
    else
        Undefined();
    end;
elsif PSTATE.EL == EL3 then
    if ELIsInHost(EL2) then
        X{64}(t) = CNTKCTL_EL1();
    else
        Undefined();
    end;
end;
```

#### When FEAT_VHE is implemented

```asm
MSR CNTKCTL_EL12, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b101, CRn = 0b1110, CRm = 0b0001, op2 = 0b000)`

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
    if ELIsInHost(EL2) then
        CNTKCTL_EL1() = X{64}(t);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL3 then
    if ELIsInHost(EL2) then
        CNTKCTL_EL1() = X{64}(t);
    else
        Undefined();
    end;
end;
```
