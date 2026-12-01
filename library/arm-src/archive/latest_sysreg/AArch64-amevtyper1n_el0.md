# AMEVTYPER1<n>_EL0, n = 0 - 15 — Activity Monitors Event Type Registers 1

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-amevtyper1n_el0.html)

Provides information on the events that an auxiliary activity monitor event counter [AMEVCNTR1\<n\>_EL0](AArch64-amevcntr1n_el0.md) counts.

### Configuration

AArch64 System register AMEVTYPER1\<n\>_EL0 bits [31:0] are architecturally mapped to AArch32 System register [AMEVTYPER1\<n\>[31:0]](AArch32-amevtyper1n.md).

AArch64 System register AMEVTYPER1\<n\>_EL0 bits [31:0] are architecturally mapped to External register [AMEVTYPER1\<n\>[31:0]](amu.amevtyper1n.md).

This register is present only when FEAT_AMUv1 is implemented and auxiliary activity monitor event counter \<n\> is implemented. Otherwise, direct accesses to AMEVTYPER1\<n\>_EL0 are **UNDEFINED**.

### Attributes

AMEVTYPER1\<n\>_EL0 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:16]` | RES0 |
| `[15:0]` | evtCount |

#### Bits [63:16]

Reserved, **RES0**.

#### evtCount, bits [15:0]

Event to count. The event number of the event that is counted by the auxiliary activity monitor event counter [AMEVCNTR1\<n\>_EL0](AArch64-amevcntr1n_el0.md).

It is **IMPLEMENTATION DEFINED** what values are supported by each counter.

If software writes a value to this field which is not supported by the corresponding counter [AMEVCNTR1\<n\>_EL0](AArch64-amevcntr1n_el0.md), then:

- It is **UNPREDICTABLE** which event will be counted.
- The value read back is **UNKNOWN**.

The event counted by [AMEVCNTR1\<n\>_EL0](AArch64-amevcntr1n_el0.md) might be fixed at implementation. In this case, the field is read-only and writes are **UNDEFINED**.

If the corresponding counter [AMEVCNTR1\<n\>_EL0](AArch64-amevcntr1n_el0.md) is enabled, writes to this register have **UNPREDICTABLE** results.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

If \<n\> is greater than or equal to [AMCGCR_EL0](AArch64-amcgcr_el0.md).CG1NC or FEAT_AMUv1p1 is implemented and auxiliary counter \<n\> is not implemented, then reads and writes of AMEVTYPER1\<n\>_EL0 are **UNDEFINED**.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, AMEVTYPER1<n>_EL0 ; Where n = 0-15
```

Encoding: `(op0 = 0b11, op1 = 0b011, CRn = 0b1101, CRm = 0b111:n[3], op2 = n[2:0])`

```asl
let n:integer = UInt(CRm[0] :: op2[2:0]);

if !(IsFeatureImplemented(FEAT_AMUv1) && IsG1ActivityMonitorImplemented(n)) then
    Undefined();
elsif n >= NUM_AMU_CG1_MONITORS then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && CPTR_EL3().TAM == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    if AMUSERENR_EL0().EN == '0' then
        AArch64_SystemAccessTraptoEL1orEL2(0x18);
    elsif EL2Enabled() && CPTR_EL2().TAM == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && EffectivelyAtEL0NotInHost() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HAFGRTR_EL2()[(2 * n) + 19] == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && CPTR_EL3().TAM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = AMEVTYPER1_EL0(n);
    end;
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && CPTR_EL2().TAM == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HAFGRTR_EL2()[(2 * n) + 19] == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && CPTR_EL3().TAM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = AMEVTYPER1_EL0(n);
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && CPTR_EL3().TAM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = AMEVTYPER1_EL0(n);
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = AMEVTYPER1_EL0(n);
end;
```

```asm
MSR AMEVTYPER1<n>_EL0, <Xt> ; Where n = 0-15
```

Encoding: `(op0 = 0b11, op1 = 0b011, CRn = 0b1101, CRm = 0b111:n[3], op2 = n[2:0])`

```asl
let n:integer = UInt(CRm[0] :: op2[2:0]);

if !(IsFeatureImplemented(FEAT_AMUv1) && IsG1ActivityMonitorImplemented(n)) then
    Undefined();
elsif n >= NUM_AMU_CG1_MONITORS then
    Undefined();
elsif IsHighestEL(PSTATE.EL) && !ImpDefBool("AMEVCNTR1_EL0()[n] is fixed") then
    AMEVTYPER1_EL0(n) = X{64}(t);
else
    Undefined();
end;
```
