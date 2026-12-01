# TRCVICTLR — Trace ViewInst Main Control Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-trcvictlr.html)

Controls instruction trace filtering.

### Configuration

AArch64 System register TRCVICTLR bits [31:0] are architecturally mapped to External register [TRCVICTLR[31:0]](ext-trcvictlr.md).

This register is present only when FEAT_ETE is implemented and System register access to the trace unit registers is implemented. Otherwise, direct accesses to TRCVICTLR are **UNDEFINED**.

### Attributes

TRCVICTLR is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:27]` | RES0 |
| `[26]` | EXLEVEL_RL_EL2 |
| `[25]` | EXLEVEL_RL_EL1 |
| `[24]` | EXLEVEL_RL_EL0 |
| `[23]` | RES0 |
| `[22]` | EXLEVEL_NS_EL2 |
| `[21]` | EXLEVEL_NS_EL1 |
| `[20]` | EXLEVEL_NS_EL0 |
| `[19]` | EXLEVEL_S_EL3 |
| `[18]` | EXLEVEL_S_EL2 |
| `[17]` | EXLEVEL_S_EL1 |
| `[16]` | EXLEVEL_S_EL0 |
| `[15:12]` | RES0 |
| `[11]` | TRCERR |
| `[10]` | TRCRESET |
| `[9]` | SSSTATUS |
| `[8]` | RES0 |
| `[7]` | EVENT_TYPE |
| `[6:5]` | RES0 |
| `[4:0]` | Bits[4:0] |

#### Bits [63:27]

Reserved, **RES0**.

#### EXLEVEL_RL_EL2, bit [26] when FEAT_RME is implemented

Filter instruction trace for EL2 in Realm state.

| EXLEVEL_RL_EL2 | Meaning |
| --- | --- |
| 0b0 | When TRCVICTLR.EXLEVEL_NS_EL2 is 0 the trace unit generates instruction trace for EL2 in Realm state.<br>When TRCVICTLR.EXLEVEL_NS_EL2 is 1 the trace unit does not generate instruction trace for EL2 in Realm state. |
| 0b1 | When TRCVICTLR.EXLEVEL_NS_EL2 is 0 the trace unit does not generate instruction trace for EL2 in Realm state.<br>When TRCVICTLR.EXLEVEL_NS_EL2 is 1 the trace unit generates instruction trace for EL2 in Realm state. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EXLEVEL_RL_EL1, bit [25] when FEAT_RME is implemented

Filter instruction trace for EL1 in Realm state.

| EXLEVEL_RL_EL1 | Meaning |
| --- | --- |
| 0b0 | When TRCVICTLR.EXLEVEL_NS_EL1 is 0 the trace unit generates instruction trace for EL1 in Realm state.<br>When TRCVICTLR.EXLEVEL_NS_EL1 is 1 the trace unit does not generate instruction trace for EL1 in Realm state. |
| 0b1 | When TRCVICTLR.EXLEVEL_NS_EL1 is 0 the trace unit does not generate instruction trace for EL1 in Realm state.<br>When TRCVICTLR.EXLEVEL_NS_EL1 is 1 the trace unit generates instruction trace for EL1 in Realm state. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EXLEVEL_RL_EL0, bit [24] when FEAT_RME is implemented

Filter instruction trace for EL0 in Realm state.

| EXLEVEL_RL_EL0 | Meaning |
| --- | --- |
| 0b0 | When TRCVICTLR.EXLEVEL_NS_EL0 is 0 the trace unit generates instruction trace for EL0 in Realm state.<br>When TRCVICTLR.EXLEVEL_NS_EL0 is 1 the trace unit does not generate instruction trace for EL0 in Realm state. |
| 0b1 | When TRCVICTLR.EXLEVEL_NS_EL0 is 0 the trace unit does not generate instruction trace for EL0 in Realm state.<br>When TRCVICTLR.EXLEVEL_NS_EL0 is 1 the trace unit generates instruction trace for EL0 in Realm state. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bit [23]

Reserved, **RES0**.

#### EXLEVEL_NS_EL2, bit [22] when Non-secure EL2 is implemented

Filter instruction trace for EL2 in Non-secure state.

| EXLEVEL_NS_EL2 | Meaning |
| --- | --- |
| 0b0 | The trace unit generates instruction trace for EL2 in Non-secure state. |
| 0b1 | The trace unit does not generate instruction trace for EL2 in Non-secure state. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EXLEVEL_NS_EL1, bit [21] when Non-secure EL1 is implemented

Filter instruction trace for EL1 in Non-secure state.

| EXLEVEL_NS_EL1 | Meaning |
| --- | --- |
| 0b0 | The trace unit generates instruction trace for EL1 in Non-secure state. |
| 0b1 | The trace unit does not generate instruction trace for EL1 in Non-secure state. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EXLEVEL_NS_EL0, bit [20] when Non-secure EL0 is implemented

Filter instruction trace for EL0 in Non-secure state.

| EXLEVEL_NS_EL0 | Meaning |
| --- | --- |
| 0b0 | The trace unit generates instruction trace for EL0 in Non-secure state. |
| 0b1 | The trace unit does not generate instruction trace for EL0 in Non-secure state. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EXLEVEL_S_EL3, bit [19] when EL3 is implemented

Filter instruction trace for EL3.

| EXLEVEL_S_EL3 | Meaning |
| --- | --- |
| 0b0 | The trace unit generates instruction trace for EL3. |
| 0b1 | The trace unit does not generate instruction trace for EL3. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EXLEVEL_S_EL2, bit [18] when Secure EL2 is implemented

Filter instruction trace for EL2 in Secure state.

| EXLEVEL_S_EL2 | Meaning |
| --- | --- |
| 0b0 | The trace unit generates instruction trace for EL2 in Secure state. |
| 0b1 | The trace unit does not generate instruction trace for EL2 in Secure state. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EXLEVEL_S_EL1, bit [17] when Secure EL1 is implemented

Filter instruction trace for EL1 in Secure state.

| EXLEVEL_S_EL1 | Meaning |
| --- | --- |
| 0b0 | The trace unit generates instruction trace for EL1 in Secure state. |
| 0b1 | The trace unit does not generate instruction trace for EL1 in Secure state. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EXLEVEL_S_EL0, bit [16] when Secure EL0 is implemented

Filter instruction trace for EL0 in Secure state.

| EXLEVEL_S_EL0 | Meaning |
| --- | --- |
| 0b0 | The trace unit generates instruction trace for EL0 in Secure state. |
| 0b1 | The trace unit does not generate instruction trace for EL0 in Secure state. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [15:12]

Reserved, **RES0**.

#### TRCERR, bit [11] when TRCIDR3.TRCERR == '1'

Controls the forced tracing of System Error exceptions.

| TRCERR | Meaning |
| --- | --- |
| 0b0 | Forced tracing of System Error exceptions is disabled. |
| 0b1 | Forced tracing of System Error exceptions is enabled. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TRCRESET, bit [10]

Controls the forced tracing of PE Resets.

| TRCRESET | Meaning |
| --- | --- |
| 0b0 | Forced tracing of PE Resets is disabled. |
| 0b1 | Forced tracing of PE Resets is enabled. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

#### SSSTATUS, bit [9]

ViewInst start/stop function status.

| SSSTATUS | Meaning |
| --- | --- |
| 0b0 | Stopped State.<br>The ViewInst start/stop function is in the stopped state. |
| 0b1 | Started State.<br>The ViewInst start/stop function is in the started state. |

Before software enables the trace unit, it must write to this field to set the initial state of the ViewInst start/stop function. If the ViewInst start/stop function is not used then set this field to 1. Arm recommends that the value of this field is set before each trace session begins.

If the trace unit becomes disabled while a start point or stop point is still speculative, then the value of TRCVICTLR.SSSTATUS is **UNKNOWN** and might represent the result of a speculative start point or stop point.

If software which is running on the PE being traced disables the trace unit, either by clearing [TRCPRGCTLR](AArch64-trcprgctlr.md).EN or locking the OS Lock, Arm recommends that a DSB and an ISB instruction are executed before disabling the trace unit to prevent any start points or stop points being speculative at the point of disabling the trace unit. This procedure assumes that all start points or stop points occur before the barrier instructions are executed. The procedure does not guarantee that there are no speculative start points or stop points when disabling, although it helps minimize the probability.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is ****RES1**** if all the following are true:
  - TRCIDR4.NUMACPAIRS == '0000'.
  - TRCIDR4.NUMPC == '0000'.
- Otherwise, access to this field is **RW**.

#### Bit [8]

Reserved, **RES0**.

#### EVENT_TYPE, bit [7] when TRCIDR4.NUMRSPAIR != '0000'

Chooses the type of Resource Selector.

| EVENT_TYPE | Meaning |
| --- | --- |
| 0b0 | A single Resource Selector.<br>TRCVICTLR.EVENT.SEL[4:0] selects the single Resource Selector, from 0-31, used to activate the resource event. |
| 0b1 | A Boolean-combined pair of Resource Selectors.<br>TRCVICTLR.EVENT.SEL[3:0] selects the Resource Selector pair, from 0-15, that has a Boolean function that is applied to it whose output is used to activate the resource event. TRCVICTLR.EVENT.SEL[4] is **RES0**. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [6:5]

Reserved, **RES0**.

#### Bits[4:0] when TRCIDR4.NUMRSPAIR != '0000'

##### EVENT_SEL, bits [4:0] of bits [4:0]

Defines the selected Resource Selector or pair of Resource Selectors. TRCVICTLR.EVENT.TYPE controls whether TRCVICTLR.EVENT.SEL is the index of a single Resource Selector, or the index of a pair of Resource Selectors.

If an unimplemented Resource Selector is selected using this field, the behavior of the resource event is **UNPREDICTABLE**, and the resource event might fire or might not fire when the resources are not in the Paused state.

If an unimplemented Resource Selector is selected using this field, the value returned on a direct read of this field is **UNKNOWN**.

Selecting Resource Selector pair 0 using this field is **UNPREDICTABLE**, and the resource event might fire or might not fire when the resources are not in the Paused state.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

#### when TRCIDR4.NUMRSPAIR == '0000'

##### Reserved, bits [4:0] of bits [4:0]

This field is reserved:

- Bits [4:1] are **RES0**.
- Bit [0] is **RES1**.

#### Otherwise

Reserved, **RES0**.

## Access Instructions

Must be programmed.

Reads from this register might return an **UNKNOWN** value if the trace unit is not in either of the Idle or Stable states.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, TRCVICTLR
```

Encoding: `(op0 = 0b10, op1 = 0b001, CRn = 0b0000, CRm = 0b0000, op2 = 0b010)`

```asl
if !(IsFeatureImplemented(FEAT_ETE) && IsFeatureImplemented(FEAT_TRC_SR)) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && CPTR_EL3().TTA == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if CPACR_EL1().TTA == '1' then
        AArch64_SystemAccessTrap(EL1, 0x18);
    elsif EL2Enabled() && !ELIsInHost(EL2) && CPTR_EL2().E2H0.TTA == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif ELIsInHost(EL2) && CPTR_EL2().E2H1.TTA == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGRTR_EL2().TRCVICTLR == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && CPTR_EL3().TTA == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif IsFeatureImplemented(FEAT_TRBE_EXT) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
        Halt(DebugHalt_SoftwareAccess);
    else
        X{64}(t) = TRCVICTLR();
    end;
elsif PSTATE.EL == EL2 then
    if !ELIsInHost(EL2) && CPTR_EL2().E2H0.TTA == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif ELIsInHost(EL2) && CPTR_EL2().E2H1.TTA == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && CPTR_EL3().TTA == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif IsFeatureImplemented(FEAT_TRBE_EXT) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
        Halt(DebugHalt_SoftwareAccess);
    else
        X{64}(t) = TRCVICTLR();
    end;
elsif PSTATE.EL == EL3 then
    if CPTR_EL3().TTA == '1' then
        AArch64_SystemAccessTrap(EL3, 0x18);
    elsif IsFeatureImplemented(FEAT_TRBE_EXT) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
        Halt(DebugHalt_SoftwareAccess);
    else
        X{64}(t) = TRCVICTLR();
    end;
end;
```

```asm
MSR TRCVICTLR, <Xt>
```

Encoding: `(op0 = 0b10, op1 = 0b001, CRn = 0b0000, CRm = 0b0000, op2 = 0b010)`

```asl
if !(IsFeatureImplemented(FEAT_ETE) && IsFeatureImplemented(FEAT_TRC_SR)) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && CPTR_EL3().TTA == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if CPACR_EL1().TTA == '1' then
        AArch64_SystemAccessTrap(EL1, 0x18);
    elsif EL2Enabled() && !ELIsInHost(EL2) && CPTR_EL2().E2H0.TTA == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif ELIsInHost(EL2) && CPTR_EL2().E2H1.TTA == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGWTR_EL2().TRCVICTLR == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && CPTR_EL3().TTA == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif IsFeatureImplemented(FEAT_TRBE_EXT) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
        Halt(DebugHalt_SoftwareAccess);
    else
        TRCVICTLR() = X{64}(t);
    end;
elsif PSTATE.EL == EL2 then
    if !ELIsInHost(EL2) && CPTR_EL2().E2H0.TTA == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif ELIsInHost(EL2) && CPTR_EL2().E2H1.TTA == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && CPTR_EL3().TTA == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif IsFeatureImplemented(FEAT_TRBE_EXT) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
        Halt(DebugHalt_SoftwareAccess);
    else
        TRCVICTLR() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    if CPTR_EL3().TTA == '1' then
        AArch64_SystemAccessTrap(EL3, 0x18);
    elsif IsFeatureImplemented(FEAT_TRBE_EXT) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
        Halt(DebugHalt_SoftwareAccess);
    else
        TRCVICTLR() = X{64}(t);
    end;
end;
```
