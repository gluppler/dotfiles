# AMEVCNTR0<n>_EL0, n = 0 - 3 — Activity Monitors Event Counter Registers 0

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-amevcntr0n_el0.html)

Provides access to the architected activity monitor event counters.

### Configuration

AArch64 System register AMEVCNTR0\<n\>_EL0 bits [63:0] are architecturally mapped to AArch32 System register [AMEVCNTR0\<n\>[63:0]](AArch32-amevcntr0n.md).

AArch64 System register AMEVCNTR0\<n\>_EL0 bits [63:0] are architecturally mapped to External register [AMEVCNTR0\<n\>[63:0]](amu.amevcntr0n.md).

This register is present only when FEAT_AMUv1 is implemented. Otherwise, direct accesses to AMEVCNTR0\<n\>_EL0 are **UNDEFINED**.

### Attributes

AMEVCNTR0\<n\>_EL0 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:0]` | ACNT |

#### ACNT, bits [63:0]

Architected activity monitor event counter n.

Value of architected activity monitor event counter n, where n is the number of this register and is a number from 0 to 3.

If all of the following are true, reads of the AMEVCNTR0\<n\>_EL0 registers from EL0 or EL1 return (PCount\<63:0\> - [AMEVCNTVOFF0\<n\>_EL2](AArch64-amevcntvoff0n_el2.md)\<63:0\>), where PCount is the physical count returned when AMEVCNTR0\<n\>_EL0 is read from EL2 or EL3:

- FEAT_AMUv1p1 is implemented.
- [HCR_EL2](AArch64-hcr_el2.md).AMVOFFEN and [SCR_EL3](AArch64-scr_el3.md).AMVOFFEN are 1.
- EL2 is implemented and enabled in the current Security state, and the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}.

If the counter is enabled, writes to this register have **UNPREDICTABLE** results.

The reset behavior of this field is:

- On an AMU reset, this field resets to the expression `0x0000000000000000`.

## Access Instructions

If \<n\> is greater than or equal to the number of architected activity monitor event counters, reads and writes of AMEVCNTR0\<n\>_EL0 are **UNDEFINED**.

> [AMCGCR_EL0](AArch64-amcgcr_el0.md).CG0NC identifies the number of architected activity monitor event counters.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, AMEVCNTR0<n>_EL0 ; Where n = 0-3
```

Encoding: `(op0 = 0b11, op1 = 0b011, CRn = 0b1101, CRm = 0b010:n[3], op2 = n[2:0])`

```asl
let n:integer = UInt(CRm[0] :: op2[2:0]);

if !IsFeatureImplemented(FEAT_AMUv1) then
    Undefined();
elsif n >= 4 then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && CPTR_EL3().TAM == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    if AMUSERENR_EL0().EN == '0' then
        AArch64_SystemAccessTraptoEL1orEL2(0x18);
    elsif EL2Enabled() && CPTR_EL2().TAM == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && EffectivelyAtEL0NotInHost() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HAFGRTR_EL2()[n + 1] == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && CPTR_EL3().TAM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = AMEVCNTR0_EL0(n);
    end;
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && CPTR_EL2().TAM == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HAFGRTR_EL2()[n + 1] == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && CPTR_EL3().TAM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = AMEVCNTR0_EL0(n);
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && CPTR_EL3().TAM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = AMEVCNTR0_EL0(n);
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = AMEVCNTR0_EL0(n);
end;
```

```asm
MSR AMEVCNTR0<n>_EL0, <Xt> ; Where n = 0-3
```

Encoding: `(op0 = 0b11, op1 = 0b011, CRn = 0b1101, CRm = 0b010:n[3], op2 = n[2:0])`

```asl
let n:integer = UInt(CRm[0] :: op2[2:0]);

if !IsFeatureImplemented(FEAT_AMUv1) then
    Undefined();
elsif n >= 4 then
    Undefined();
elsif IsHighestEL(PSTATE.EL) then
    AMEVCNTR0_EL0(n) = X{64}(t);
else
    Undefined();
end;
```
