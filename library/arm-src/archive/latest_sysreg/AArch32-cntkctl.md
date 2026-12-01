# CNTKCTL — Counter-timer Kernel Control register

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-cntkctl.html)

Controls the generation of an event stream from the virtual counter, and access from EL0 modes to the physical counter, virtual counter, EL1 physical timers, and the virtual timer.

### Configuration

AArch32 System register CNTKCTL bits [31:0] are architecturally mapped to AArch64 System register [CNTKCTL_EL1[31:0]](AArch64-cntkctl_el1.md).

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to CNTKCTL are **UNDEFINED**.

### Attributes

CNTKCTL is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:18]` | RES0 |
| `[17]` | EVNTIS |
| `[16:10]` | RES0 |
| `[9]` | PL0PTEN |
| `[8]` | PL0VTEN |
| `[7:4]` | EVNTI |
| `[3]` | EVNTDIR |
| `[2]` | EVNTEN |
| `[1]` | PL0VCTEN |
| `[0]` | PL0PCTEN |

#### Bits [31:18]

Reserved, **RES0**.

#### EVNTIS, bit [17] when FEAT_ECV is implemented

Controls the scale of the generation of the event stream.

| EVNTIS | Meaning |
| --- | --- |
| 0b0 | The CNTKCTL.EVNTI field applies to [CNTVCT](AArch32-cntvct.md)[15:0]. |
| 0b1 | The CNTKCTL.EVNTI field applies to [CNTVCT](AArch32-cntvct.md)[23:8]. |

This control applies regardless of the value of the [CNTHCTL_EL2](AArch64-cnthctl_el2.md).ECV bit.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [16:10]

Reserved, **RES0**.

#### PL0PTEN, bit [9]

Traps PL0 accesses to the physical timer registers to Undefined mode.

| PL0PTEN | Meaning |
| --- | --- |
| 0b0 | PL0 accesses to the [CNTP_CTL](AArch32-cntp_ctl.md), [CNTP_CVAL](AArch32-cntp_cval.md), and [CNTP_TVAL](AArch32-cntp_tval.md) registers are trapped to Undefined mode. |
| 0b1 | This control does not cause any instructions to be trapped. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### PL0VTEN, bit [8]

Traps PL0 accesses to the virtual timer registers to Undefined mode.

| PL0VTEN | Meaning |
| --- | --- |
| 0b0 | PL0 accesses to the [CNTV_CTL](AArch32-cntv_ctl.md), [CNTV_CVAL](AArch32-cntv_cval.md), and [CNTV_TVAL](AArch32-cntv_tval.md) registers are trapped to Undefined mode. |
| 0b1 | This control does not cause any instructions to be trapped. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### EVNTI, bits [7:4]

Selects which bit of [CNTVCT](AArch32-cntvct.md), as seen from EL1, is the trigger for the event stream generated from that counter when that stream is enabled.

If FEAT_ECV is implemented, and CNTKCTL.EVNTIS is 1, this field selects a trigger bit in the range 8 to 23 of [CNTVCT](AArch32-cntvct.md).

Otherwise, this field selects a trigger bit in the range 0 to 15 of [CNTVCT](AArch32-cntvct.md).

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### EVNTDIR, bit [3]

Controls which transition of the [CNTVCT](AArch32-cntvct.md) trigger bit, as seen from EL1 and defined by EVNTI, generates an event when the event stream is enabled.

| EVNTDIR | Meaning |
| --- | --- |
| 0b0 | A 0 to 1 transition of the trigger bit triggers an event. |
| 0b1 | A 1 to 0 transition of the trigger bit triggers an event. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### EVNTEN, bit [2]

Enables the generation of an event stream from [CNTVCT](AArch32-cntvct.md) as seen from EL1.

| EVNTEN | Meaning |
| --- | --- |
| 0b0 | Disables the event stream. |
| 0b1 | Enables the event stream. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### PL0VCTEN, bit [1]

Traps PL0 accesses to the frequency register and virtual counter register to Undefined mode.

| PL0VCTEN | Meaning |
| --- | --- |
| 0b0 | PL0 accesses to the [CNTVCT](AArch32-cntvct.md) are trapped to Undefined mode.<br>PL0 accesses to the [CNTFRQ](AArch32-cntfrq.md) register are trapped to Undefined mode, if [CNTKCTL](AArch32-cntkctl.md).PL0PCTEN is also 0. |
| 0b1 | This control does not cause any instructions to be trapped. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### PL0PCTEN, bit [0]

Traps PL0 accesses to the frequency register and physical counter register to Undefined mode.

| PL0PCTEN | Meaning |
| --- | --- |
| 0b0 | PL0 accesses to the [CNTPCT](AArch32-cntpct.md) are trapped to Undefined mode.<br>PL0 accesses to the [CNTFRQ](AArch32-cntfrq.md) register are trapped to Undefined mode, if [CNTKCTL](AArch32-cntkctl.md).PL0VCTEN is also 0. |
| 0b1 | This control does not cause any instructions to be trapped. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b000, CRn = 0b1110, CRm = 0b0001, opc2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_AA32EL1) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    R(t) = CNTKCTL();
elsif PSTATE.EL == EL2 then
    R(t) = CNTKCTL();
elsif PSTATE.EL == EL3 then
    R(t) = CNTKCTL();
end;
```

```asm
MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b000, CRn = 0b1110, CRm = 0b0001, opc2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_AA32EL1) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    CNTKCTL() = R(t);
elsif PSTATE.EL == EL2 then
    CNTKCTL() = R(t);
elsif PSTATE.EL == EL3 then
    CNTKCTL() = R(t);
end;
```
