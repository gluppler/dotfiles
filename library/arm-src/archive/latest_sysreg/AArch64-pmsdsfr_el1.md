# PMSDSFR_EL1 — Sampling Data Source Filter Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-pmsdsfr_el1.html)

Controls sample filtering by Data Source.

### Configuration

This register is present only when FEAT_SPE_FDS is implemented. Otherwise, direct accesses to PMSDSFR_EL1 are **UNDEFINED**.

### Attributes

PMSDSFR_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63]` | S63 |
| `[62]` | S62 |
| `[61]` | S61 |
| `[60]` | S60 |
| `[59]` | S59 |
| `[58]` | S58 |
| `[57]` | S57 |
| `[56]` | S56 |
| `[55]` | S55 |
| `[54]` | S54 |
| `[53]` | S53 |
| `[52]` | S52 |
| `[51]` | S51 |
| `[50]` | S50 |
| `[49]` | S49 |
| `[48]` | S48 |
| `[47]` | S47 |
| `[46]` | S46 |
| `[45]` | S45 |
| `[44]` | S44 |
| `[43]` | S43 |
| `[42]` | S42 |
| `[41]` | S41 |
| `[40]` | S40 |
| `[39]` | S39 |
| `[38]` | S38 |
| `[37]` | S37 |
| `[36]` | S36 |
| `[35]` | S35 |
| `[34]` | S34 |
| `[33]` | S33 |
| `[32]` | S32 |
| `[31]` | S31 |
| `[30]` | S30 |
| `[29]` | S29 |
| `[28]` | S28 |
| `[27]` | S27 |
| `[26]` | S26 |
| `[25]` | S25 |
| `[24]` | S24 |
| `[23]` | S23 |
| `[22]` | S22 |
| `[21]` | S21 |
| `[20]` | S20 |
| `[19]` | S19 |
| `[18]` | S18 |
| `[17]` | S17 |
| `[16]` | S16 |
| `[15]` | S15 |
| `[14]` | S14 |
| `[13]` | S13 |
| `[12]` | S12 |
| `[11]` | S11 |
| `[10]` | S10 |
| `[9]` | S9 |
| `[8]` | S8 |
| `[7]` | S7 |
| `[6]` | S6 |
| `[5]` | S5 |
| `[4]` | S4 |
| `[3]` | S3 |
| `[2]` | S2 |
| `[1]` | S1 |
| `[0]` | S0 |

#### S<m>, bit [m], for m = 63 to 0

S[\<m\>] is the Data Source filter for **IMPLEMENTATION DEFINED** Data Source \<m\>.

| S\<m\> | Meaning |
| --- | --- |
| 0b0 | If [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FDS is 1, do not record load operations that have bits [5:0] of the Data Source packet set to \<m\>. |
| 0b1 | Load operations with Data Source \<m\> are unaffected by [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FDS. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

When filtering on Data Source \<m\> is not supported, access to this field is **RAZ/WI**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, PMSDSFR_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b1001, CRm = 0b1010, op2 = 0b100)`

```asl
if !IsFeatureImplemented(FEAT_SPE_FDS) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().EnPMS3 == '0' then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && CheckMDCR_EL3_NSPBTrap() then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT2) && ((HaveEL(EL3) && SCR_EL3().FGTEn2 == '0') || HDFGRTR2_EL2().nPMSDSFR_EL1 == '0') then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && MDCR_EL2().TPMS == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && MDCR_EL3().EnPMS3 == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif HaveEL(EL3) && CheckMDCR_EL3_NSPBTrap() then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif EffectiveHCR_EL2_NVx() IN {'1x1'} then
        X{64}(t) = NVMem(0x858);
    else
        X{64}(t) = PMSDSFR_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && CheckMDCR_EL3_NSPBTrap() then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif HaveEL(EL3) && MDCR_EL3().EnPMS3 == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = PMSDSFR_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = PMSDSFR_EL1();
end;
```

```asm
MSR PMSDSFR_EL1, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b1001, CRm = 0b1010, op2 = 0b100)`

```asl
if !IsFeatureImplemented(FEAT_SPE_FDS) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().EnPMS3 == '0' then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && CheckMDCR_EL3_NSPBTrap() then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT2) && ((HaveEL(EL3) && SCR_EL3().FGTEn2 == '0') || HDFGWTR2_EL2().nPMSDSFR_EL1 == '0') then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && MDCR_EL2().TPMS == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && MDCR_EL3().EnPMS3 == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif HaveEL(EL3) && CheckMDCR_EL3_NSPBTrap() then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif EffectiveHCR_EL2_NVx() IN {'1x1'} then
        NVMem(0x858) = X{64}(t);
    else
        PMSDSFR_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && CheckMDCR_EL3_NSPBTrap() then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif HaveEL(EL3) && MDCR_EL3().EnPMS3 == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        PMSDSFR_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    PMSDSFR_EL1() = X{64}(t);
end;
```
