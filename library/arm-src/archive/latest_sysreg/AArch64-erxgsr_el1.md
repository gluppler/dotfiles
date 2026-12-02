# ERXGSR_EL1 — Selected Error Record Group Status Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-erxgsr_el1.html)

Shows the status for the records in a group of error records.

Accesses ERRGSR for the group of error records \<n\> selected by [ERRSELR_EL1](AArch64-errselr_el1.md).SEL[15:6].

### Configuration

This register is present only when FEAT_RASv2 is implemented. Otherwise, direct accesses to ERXGSR_EL1 are **UNDEFINED**.

### Attributes

ERXGSR_EL1 is a 64-bit register.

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

#### S<q>, bit [q], for q = 63 to 0

The status for error record \<m\>, where m = q + (UInt([ERRSELR_EL1](AArch64-errselr_el1.md).SEL[15:6])×64). A read-only copy of [ERR\<m\>STATUS](ext-errnstatus.md).V.

| S\<q\> | Meaning |
| --- | --- |
| 0b0 | No error. |
| 0b1 | One or more errors. |

When error record m is not implemented, access to this field is ****RES0****.

## Access Instructions

If [ERRIDR_EL1](AArch64-erridr_el1.md).NUM is `0x0000` or [ERRSELR_EL1](AArch64-errselr_el1.md).SEL is greater than or equal to [ERRIDR_EL1](AArch64-erridr_el1.md).NUM, then one of the following occurs:

- An **UNKNOWN** group of error records are selected.
- ERXGSR_EL1 is RAZ.
- Direct reads of ERXGSR_EL1 are NOPs.
- Direct reads of ERXGSR_EL1 are **UNDEFINED**.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ERXGSR_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0101, CRm = 0b0011, op2 = 0b010)`

```asl
if !IsFeatureImplemented(FEAT_RASv2) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && SCR_EL3().TERR == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_TERR() == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT2) && ((HaveEL(EL3) && SCR_EL3().FGTEn2 == '0') || HFGRTR2_EL2().nERXGSR_EL1 == '0') then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EffectiveSCR_EL3_TERR() == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = ERRGSR(UInt(ERRSELR_EL1().SEL[15:6]));
    end;
elsif PSTATE.EL == EL2 then
    if EffectiveSCR_EL3_TERR() == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = ERRGSR(UInt(ERRSELR_EL1().SEL[15:6]));
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = ERRGSR(UInt(ERRSELR_EL1().SEL[15:6]));
end;
```
