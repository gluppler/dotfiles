# TRCSSCSR<n>, n = 0 - 7 — Trace Single-shot Comparator Control Status Register <n>

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-trcsscsrn.html)

Returns the status of the corresponding Single-shot Comparator Control.

### Configuration

AArch64 System register TRCSSCSR\<n\> bits [31:0] are architecturally mapped to External register [TRCSSCSR\<n\>[31:0]](ext-trcsscsrn.md).

This register is present only when FEAT_ETE is implemented and System register access to the trace unit registers is implemented. Otherwise, direct accesses to TRCSSCSR\<n\> are **UNDEFINED**.

### Attributes

TRCSSCSR\<n\> is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31]` | STATUS |
| `[30]` | PENDING |
| `[29:4]` | RES0 |
| `[3]` | PC |
| `[2]` | DV |
| `[1]` | DA |
| `[0]` | INST |

#### Bits [63:32]

Reserved, **RES0**.

#### STATUS, bit [31]

Single-shot Comparator Control status. Indicates if any of the comparators selected by this Single-shot Comparator control have matched. The selected comparators are defined by [TRCSSCCR\<n\>](AArch64-trcssccrn.md).ARC, [TRCSSCCR\<n\>](AArch64-trcssccrn.md).SAC, and [TRCSSPCICR\<n\>](AArch64-trcsspcicrn.md).PC.

| STATUS | Meaning |
| --- | --- |
| 0b0 | No match has occurred. When the first match occurs, this field takes a value of 1. It remains at 1 until explicitly modified by a write to this register. |
| 0b1 | One or more matches has occurred. If [TRCSSCCR\<n\>](AArch64-trcssccrn.md).RST == 0 then:<br>• There is only one match and no more matches are possible.<br>• Software must reset this field to 0 to re-enable the Single-shot Comparator Control. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

#### PENDING, bit [30]

Single-shot pending status. The Single-shot Comparator Control fired while the resources were in the Paused state.

| PENDING | Meaning |
| --- | --- |
| 0b0 | No match has occurred. |
| 0b1 | One or more matches has occurred. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [29:4]

Reserved, **RES0**.

#### PC, bit [3]

PE Comparator Input support. Indicates if the Single-shot Comparator Control supports PE Comparator Inputs.

| PC | Meaning |
| --- | --- |
| 0b0 | This Single-shot Comparator Control does not support PE Comparator Inputs. Selecting any PE Comparator Inputs using the associated [TRCSSPCICR\<n\>](AArch64-trcsspcicrn.md) results in **CONSTRAINED UNPREDICTABLE** behavior of the Single-shot Comparator Control resource. The Single-shot Comparator Control might match unexpectedly or might not match. |
| 0b1 | This Single-shot Comparator Control supports PE Comparator Inputs. |

Access to this field is **RO**.

#### DV, bit [2]

Data value comparator support. Data value comparisons are not implemented in ETE and are reserved for other trace architectures. Allocated in other trace architectures.

| DV | Meaning |
| --- | --- |
| 0b0 | This Single-shot Comparator Control does not support data value comparisons. |
| 0b1 | This Single-shot Comparator Control supports data value comparisons. |

When FEAT_ETE is implemented, the only permitted value is 0.

Access to this field is **RO**.

#### DA, bit [1]

Data Address Comparator support. Data address comparisons are not implemented in ETE and are reserved for other trace architectures. Allocated in other trace architectures.

| DA | Meaning |
| --- | --- |
| 0b0 | This Single-shot Comparator Control does not support data address comparisons. |
| 0b1 | This Single-shot Comparator Control supports data address comparisons. |

When FEAT_ETE is implemented, the only permitted value is 0.

Access to this field is **RO**.

#### INST, bit [0]

Instruction Address Comparator support. Indicates if the Single-shot Comparator Control supports instruction address comparisons.

| INST | Meaning |
| --- | --- |
| 0b0 | This Single-shot Comparator Control does not support instruction address comparisons. |
| 0b1 | This Single-shot Comparator Control supports instruction address comparisons. |

When FEAT_ETE is implemented, the only permitted value is 1.

Access to this field is **RO**.

## Access Instructions

Must be programmed if [TRCRSCTLR\<a\>](AArch64-trcrsctlrn.md).GROUP == `0b0011` and [TRCRSCTLR\<a\>](AArch64-trcrsctlrn.md).SINGLE_SHOT[n] == 1.

If the trace unit is not in the Idle state it is **CONSTRAINED UNPREDICTABLE** whether writes to this register are ignored.

Reads from this register might return an **UNKNOWN** value if the trace unit is not in either of the Idle or Stable states.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, TRCSSCSR<m> ; Where m = 0-7
```

Encoding: `(op0 = 0b10, op1 = 0b001, CRn = 0b0001, CRm = 0b1:m[2:0], op2 = 0b010)`

```asl
let m:integer = UInt(CRm[2:0]);

if !(IsFeatureImplemented(FEAT_ETE) && IsFeatureImplemented(FEAT_TRC_SR)) then
    Undefined();
elsif m >= NUM_TRACE_SINGLE_SHOT_COMPARATOR_CONTROLS then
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
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGRTR_EL2().TRCSSCSRn == '1' then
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
        X{64}(t) = TRCSSCSR(m);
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
        X{64}(t) = TRCSSCSR(m);
    end;
elsif PSTATE.EL == EL3 then
    if CPTR_EL3().TTA == '1' then
        AArch64_SystemAccessTrap(EL3, 0x18);
    elsif IsFeatureImplemented(FEAT_TRBE_EXT) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
        Halt(DebugHalt_SoftwareAccess);
    else
        X{64}(t) = TRCSSCSR(m);
    end;
end;
```

```asm
MSR TRCSSCSR<m>, <Xt> ; Where m = 0-7
```

Encoding: `(op0 = 0b10, op1 = 0b001, CRn = 0b0001, CRm = 0b1:m[2:0], op2 = 0b010)`

```asl
let m:integer = UInt(CRm[2:0]);

if !(IsFeatureImplemented(FEAT_ETE) && IsFeatureImplemented(FEAT_TRC_SR)) then
    Undefined();
elsif m >= NUM_TRACE_SINGLE_SHOT_COMPARATOR_CONTROLS then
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
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGWTR_EL2().TRCSSCSRn == '1' then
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
        TRCSSCSR(m) = X{64}(t);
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
        TRCSSCSR(m) = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    if CPTR_EL3().TTA == '1' then
        AArch64_SystemAccessTrap(EL3, 0x18);
    elsif IsFeatureImplemented(FEAT_TRBE_EXT) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
        Halt(DebugHalt_SoftwareAccess);
    else
        TRCSSCSR(m) = X{64}(t);
    end;
end;
```
