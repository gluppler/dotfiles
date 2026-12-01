# CNTHCTL — Counter-timer Hyp Control register

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-cnthctl.html)

Controls the generation of an event stream from the physical counter, and access from Non-secure EL1 modes to the physical counter and the Non-secure EL1 physical timer.

### Configuration

AArch32 System register CNTHCTL bits [31:0] are architecturally mapped to AArch64 System register [CNTHCTL_EL2[31:0]](AArch64-cnthctl_el2.md).

This register is present only when FEAT_AA32EL2 is implemented. Otherwise, direct accesses to CNTHCTL are **UNDEFINED**.

If EL2 is not implemented, this register is **RES0** from EL3.

### Attributes

CNTHCTL is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:18]` | RES0 |
| `[17]` | EVNTIS |
| `[16:8]` | RES0 |
| `[7:4]` | EVNTI |
| `[3]` | EVNTDIR |
| `[2]` | EVNTEN |
| `[1]` | PL1PCEN |
| `[0]` | PL1PCTEN |

#### Bits [31:18]

Reserved, **RES0**.

#### EVNTIS, bit [17] when FEAT_ECV is implemented

Controls the scale of the generation of the event stream.

| EVNTIS | Meaning |
| --- | --- |
| 0b0 | The CNTHCTL.EVNTI field applies to [CNTPCT](AArch32-cntpct.md)[15:0]. |
| 0b1 | The CNTHCTL.EVNTI field applies to [CNTPCT](AArch32-cntpct.md)[23:8]. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [16:8]

Reserved, **RES0**.

#### EVNTI, bits [7:4]

Selects which bit of [CNTPCT](AArch32-cntpct.md), as seen from EL2, is the trigger for the event stream generated from that counter when that stream is enabled.

If FEAT_ECV is implemented, and CNTHCTL.EVNTIS is 1, this field selects a trigger bit in the range 8 to 23 of [CNTPCT](AArch32-cntpct.md).

Otherwise, this field selects a trigger bit in the range 0 to 15 of [CNTPCT](AArch32-cntpct.md).

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### EVNTDIR, bit [3]

Controls which transition of the [CNTPCT](AArch32-cntpct.md) trigger bit, as seen from EL2 and defined by EVNTI, generates an event when the event stream is enabled.

| EVNTDIR | Meaning |
| --- | --- |
| 0b0 | A 0 to 1 transition of the trigger bit triggers an event. |
| 0b1 | A 1 to 0 transition of the trigger bit triggers an event. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### EVNTEN, bit [2]

Enables the generation of an event stream from [CNTPCT](AArch32-cntpct.md) as seen from EL2.

| EVNTEN | Meaning |
| --- | --- |
| 0b0 | Disables the event stream. |
| 0b1 | Enables the event stream. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### PL1PCEN, bit [1]

Traps Non-secure EL0 and EL1 MRC or MCR accesses, reported using EC syndrome value `0x03`, and MRRC or MCRR accesses, reported using EC syndrome value `0x04`, to the physical timer registers to Hyp mode.

| PL1PCEN | Meaning |
| --- | --- |
| 0b0 | Non-secure EL0 and EL1 accesses to the [CNTP_CTL](AArch32-cntp_ctl.md), [CNTP_CVAL](AArch32-cntp_cval.md), and [CNTP_TVAL](AArch32-cntp_tval.md) are trapped to Hyp mode, unless trapped by [CNTKCTL](AArch32-cntkctl.md).PL0PTEN. |
| 0b1 | This control does not cause any instructions to be trapped. |

If EL3 is implemented and EL2 is not implemented, behavior is as if this bit is 1 other than for the purpose of a direct read.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### PL1PCTEN, bit [0]

Traps Non-secure EL0 and EL1 MRRC or MCRR accesses, reported using EC syndrome value `0x04`, to the physical counter register to Hyp mode.

| PL1PCTEN | Meaning |
| --- | --- |
| 0b0 | Non-secure EL0 and EL1 accesses to the [CNTPCT](AArch32-cntpct.md) are trapped to Hyp mode, unless it is trapped by [CNTKCTL](AArch32-cntkctl.md).PL0PCTEN. |
| 0b1 | This control does not cause any instructions to be trapped. |

If EL3 is implemented and EL2 is not implemented, behavior is as if this bit is 1 other than for the purpose of a direct read.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b100, CRn = 0b1110, CRm = 0b0001, opc2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_AA32EL2) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    R(t) = CNTHCTL();
elsif PSTATE.EL == EL3 then
    if SCR().NS == '0' then
        Undefined();
    else
        R(t) = CNTHCTL();
    end;
end;
```

```asm
MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b100, CRn = 0b1110, CRm = 0b0001, opc2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_AA32EL2) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    CNTHCTL() = R(t);
elsif PSTATE.EL == EL3 then
    if SCR().NS == '0' then
        Undefined();
    else
        CNTHCTL() = R(t);
    end;
end;
```
