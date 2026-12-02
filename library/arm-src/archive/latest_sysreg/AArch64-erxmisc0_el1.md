# ERXMISC0_EL1 — Selected Error Record Miscellaneous Register 0

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-erxmisc0_el1.html)

Accesses [ERR\<n\>MISC0](ext-errnmisc0.md) for the error record \<n\> selected by [ERRSELR_EL1](AArch64-errselr_el1.md).SEL.

### Configuration

AArch64 System register ERXMISC0_EL1 bits [31:0] are architecturally mapped to AArch32 System register [ERXMISC0[31:0]](AArch32-erxmisc0.md).

AArch64 System register ERXMISC0_EL1 bits [63:32] are architecturally mapped to AArch32 System register [ERXMISC1[31:0]](AArch32-erxmisc1.md).

This register is present only when FEAT_RAS is implemented. Otherwise, direct accesses to ERXMISC0_EL1 are **UNDEFINED**.

### Attributes

ERXMISC0_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:0]` | ERRnMISC0 |

#### ERRnMISC0, bits [63:0]

ERXMISC0_EL1 accesses [ERR\<n\>MISC0](ext-errnmisc0.md), where \<n\> is the value in [ERRSELR_EL1](AArch64-errselr_el1.md).SEL.

## Access Instructions

If [ERRIDR_EL1](AArch64-erridr_el1.md).NUM is `0x0000` or [ERRSELR_EL1](AArch64-errselr_el1.md).SEL is greater than or equal to [ERRIDR_EL1](AArch64-erridr_el1.md).NUM, then one of the following occurs:

- An **UNKNOWN** error record is selected.
- ERXMISC0_EL1 is RAZ/WI.
- Direct reads and writes of ERXMISC0_EL1 are NOPs.
- Direct reads and writes of ERXMISC0_EL1 are **UNDEFINED**.

[ERR\<n\>MISC0](ext-errnmisc0.md) describes additional constraints that also apply when [ERR\<n\>MISC0](ext-errnmisc0.md) is accessed through ERXMISC0_EL1.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ERXMISC0_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0101, CRm = 0b0101, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_RAS) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && SCR_EL3().TERR == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_TERR() == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().ERXMISCn_EL1 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EffectiveSCR_EL3_TERR() == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = ERRMISC0(UInt(ERRSELR_EL1().SEL));
    end;
elsif PSTATE.EL == EL2 then
    if EffectiveSCR_EL3_TERR() == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = ERRMISC0(UInt(ERRSELR_EL1().SEL));
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = ERRMISC0(UInt(ERRSELR_EL1().SEL));
end;
```

```asm
MSR ERXMISC0_EL1, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0101, CRm = 0b0101, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_RAS) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && SCR_EL3().TERR == '1' then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && SCR_EL3().TWERR == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_TERR() == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGWTR_EL2().ERXMISCn_EL1 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EffectiveSCR_EL3_TERR() == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif IsFeatureImplemented(FEAT_RASv2) && EffectiveSCR_EL3_TWERR() == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        ERRMISC0(UInt(ERRSELR_EL1().SEL)) = X{64}(t);
    end;
elsif PSTATE.EL == EL2 then
    if EffectiveSCR_EL3_TERR() == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif IsFeatureImplemented(FEAT_RASv2) && EffectiveSCR_EL3_TWERR() == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        ERRMISC0(UInt(ERRSELR_EL1().SEL)) = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    ERRMISC0(UInt(ERRSELR_EL1().SEL)) = X{64}(t);
end;
```
