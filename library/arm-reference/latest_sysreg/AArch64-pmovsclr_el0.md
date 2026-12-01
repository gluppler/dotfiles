# PMOVSCLR_EL0 — Performance Monitors Overflow Flag Status Clear Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-pmovsclr_el0.html)

Allows software to clear the unsigned overflow flags for the following counters to 0:

- The cycle counter [PMCCNTR_EL0](AArch64-pmccntr_el0.md).
- The event counters [PMEVCNTR\<n\>_EL0](AArch64-pmevcntrn_el0.md).
- When FEAT_PMUv3_ICNTR is implemented, the instruction counter [PMICNTR_EL0](AArch64-pmicntr_el0.md).

Reading from this register shows the current unsigned overflow flag values.

### Configuration

AArch64 System register PMOVSCLR_EL0 bits [63:0] are architecturally mapped to AArch64 System register [PMOVSSET_EL0[63:0]](AArch64-pmovsset_el0.md).

AArch64 System register PMOVSCLR_EL0 bits [63:0] are architecturally mapped to External register [PMOVS[63:0]](pmu.pmovs.md).

AArch64 System register PMOVSCLR_EL0 bits [31:0] are architecturally mapped to AArch32 System register [PMOVSR[31:0]](AArch32-pmovsr.md).

AArch64 System register PMOVSCLR_EL0 bits [31:0] are architecturally mapped to AArch32 System register [PMOVSSET[31:0]](AArch32-pmovsset.md).

AArch64 System register PMOVSCLR_EL0 bits [31:0] are architecturally mapped to External register [PMOVSCLR_EL0[31:0]](pmu.pmovsclr_el0.md).

AArch64 System register PMOVSCLR_EL0 bits [31:0] are architecturally mapped to External register [PMOVSSET_EL0[31:0]](pmu.pmovsset_el0.md).

AArch64 System register PMOVSCLR_EL0 bits [63:32] are architecturally mapped to External register [PMOVSCLR_EL0[63:32]](pmu.pmovsclr_el0.md) when FEAT_PMUv3p9 is implemented or FEAT_PMUv3_EXT64 is implemented.

AArch64 System register PMOVSCLR_EL0 bits [63:32] are architecturally mapped to External register [PMOVSSET_EL0[63:32]](pmu.pmovsset_el0.md) when FEAT_PMUv3p9 is implemented or FEAT_PMUv3_EXT64 is implemented.

This register is present only when FEAT_PMUv3 is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to PMOVSCLR_EL0 are **UNDEFINED**.

### Attributes

PMOVSCLR_EL0 is a 64-bit register.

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

Unsigned overflow flag for [PMICNTR_EL0](AArch64-pmicntr_el0.md) clear. On writes, allows software to clear the unsigned overflow flag for [PMICNTR_EL0](AArch64-pmicntr_el0.md) to 0. On reads, returns the unsigned overflow flag for [PMICNTR_EL0](AArch64-pmicntr_el0.md) overflow status.

| F0 | Meaning |
| --- | --- |
| 0b0 | [PMICNTR_EL0](AArch64-pmicntr_el0.md) has not overflowed. |
| 0b1 | [PMICNTR_EL0](AArch64-pmicntr_el0.md) has overflowed. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Accessing this field has the following behavior:

- Access to this field is **RAZ/WI** if all the following are true:
  - EL3 is implemented.
  - PSTATE.EL != EL3.
  - MDCR_EL3.EnPM2 == '0'.
- Access to this field is **RAZ/WI** if all the following are true:
  - EL0 is the current Exception level.
  - PMUSERENR_EL0.UEN == '0' or PMUACR_EL1.F0 == '0'.
- Access to this field is **RAZ/WI** if all the following are true:
  - FEAT_FGT2 is implemented.
  - EL2Enabled().
  - PSTATE.EL IN {EL1, EL0}.
  - HCR_EL2.[E2H,TGE] != '11'.
  - (EL3 is implemented and SCR_EL3.FGTEn2 == '0') or (HDFGRTR2_EL2.nPMICFILTR_EL0 == '0' and HDFGWTR2_EL2.nPMICFILTR_EL0 == '0').
- Access to this field is **RAZ/WI** if all the following are true:
  - FEAT_FGT2 is implemented.
  - EL2Enabled().
  - EL0 is the current Exception level.
  - HCR_EL2.[E2H,TGE] != '11'.
  - (EL3 is implemented and SCR_EL3.FGTEn2 == '0') or HDFGRTR2_EL2.nPMICFILTR_EL0 == '0'.
  - PMUSERENR_EL0.IR == '1'.
- Access to this field is **WO/RAZ** if all the following are true:
  - FEAT_FGT2 is implemented.
  - EL2Enabled().
  - PSTATE.EL IN {EL1, EL0}.
  - HCR_EL2.[E2H,TGE] != '11'.
  - (EL3 is implemented and SCR_EL3.FGTEn2 == '0') or HDFGRTR2_EL2.nPMICFILTR_EL0 == '0'.
- Access to this field is **RO** if all the following are true:
  - FEAT_FGT2 is implemented.
  - EL2Enabled().
  - PSTATE.EL IN {EL1, EL0}.
  - HCR_EL2.[E2H,TGE] != '11'.
  - (EL3 is implemented and SCR_EL3.FGTEn2 == '0') or HDFGWTR2_EL2.nPMICFILTR_EL0 == '0'.
- Access to this field is **RO** if all the following are true:
  - EL0 is the current Exception level.
  - PMUSERENR_EL0.IR == '1'.
- Otherwise, access to this field is **W1C**.

#### Otherwise

Reserved, **RES0**.

#### C, bit [31]

Unsigned overflow flag for [PMCCNTR_EL0](AArch64-pmccntr_el0.md) clear. On writes, allows software to clear the unsigned overflow flag for [PMCCNTR_EL0](AArch64-pmccntr_el0.md) to 0. On reads, returns the unsigned overflow flag for [PMCCNTR_EL0](AArch64-pmccntr_el0.md) overflow status.

| C | Meaning |
| --- | --- |
| 0b0 | [PMCCNTR_EL0](AArch64-pmccntr_el0.md) has not overflowed. |
| 0b1 | [PMCCNTR_EL0](AArch64-pmccntr_el0.md) has overflowed. |

[PMCR_EL0](AArch64-pmcr_el0.md).LC controls whether an overflow is detected from unsigned overflow of [PMCCNTR_EL0](AArch64-pmccntr_el0.md)[31:0] or unsigned overflow of [PMCCNTR_EL0](AArch64-pmccntr_el0.md)[63:0].

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RAZ/WI** if all the following are true:
  - FEAT_PMUv3p9 is implemented.
  - EL0 is the current Exception level.
  - PMUSERENR_EL0.UEN == '1'.
  - PMUACR_EL1.C == '0'.
- Access to this field is **RO** if all the following are true:
  - FEAT_PMUv3p9 is implemented.
  - EL0 is the current Exception level.
  - PMUSERENR_EL0.[UEN,CR] == '11'.
- Otherwise, access to this field is **W1C**.

#### P<m>, bit [m], for m = 30 to 0

Unsigned overflow flag for [PMEVCNTR\<m\>_EL0](AArch64-pmevcntrn_el0.md) clear. On writes, allows software to clear the unsigned overflow flag for [PMEVCNTR\<m\>_EL0](AArch64-pmevcntrn_el0.md) to 0. On reads, returns the unsigned overflow flag for [PMEVCNTR\<m\>_EL0](AArch64-pmevcntrn_el0.md) overflow status.

| P\<m\> | Meaning |
| --- | --- |
| 0b0 | [PMEVCNTR\<m\>_EL0](AArch64-pmevcntrn_el0.md) has not overflowed. |
| 0b1 | [PMEVCNTR\<m\>_EL0](AArch64-pmevcntrn_el0.md) has overflowed. |

If FEAT_PMUv3p5 is implemented, [MDCR_EL2](AArch64-mdcr_el2.md).HLP and [PMCR_EL0](AArch64-pmcr_el0.md).LP control whether an overflow is detected from unsigned overflow of [PMEVCNTR\<m\>_EL0](AArch64-pmevcntrn_el0.md)[31:0] or unsigned overflow of [PMEVCNTR\<m\>_EL0](AArch64-pmevcntrn_el0.md)[63:0].

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- When m >= GetNumEventCountersAccessible(), access to this field is **RAZ/WI**.
- Access to this field is **RAZ/WI** if all the following are true:
  - FEAT_PMUv3p9 is implemented.
  - EL0 is the current Exception level.
  - PMUSERENR_EL0.UEN == '1'.
  - PMUACR_EL1.P\<m\> == '0'.
- Access to this field is **RO** if all the following are true:
  - FEAT_PMUv3p9 is implemented.
  - EL0 is the current Exception level.
  - PMUSERENR_EL0.[UEN,ER] == '11'.
- Otherwise, access to this field is **W1C**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, PMOVSCLR_EL0
```

Encoding: `(op0 = 0b11, op1 = 0b011, CRn = 0b1001, CRm = 0b1100, op2 = 0b011)`

```asl
if !(IsFeatureImplemented(FEAT_PMUv3) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && MDCR_EL3().TPM == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    if PMUSERENR_EL0().EN == '0' && (!IsFeatureImplemented(FEAT_PMUv3p9) || PMUSERENR_EL0().UEN == '0') then
        AArch64_SystemAccessTraptoEL1orEL2(0x18);
    elsif EL2Enabled() && EffectivelyAtEL0NotInHost() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGRTR_EL2().PMOVS == '1' then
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
        X{64}(t) = PMOVSCLR_EL0();
    end;
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGRTR_EL2().PMOVS == '1' then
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
        X{64}(t) = PMOVSCLR_EL0();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && MDCR_EL3().TPM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = PMOVSCLR_EL0();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = PMOVSCLR_EL0();
end;
```

```asm
MSR PMOVSCLR_EL0, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b011, CRn = 0b1001, CRm = 0b1100, op2 = 0b011)`

```asl
if !(IsFeatureImplemented(FEAT_PMUv3) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && MDCR_EL3().TPM == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    if PMUSERENR_EL0().EN == '0' && (!IsFeatureImplemented(FEAT_PMUv3p9) || PMUSERENR_EL0().UEN == '0') then
        AArch64_SystemAccessTraptoEL1orEL2(0x18);
    elsif EL2Enabled() && EffectivelyAtEL0NotInHost() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGWTR_EL2().PMOVS == '1' then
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
        Write_PMOVSCLR_EL0(X{64}(t));
    end;
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGWTR_EL2().PMOVS == '1' then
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
        Write_PMOVSCLR_EL0(X{64}(t));
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && MDCR_EL3().TPM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        Write_PMOVSCLR_EL0(X{64}(t));
    end;
elsif PSTATE.EL == EL3 then
    Write_PMOVSCLR_EL0(X{64}(t));
end;
```
