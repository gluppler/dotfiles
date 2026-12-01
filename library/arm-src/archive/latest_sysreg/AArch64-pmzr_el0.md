# PMZR_EL0 — Performance Monitors Zero with Mask

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-pmzr_el0.html)

Zero the set of counters specified by the mask written to PMZR_EL0.

### Configuration

AArch64 System register PMZR_EL0 bits [63:0] are architecturally mapped to External register [PMZR_EL0[63:0]](pmu.pmzr_el0.md) when FEAT_PMUv3_EXT is implemented and FEAT_PMUv3p9 is implemented.

This register is present only when FEAT_PMUv3p9 is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to PMZR_EL0 are **UNDEFINED**.

### Attributes

PMZR_EL0 is a 64-bit register.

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

Zero [PMICNTR_EL0](pmu.pmicntr_el0.md).

| F0 | Meaning |
| --- | --- |
| 0b0 | Write is ignored. |
| 0b1 | Set [PMICNTR_EL0](pmu.pmicntr_el0.md) to zero. |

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
  - (EL3 is implemented and SCR_EL3.FGTEn2 == '0') or HDFGWTR2_EL2.nPMICNTR_EL0 == '0'.
- Access to this field is **RAZ/WI** if all the following are true:
  - EL0 is the current Exception level.
  - PMUSERENR_EL0.IR == '1'.
- Otherwise, access to this field is **WO/RAZ**.

#### Otherwise

Reserved, **RES0**.

#### C, bit [31]

Zero [PMCCNTR_EL0](AArch64-pmccntr_el0.md).

| C | Meaning |
| --- | --- |
| 0b0 | Write is ignored. |
| 0b1 | Set [PMCCNTR_EL0](AArch64-pmccntr_el0.md) to zero. |

Accessing this field has the following behavior:

- Access to this field is **RAZ/WI** if all the following are true:
  - FEAT_PMUv3p9 is implemented.
  - EL0 is the current Exception level.
  - PMUSERENR_EL0.UEN == '1'.
  - PMUACR_EL1.C == '0'.
- Access to this field is **RAZ/WI** if all the following are true:
  - FEAT_PMUv3p9 is implemented.
  - EL0 is the current Exception level.
  - PMUSERENR_EL0.[UEN,CR] == '11'.
- Otherwise, access to this field is **WO/RAZ**.

#### P<m>, bit [m], for m = 30 to 0

Zero [PMEVCNTR\<m\>_EL0](AArch64-pmevcntrn_el0.md).

| P\<m\> | Meaning |
| --- | --- |
| 0b0 | Write is ignored. |
| 0b1 | Set [PMEVCNTR\<m\>_EL0](AArch64-pmevcntrn_el0.md) to zero. |

Accessing this field has the following behavior:

- When m >= GetNumEventCountersAccessible(), access to this field is **RAZ/WI**.
- Access to this field is **RAZ/WI** if all the following are true:
  - FEAT_PMUv3p9 is implemented.
  - EL0 is the current Exception level.
  - PMUSERENR_EL0.UEN == '1'.
  - PMUACR_EL1.P\<m\> == '0'.
- Access to this field is **RAZ/WI** if all the following are true:
  - FEAT_PMUv3p9 is implemented.
  - EL0 is the current Exception level.
  - PMUSERENR_EL0.[UEN,ER] == '11'.
- Otherwise, access to this field is **WO/RAZ**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MSR PMZR_EL0, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b011, CRn = 0b1001, CRm = 0b1101, op2 = 0b100)`

```asl
if !(IsFeatureImplemented(FEAT_PMUv3p9) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && MDCR_EL3().TPM == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    if PMUSERENR_EL0().EN == '0' && (!IsFeatureImplemented(FEAT_PMUv3p9) || PMUSERENR_EL0().UEN == '0') then
        AArch64_SystemAccessTraptoEL1orEL2(0x18);
    elsif EL2Enabled() && EffectivelyAtEL0NotInHost() && IsFeatureImplemented(FEAT_FGT2) && ((HaveEL(EL3) && SCR_EL3().FGTEn2 == '0') || HDFGWTR2_EL2().nPMZR_EL0 == '0') then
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
        SysRegZeroPMUCounters(X{64}(t));
    end;
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT2) && ((HaveEL(EL3) && SCR_EL3().FGTEn2 == '0') || HDFGWTR2_EL2().nPMZR_EL0 == '0') then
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
        SysRegZeroPMUCounters(X{64}(t));
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && MDCR_EL3().TPM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        SysRegZeroPMUCounters(X{64}(t));
    end;
elsif PSTATE.EL == EL3 then
    SysRegZeroPMUCounters(X{64}(t));
end;
```
