# PMINTENCLR_EL1 — Performance Monitors Interrupt Enable Clear Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-pmintenclr_el1.html)

Allows software to disable the generation of interrupt requests or, when FEAT_EBEP is implemented, PMU Profiling exceptions on overflows from the following counters:

- The cycle counter [PMCCNTR_EL0](AArch64-pmccntr_el0.md).
- The event counters [PMEVCNTR\<n\>_EL0](AArch64-pmevcntrn_el0.md).
- When FEAT_PMUv3_ICNTR is implemented, the instruction counter [PMICNTR_EL0](AArch64-pmicntr_el0.md).

Reading from this register shows which overflow interrupt requests or PMU Profiling exceptions are enabled.

### Configuration

AArch64 System register PMINTENCLR_EL1 bits [63:0] are architecturally mapped to AArch64 System register [PMINTENSET_EL1[63:0]](AArch64-pmintenset_el1.md).

AArch64 System register PMINTENCLR_EL1 bits [31:0] are architecturally mapped to AArch32 System register [PMINTENCLR[31:0]](AArch32-pmintenclr.md).

AArch64 System register PMINTENCLR_EL1 bits [31:0] are architecturally mapped to AArch32 System register [PMINTENSET[31:0]](AArch32-pmintenset.md).

AArch64 System register PMINTENCLR_EL1 bits [31:0] are architecturally mapped to External register [PMINTENCLR_EL1[31:0]](pmu.pmintenclr_el1.md).

AArch64 System register PMINTENCLR_EL1 bits [31:0] are architecturally mapped to External register [PMINTENSET_EL1[31:0]](pmu.pmintenset_el1.md).

AArch64 System register PMINTENCLR_EL1 bits [63:32] are architecturally mapped to External register [PMINTENCLR_EL1[63:32]](pmu.pmintenclr_el1.md) when FEAT_PMUv3p9 is implemented or FEAT_PMUv3_EXT64 is implemented.

AArch64 System register PMINTENCLR_EL1 bits [63:32] are architecturally mapped to External register [PMINTENSET_EL1[63:32]](pmu.pmintenset_el1.md) when FEAT_PMUv3p9 is implemented or FEAT_PMUv3_EXT64 is implemented.

This register is present only when FEAT_PMUv3 is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to PMINTENCLR_EL1 are **UNDEFINED**.

### Attributes

PMINTENCLR_EL1 is a 64-bit register.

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

Interrupt request or PMU Profiling exception on unsigned overflow of [PMICNTR_EL0](AArch64-pmicntr_el0.md) disable. On writes, allows software to disable the interrupt request or PMU Profiling exception on unsigned overflow of [PMICNTR_EL0](AArch64-pmicntr_el0.md). On reads, returns the interrupt request or PMU Profiling exception on unsigned overflow of [PMICNTR_EL0](AArch64-pmicntr_el0.md) enable status.

| F0 | Meaning |
| --- | --- |
| 0b0 | Interrupt request or PMU Profiling exception on unsigned overflow of [PMICNTR_EL0](AArch64-pmicntr_el0.md) disabled. |
| 0b1 | Interrupt request or PMU Profiling exception on unsigned overflow of [PMICNTR_EL0](AArch64-pmicntr_el0.md) enabled. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Accessing this field has the following behavior:

- Access to this field is **RAZ/WI** if all the following are true:
  - EL3 is implemented.
  - PSTATE.EL != EL3.
  - MDCR_EL3.EnPM2 == '0'.
- Access to this field is **RAZ/WI** if all the following are true:
  - FEAT_FGT2 is implemented.
  - EL2Enabled().
  - EL1 is the current Exception level.
  - (EL3 is implemented and SCR_EL3.FGTEn2 == '0') or (HDFGRTR2_EL2.nPMICFILTR_EL0 == '0' and HDFGWTR2_EL2.nPMICFILTR_EL0 == '0').
- Access to this field is **WO/RAZ** if all the following are true:
  - FEAT_FGT2 is implemented.
  - EL2Enabled().
  - EL1 is the current Exception level.
  - (EL3 is implemented and SCR_EL3.FGTEn2 == '0') or HDFGRTR2_EL2.nPMICFILTR_EL0 == '0'.
- Access to this field is **RO** if all the following are true:
  - FEAT_FGT2 is implemented.
  - EL2Enabled().
  - EL1 is the current Exception level.
  - (EL3 is implemented and SCR_EL3.FGTEn2 == '0') or HDFGWTR2_EL2.nPMICFILTR_EL0 == '0'.
- Otherwise, access to this field is **W1C**.

#### Otherwise

Reserved, **RES0**.

#### C, bit [31]

Interrupt request or PMU Profiling exception on unsigned overflow of [PMCCNTR_EL0](AArch64-pmccntr_el0.md) disable. On writes, allows software to disable the interrupt request or PMU Profiling exception on unsigned overflow of [PMCCNTR_EL0](AArch64-pmccntr_el0.md). On reads, returns the interrupt request or PMU Profiling exception on unsigned overflow of [PMCCNTR_EL0](AArch64-pmccntr_el0.md) enable status.

| C | Meaning |
| --- | --- |
| 0b0 | Interrupt request or PMU Profiling exception on unsigned overflow of [PMCCNTR_EL0](AArch64-pmccntr_el0.md) disabled. |
| 0b1 | Interrupt request or PMU Profiling exception on unsigned overflow of [PMCCNTR_EL0](AArch64-pmccntr_el0.md) enabled. |

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

Access to this field is **W1C**.

#### P<m>, bit [m], for m = 30 to 0

Interrupt request or PMU Profiling exception on unsigned overflow of [PMEVCNTR\<m\>_EL0](AArch64-pmevcntrn_el0.md) disable. On writes, allows software to disable the interrupt request or PMU Profiling exception on unsigned overflow of [PMEVCNTR\<m\>_EL0](AArch64-pmevcntrn_el0.md). On reads, returns the interrupt request or PMU Profiling exception on unsigned overflow of [PMEVCNTR\<m\>_EL0](AArch64-pmevcntrn_el0.md) enable status.

| P\<m\> | Meaning |
| --- | --- |
| 0b0 | Interrupt request or PMU Profiling exception on unsigned overflow of [PMEVCNTR\<m\>_EL0](AArch64-pmevcntrn_el0.md) disabled. |
| 0b1 | Interrupt request or PMU Profiling exception on unsigned overflow of [PMEVCNTR\<m\>_EL0](AArch64-pmevcntrn_el0.md) enabled. |

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- When m >= GetNumEventCountersAccessible(), access to this field is **RAZ/WI**.
- Otherwise, access to this field is **W1C**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, PMINTENCLR_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b1001, CRm = 0b1110, op2 = 0b010)`

```asl
if !(IsFeatureImplemented(FEAT_PMUv3) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().TPM == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGRTR_EL2().PMINTEN == '1' then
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
        X{64}(t) = PMINTENCLR_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && MDCR_EL3().TPM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = PMINTENCLR_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = PMINTENCLR_EL1();
end;
```

```asm
MSR PMINTENCLR_EL1, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b1001, CRm = 0b1110, op2 = 0b010)`

```asl
if !(IsFeatureImplemented(FEAT_PMUv3) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().TPM == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGWTR_EL2().PMINTEN == '1' then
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
        Write_PMINTENCLR_EL1(X{64}(t));
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && MDCR_EL3().TPM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        Write_PMINTENCLR_EL1(X{64}(t));
    end;
elsif PSTATE.EL == EL3 then
    Write_PMINTENCLR_EL1(X{64}(t));
end;
```
