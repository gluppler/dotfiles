# PMINTENCLR — Performance Monitors Interrupt Enable Clear register

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-pmintenclr.html)

Allows software to disable the generation of interrupt requests on overflows from the following counters:

- The cycle counter [PMCCNTR](AArch32-pmccntr.md).
- The event counters [PMEVCNTR\<n\>](AArch32-pmevcntrn.md).

Reading from this register shows which overflow interrupt requests are enabled.

### Configuration

AArch32 System register PMINTENCLR bits [31:0] are architecturally mapped to AArch32 System register [PMINTENSET[31:0]](AArch32-pmintenset.md).

AArch32 System register PMINTENCLR bits [31:0] are architecturally mapped to AArch64 System register [PMINTENCLR_EL1[31:0]](AArch64-pmintenclr_el1.md).

AArch32 System register PMINTENCLR bits [31:0] are architecturally mapped to AArch64 System register [PMINTENSET_EL1[31:0]](AArch64-pmintenset_el1.md).

AArch32 System register PMINTENCLR bits [31:0] are architecturally mapped to External register [PMINTENCLR_EL1[31:0]](pmu.pmintenclr_el1.md).

AArch32 System register PMINTENCLR bits [31:0] are architecturally mapped to External register [PMINTENSET_EL1[31:0]](pmu.pmintenset_el1.md).

This register is present only when FEAT_AA32EL1 is implemented and FEAT_PMUv3 is implemented. Otherwise, direct accesses to PMINTENCLR are **UNDEFINED**.

### Attributes

PMINTENCLR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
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

#### C, bit [31]

Interrupt request or PMU Profiling exception on unsigned overflow of [PMCCNTR](AArch32-pmccntr.md) disable. On writes, allows software to disable the interrupt request or PMU Profiling exception on unsigned overflow of [PMCCNTR](AArch32-pmccntr.md). On reads, returns the interrupt request or PMU Profiling exception on unsigned overflow of [PMCCNTR](AArch32-pmccntr.md) enable status.

| C | Meaning |
| --- | --- |
| 0b0 | Interrupt request or PMU Profiling exception on unsigned overflow of [PMCCNTR](AArch32-pmccntr.md) disabled. |
| 0b1 | Interrupt request or PMU Profiling exception on unsigned overflow of [PMCCNTR](AArch32-pmccntr.md) enabled. |

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

Access to this field is **W1C**.

#### P<m>, bit [m], for m = 30 to 0

Interrupt request or PMU Profiling exception on unsigned overflow of [PMEVCNTR\<m\>](AArch32-pmevcntrn.md) disable. On writes, allows software to disable the interrupt request or PMU Profiling exception on unsigned overflow of [PMEVCNTR\<m\>](AArch32-pmevcntrn.md). On reads, returns the interrupt request or PMU Profiling exception on unsigned overflow of [PMEVCNTR\<m\>](AArch32-pmevcntrn.md) enable status.

| P\<m\> | Meaning |
| --- | --- |
| 0b0 | Interrupt request or PMU Profiling exception on unsigned overflow of [PMEVCNTR\<m\>](AArch32-pmevcntrn.md) disabled. |
| 0b1 | Interrupt request or PMU Profiling exception on unsigned overflow of [PMEVCNTR\<m\>](AArch32-pmevcntrn.md) enabled. |

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- When m >= GetNumEventCountersAccessible(), access to this field is **RAZ/WI**.
- Otherwise, access to this field is **W1C**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b000, CRn = 0b1001, CRm = 0b1110, opc2 = 0b010)`

```asl
if !(IsFeatureImplemented(FEAT_AA32EL1) && IsFeatureImplemented(FEAT_PMUv3)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL IN {EL1, EL2} && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TPM == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T9 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T9 == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && MDCR_EL2().TPM == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HDCR().TPM == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TPM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_AArch32SystemAccessTrap(EL3, 0x03);
        end;
    else
        R(t) = PMINTENCLR();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TPM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_AArch32SystemAccessTrap(EL3, 0x03);
        end;
    else
        R(t) = PMINTENCLR();
    end;
elsif PSTATE.EL == EL3 then
    R(t) = PMINTENCLR();
end;
```

```asm
MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b000, CRn = 0b1001, CRm = 0b1110, opc2 = 0b010)`

```asl
if !(IsFeatureImplemented(FEAT_AA32EL1) && IsFeatureImplemented(FEAT_PMUv3)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL IN {EL1, EL2} && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TPM == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T9 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T9 == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && MDCR_EL2().TPM == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HDCR().TPM == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TPM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_AArch32SystemAccessTrap(EL3, 0x03);
        end;
    else
        Write_PMINTENCLR(R(t));
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TPM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_AArch32SystemAccessTrap(EL3, 0x03);
        end;
    else
        Write_PMINTENCLR(R(t));
    end;
elsif PSTATE.EL == EL3 then
    Write_PMINTENCLR(R(t));
end;
```
