# AMCR_EL0 — Activity Monitors Control Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-amcr_el0.html)

Global control register for the activity monitors implementation. AMCR_EL0 is applicable to both the architected and the auxiliary counter groups.

### Configuration

AArch64 System register AMCR_EL0 bits [31:0] are architecturally mapped to AArch32 System register [AMCR[31:0]](AArch32-amcr.md).

AArch64 System register AMCR_EL0 bits [31:0] are architecturally mapped to External register [AMCR[31:0]](amu.amcr.md) when FEAT_AMU_EXT32 is implemented.

AArch64 System register AMCR_EL0 bits [63:0] are architecturally mapped to External register [AMCR[63:0]](amu.amcr.md) when FEAT_AMU_EXT64 is implemented.

This register is present only when FEAT_AMUv1 is implemented. Otherwise, direct accesses to AMCR_EL0 are **UNDEFINED**.

### Attributes

AMCR_EL0 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:18]` | RES0 |
| `[17]` | CG1RZ |
| `[16:11]` | RES0 |
| `[10]` | HDBG |
| `[9:0]` | RES0 |

#### Bits [63:18]

Reserved, **RES0**.

#### CG1RZ, bit [17] when FEAT_AMUv1p1 is implemented

Counter Group 1 Read Zero.

| CG1RZ | Meaning |
| --- | --- |
| 0b0 | System register reads of [AMEVCNTR1\<n\>_EL0](AArch64-amevcntr1n_el0.md) return the event count at all implemented and enabled Exception levels. |
| 0b1 | If the current Exception level is the highest implemented Exception level, system register reads of [AMEVCNTR1\<n\>_EL0](AArch64-amevcntr1n_el0.md) return the event count. Otherwise, reads of [AMEVCNTR1\<n\>_EL0](AArch64-amevcntr1n_el0.md) return a zero value. |

> Reads from the memory-mapped view are unaffected by this field.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [16:11]

Reserved, **RES0**.

#### HDBG, bit [10]

This bit controls whether activity monitor counting is halted when the PE is halted in Debug state.

| HDBG | Meaning |
| --- | --- |
| 0b0 | Activity monitors do not halt counting when the PE is halted in Debug state. |
| 0b1 | Activity monitors halt counting when the PE is halted in Debug state. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [9:0]

Reserved, **RES0**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, AMCR_EL0
```

Encoding: `(op0 = 0b11, op1 = 0b011, CRn = 0b1101, CRm = 0b0010, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_AMUv1) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && CPTR_EL3().TAM == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    if AMUSERENR_EL0().EN == '0' then
        AArch64_SystemAccessTraptoEL1orEL2(0x18);
    elsif EL2Enabled() && CPTR_EL2().TAM == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && CPTR_EL3().TAM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = AMCR_EL0();
    end;
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && CPTR_EL2().TAM == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && CPTR_EL3().TAM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = AMCR_EL0();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && CPTR_EL3().TAM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = AMCR_EL0();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = AMCR_EL0();
end;
```

```asm
MSR AMCR_EL0, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b011, CRn = 0b1101, CRm = 0b0010, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_AMUv1) then
    Undefined();
elsif IsHighestEL(PSTATE.EL) then
    AMCR_EL0() = X{64}(t);
else
    Undefined();
end;
```
