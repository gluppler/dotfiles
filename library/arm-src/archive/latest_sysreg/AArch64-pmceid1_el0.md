# PMCEID1_EL0 — Performance Monitors Common Event Identification Register 1

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-pmceid1_el0.html)

Defines which Common architectural events and Common microarchitectural events are implemented, or counted, using PMU events in the ranges `0x0020` to `0x003F` and `0x4020` to `0x403F`.

For more information about the Common events and the use of the PMCEID\<n\>_EL0 registers see 'The PMU event number space and common events'.

### Configuration

AArch64 System register PMCEID1_EL0 bits [31:0] are architecturally mapped to AArch32 System register [PMCEID1[31:0]](AArch32-pmceid1.md).

AArch64 System register PMCEID1_EL0 bits [63:32] are architecturally mapped to AArch32 System register [PMCEID3[31:0]](AArch32-pmceid3.md).

AArch64 System register PMCEID1_EL0 bits [31:0] are architecturally mapped to External register [PMCEID1[31:0]](pmu.pmceid1.md).

AArch64 System register PMCEID1_EL0 bits [63:32] are architecturally mapped to External register [PMCEID3[31:0]](pmu.pmceid3.md).

This register is present only when FEAT_PMUv3 is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to PMCEID1_EL0 are **UNDEFINED**.

### Attributes

PMCEID1_EL0 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63]` | IDhi31 |
| `[62]` | IDhi30 |
| `[61]` | IDhi29 |
| `[60]` | IDhi28 |
| `[59]` | IDhi27 |
| `[58]` | IDhi26 |
| `[57]` | IDhi25 |
| `[56]` | IDhi24 |
| `[55]` | IDhi23 |
| `[54]` | IDhi22 |
| `[53]` | IDhi21 |
| `[52]` | IDhi20 |
| `[51]` | IDhi19 |
| `[50]` | IDhi18 |
| `[49]` | IDhi17 |
| `[48]` | IDhi16 |
| `[47]` | IDhi15 |
| `[46]` | IDhi14 |
| `[45]` | IDhi13 |
| `[44]` | IDhi12 |
| `[43]` | IDhi11 |
| `[42]` | IDhi10 |
| `[41]` | IDhi9 |
| `[40]` | IDhi8 |
| `[39]` | IDhi7 |
| `[38]` | IDhi6 |
| `[37]` | IDhi5 |
| `[36]` | IDhi4 |
| `[35]` | IDhi3 |
| `[34]` | IDhi2 |
| `[33]` | IDhi1 |
| `[32]` | IDhi0 |
| `[31]` | ID31 |
| `[30]` | ID30 |
| `[29]` | ID29 |
| `[28]` | ID28 |
| `[27]` | ID27 |
| `[26]` | ID26 |
| `[25]` | ID25 |
| `[24]` | ID24 |
| `[23]` | ID23 |
| `[22]` | ID22 |
| `[21]` | ID21 |
| `[20]` | ID20 |
| `[19]` | ID19 |
| `[18]` | ID18 |
| `[17]` | ID17 |
| `[16]` | ID16 |
| `[15]` | ID15 |
| `[14]` | ID14 |
| `[13]` | ID13 |
| `[12]` | ID12 |
| `[11]` | ID11 |
| `[10]` | ID10 |
| `[9]` | ID9 |
| `[8]` | ID8 |
| `[7]` | ID7 |
| `[6]` | ID6 |
| `[5]` | ID5 |
| `[4]` | ID4 |
| `[3]` | ID3 |
| `[2]` | ID2 |
| `[1]` | ID1 |
| `[0]` | ID0 |

#### IDhi<n>, bit [n+32], for n = 31 to 0 when FEAT_PMUv3p1 is implemented

IDhi[n] corresponds to Common event (`0x4020` + n).

For each bit:

| IDhi\<n\> | Meaning |
| --- | --- |
| 0b0 | The Common event is not implemented, or not counted. |
| 0b1 | The Common event is implemented. |

When the value of a bit in the field is 1, the corresponding Common event is implemented and counted.

> Arm recommends that if a Common event is never counted, the value of the corresponding bit is 0.

A bit that corresponds to a reserved event number is reserved. The value might be used in a future revision of the architecture to identify an additional Common event.

> Such an event might be added retrospectively to an earlier version of the PMU architecture, provided the event does not require any additional PMU features and has an event number that can be represented in the PMCEID\<n\>_EL0 registers of that earlier version of the PMU architecture.

#### Otherwise

Reserved, **RES0**.

#### ID<n>, bit [n], for n = 31 to 0

ID[n] corresponds to Common event (`0x0020` + n).

For each bit:

| ID\<n\> | Meaning |
| --- | --- |
| 0b0 | The Common event is not implemented, or not counted. |
| 0b1 | The Common event is implemented. |

When the value of a bit in the field is 1, the corresponding Common event is implemented and counted.

> Arm recommends that if a Common event is never counted, the value of the corresponding bit is 0.

A bit that corresponds to a reserved event number is reserved. The value might be used in a future revision of the architecture to identify an additional Common event.

> Such an event might be added retrospectively to an earlier version of the PMU architecture, provided the event does not require any additional PMU features and has an event number that can be represented in the PMCEID\<n\>_EL0 registers of that earlier version of the PMU architecture.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, PMCEID1_EL0
```

Encoding: `(op0 = 0b11, op1 = 0b011, CRn = 0b1001, CRm = 0b1100, op2 = 0b111)`

```asl
if !(IsFeatureImplemented(FEAT_PMUv3) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && MDCR_EL3().TPM == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    if PMUSERENR_EL0().EN == '0' && (!IsFeatureImplemented(FEAT_PMUv3p9) || PMUSERENR_EL0().UEN == '0') then
        AArch64_SystemAccessTraptoEL1orEL2(0x18);
    elsif IsFeatureImplemented(FEAT_PMUv3p9) && PMUSERENR_EL0().TID == '1' then
        AArch64_SystemAccessTraptoEL1orEL2(0x18);
    elsif EL2Enabled() && EffectivelyAtEL0NotInHost() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGRTR_EL2().PMCEIDn_EL0 == '1' then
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
        X{64}(t) = PMCEID1_EL0();
    end;
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGRTR_EL2().PMCEIDn_EL0 == '1' then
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
        X{64}(t) = PMCEID1_EL0();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && MDCR_EL3().TPM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = PMCEID1_EL0();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = PMCEID1_EL0();
end;
```
