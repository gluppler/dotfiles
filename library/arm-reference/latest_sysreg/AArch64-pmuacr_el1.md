# PMUACR_EL1 — Performance Monitors User Access Control Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-pmuacr_el1.html)

Enables or disables EL0 access to specific Performance Monitors.

### Configuration

This register is present only when FEAT_PMUv3p9 is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to PMUACR_EL1 are **UNDEFINED**.

### Attributes

PMUACR_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:33]` | RES0 |
| `[32]` | F0 |
| `[31]` | C |
| `[30]` | P30 |
| `[29]` | P29 |
| `[28]` | P28 |
| `[27]` | P27 |
| `[26]` | P26 |
| `[25]` | P25 |
| `[24]` | P24 |
| `[23]` | P23 |
| `[22]` | P22 |
| `[21]` | P21 |
| `[20]` | P20 |
| `[19]` | P19 |
| `[18]` | P18 |
| `[17]` | P17 |
| `[16]` | P16 |
| `[15]` | P15 |
| `[14]` | P14 |
| `[13]` | P13 |
| `[12]` | P12 |
| `[11]` | P11 |
| `[10]` | P10 |
| `[9]` | P9 |
| `[8]` | P8 |
| `[7]` | P7 |
| `[6]` | P6 |
| `[5]` | P5 |
| `[4]` | P4 |
| `[3]` | P3 |
| `[2]` | P2 |
| `[1]` | P1 |
| `[0]` | P0 |

#### Bits [63:33]

Reserved, **RES0**.

#### F0, bit [32] when FEAT_PMUv3_ICNTR is implemented

EL0 accesses to [PMICNTR_EL0](AArch64-pmicntr_el0.md) enable. With [PMUSERENR_EL0](AArch64-pmuserenr_el0.md).UEN and [PMUSERENR_EL0](AArch64-pmuserenr_el0.md).IR, controls EL0 accesses to [PMICNTR_EL0](AArch64-pmicntr_el0.md).

| F0 | Meaning |
| --- | --- |
| 0b0 | If the Effective value of [PMUSERENR_EL0](AArch64-pmuserenr_el0.md).UEN is 1, then EL0 accesses to [PMICNTR_EL0](AArch64-pmicntr_el0.md) and associated controls are RAZ/WI, and permitted EL0 writes to [PMZR_EL0](AArch64-pmzr_el0.md).F0 are ignored. |
| 0b1 | If the Effective value of [PMUSERENR_EL0](AArch64-pmuserenr_el0.md).UEN is 1, then EL0 accesses to [PMICNTR_EL0](AArch64-pmicntr_el0.md) and associated controls are either read-only or read/write, depending on the value of [PMUSERENR_EL0](AArch64-pmuserenr_el0.md).IR. |

The controls associated with [PMICNTR_EL0](AArch64-pmicntr_el0.md) that are accessible at EL0 are [PMCNTENSET_EL0](AArch64-pmcntenset_el0.md).F0, [PMCNTENCLR_EL0](AArch64-pmcntenclr_el0.md).F0, [PMOVSSET_EL0](AArch64-pmovsset_el0.md).F0, and [PMOVSCLR_EL0](AArch64-pmovsclr_el0.md).F0.

This field is ignored by the PE when any of the following are true:

- EL1 is using AArch32.
- [PMUSERENR_EL0](AArch64-pmuserenr_el0.md).UEN is 0.
- The access generates an exception.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### C, bit [31]

EL0 accesses to [PMCCNTR_EL0](AArch64-pmccntr_el0.md) enable. With [PMUSERENR_EL0](AArch64-pmuserenr_el0.md).EN, [PMUSERENR_EL0](AArch64-pmuserenr_el0.md).UEN, and [PMUSERENR_EL0](AArch64-pmuserenr_el0.md).CR, controls EL0 accesses to [PMCCNTR_EL0](AArch64-pmccntr_el0.md).

| C | Meaning |
| --- | --- |
| 0b0 | If the Effective value of [PMUSERENR_EL0](AArch64-pmuserenr_el0.md).UEN is 1, then EL0 accesses to [PMCCNTR_EL0](AArch64-pmccntr_el0.md) and associated controls are RAZ/WI, and permitted EL0 writes to [PMZR_EL0](AArch64-pmzr_el0.md).C are ignored. |
| 0b1 | If the Effective value of [PMUSERENR_EL0](AArch64-pmuserenr_el0.md).UEN is 1, then EL0 accesses to [PMCCNTR_EL0](AArch64-pmccntr_el0.md) and associated controls are either read-only or read/write, depending on the value of [PMUSERENR_EL0](AArch64-pmuserenr_el0.md).CR. |

The controls associated with [PMCCNTR_EL0](AArch64-pmccntr_el0.md) that are accessible at EL0 are [PMCNTENSET_EL0](AArch64-pmcntenset_el0.md).C, [PMCNTENCLR_EL0](AArch64-pmcntenclr_el0.md).C, [PMOVSSET_EL0](AArch64-pmovsset_el0.md).C, and [PMOVSCLR_EL0](AArch64-pmovsclr_el0.md).C.

This field is ignored by the PE when any of the following are true:

- EL1 is using AArch32.
- [PMUSERENR_EL0](AArch64-pmuserenr_el0.md).UEN is 0.
- The access generates an exception.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### P<m>, bit [m], for m = 30 to 0

EL0 accesses to [PMEVCNTR\<m\>_EL0](AArch64-pmevcntrn_el0.md) enable. With [PMUSERENR_EL0](AArch64-pmuserenr_el0.md).EN, [PMUSERENR_EL0](AArch64-pmuserenr_el0.md).UEN, and [PMUSERENR_EL0](AArch64-pmuserenr_el0.md).ER, controls EL0 accesses to [PMEVCNTR\<m\>_EL0](AArch64-pmevcntrn_el0.md).

| P\<m\> | Meaning |
| --- | --- |
| 0b0 | If the Effective value of [PMUSERENR_EL0](AArch64-pmuserenr_el0.md).UEN is 1, then EL0 accesses to [PMEVCNTR\<m\>_EL0](AArch64-pmevcntrn_el0.md) and associated controls are RAZ/WI, and permitted EL0 writes to [PMZR_EL0](AArch64-pmzr_el0.md).P\<m\> are ignored. |
| 0b1 | If the Effective value of [PMUSERENR_EL0](AArch64-pmuserenr_el0.md).UEN is 1, then EL0 accesses to [PMEVCNTR\<m\>_EL0](AArch64-pmevcntrn_el0.md) and associated controls are either read-only or read/write, depending on the value of [PMUSERENR_EL0](AArch64-pmuserenr_el0.md).ER. |

The controls associated with [PMEVCNTR\<m\>_EL0](AArch64-pmevcntrn_el0.md) that are accessible at EL0 are [PMCNTENSET_EL0](AArch64-pmcntenset_el0.md).P\<m\>, [PMCNTENCLR_EL0](AArch64-pmcntenclr_el0.md).P\<m\>, [PMOVSSET_EL0](AArch64-pmovsset_el0.md).P\<m\>, and [PMOVSCLR_EL0](AArch64-pmovsclr_el0.md).P\<m\>.

This field is ignored by the PE when any of the following are true:

- EL1 is using AArch32.
- [PMUSERENR_EL0](AArch64-pmuserenr_el0.md).UEN is 0.
- The access generates an exception.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- When m >= GetNumEventCountersAccessible(), access to this field is **RAZ/WI**.
- Otherwise, access to this field is **RW**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, PMUACR_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b1001, CRm = 0b1110, op2 = 0b100)`

```asl
if !(IsFeatureImplemented(FEAT_PMUv3p9) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().EnPM2 == '0' then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().TPM == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT2) && ((HaveEL(EL3) && SCR_EL3().FGTEn2 == '0') || HDFGRTR2_EL2().nPMUACR_EL1 == '0') then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && MDCR_EL2().TPM == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && MDCR_EL3().EnPM2 == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif HaveEL(EL3) && MDCR_EL3().TPM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = PMUACR_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && MDCR_EL3().EnPM2 == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif HaveEL(EL3) && MDCR_EL3().TPM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = PMUACR_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = PMUACR_EL1();
end;
```

```asm
MSR PMUACR_EL1, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b1001, CRm = 0b1110, op2 = 0b100)`

```asl
if !(IsFeatureImplemented(FEAT_PMUv3p9) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().EnPM2 == '0' then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().TPM == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT2) && ((HaveEL(EL3) && SCR_EL3().FGTEn2 == '0') || HDFGWTR2_EL2().nPMUACR_EL1 == '0') then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && MDCR_EL2().TPM == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && MDCR_EL3().EnPM2 == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif HaveEL(EL3) && MDCR_EL3().TPM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        PMUACR_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && MDCR_EL3().EnPM2 == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif HaveEL(EL3) && MDCR_EL3().TPM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        PMUACR_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    PMUACR_EL1() = X{64}(t);
end;
```
