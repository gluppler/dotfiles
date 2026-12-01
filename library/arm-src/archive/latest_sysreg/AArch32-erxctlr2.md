# ERXCTLR2 — Selected Error Record Control Register 2

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-erxctlr2.html)

Accesses bits [63:32] of [ERR\<n\>CTLR](ext-errnctlr.md) for the error record \<n\> selected by [ERRSELR](AArch32-errselr.md).SEL.

### Configuration

AArch32 System register ERXCTLR2 bits [31:0] are architecturally mapped to AArch64 System register [ERXCTLR_EL1[63:32]](AArch64-erxctlr_el1.md).

This register is present only when FEAT_RAS is implemented and FEAT_AA32EL1 is implemented. Otherwise, direct accesses to ERXCTLR2 are **UNDEFINED**.

### Attributes

ERXCTLR2 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:0]` | ERRnCTLRhi |

#### ERRnCTLRhi, bits [31:0]

ERXCTLR2 accesses bits [63:32] of [ERR\<n\>CTLR](ext-errnctlr.md), where \<n\> is the value in [ERRSELR](AArch32-errselr.md).SEL.

## Access Instructions

If [ERRIDR](AArch32-erridr.md).NUM is `0x0000` or [ERRSELR](AArch32-errselr.md).SEL is greater than or equal to [ERRIDR](AArch32-erridr.md).NUM, then one of the following occurs:

- An **UNKNOWN** error record is selected.
- ERXCTLR2 is RAZ/WI.
- Direct reads and writes of ERXCTLR2 are NOPs.
- Direct reads and writes of ERXCTLR2 are **UNDEFINED**.

If [ERRSELR](AArch32-errselr.md).SEL is not the index of the first error record owned by a node, then [ERR\<n\>CTLR](ext-errnctlr.md)[63:32] is not present, meaning reads and writes of ERXCTLR2 are **RES0**.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b000, CRn = 0b0101, CRm = 0b0100, opc2 = 0b101)`

```asl
if !(IsFeatureImplemented(FEAT_RAS) && IsFeatureImplemented(FEAT_AA32EL1)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL IN {EL1, EL2} && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && SCR_EL3().TERR == '1' then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL IN {EL1, EL2} && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) && SCR().TERR == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T5 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T5 == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && EffectiveHCR_EL2_TERR() == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR2().TERR == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && EffectiveSCR_EL3_TERR() == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_AArch32SystemAccessTrap(EL3, 0x03);
        end;
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) && PSTATE.M != M32_Monitor && SCR().TERR == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch32_TakeMonitorTrapException();
        end;
    else
        R(t) = ERRCTLR(UInt(ERRSELR().SEL))[63:32];
    end;
elsif PSTATE.EL == EL2 then
    if !ELUsingAArch32(EL3) && EffectiveSCR_EL3_TERR() == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_AArch32SystemAccessTrap(EL3, 0x03);
        end;
    elsif HaveEL(EL3) && ELUsingAArch32(EL3) && SCR().TERR == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch32_TakeMonitorTrapException();
        end;
    else
        R(t) = ERRCTLR(UInt(ERRSELR().SEL))[63:32];
    end;
elsif PSTATE.EL == EL3 then
    if PSTATE.M != M32_Monitor && SCR().TERR == '1' then
        AArch32_TakeMonitorTrapException();
    else
        R(t) = ERRCTLR(UInt(ERRSELR().SEL))[63:32];
    end;
end;
```

```asm
MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b000, CRn = 0b0101, CRm = 0b0100, opc2 = 0b101)`

```asl
if !(IsFeatureImplemented(FEAT_RAS) && IsFeatureImplemented(FEAT_AA32EL1)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL IN {EL1, EL2} && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && SCR_EL3().TERR == '1' then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL IN {EL1, EL2} && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && SCR_EL3().TWERR == '1' then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL IN {EL1, EL2} && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) && SCR().TERR == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T5 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T5 == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && EffectiveHCR_EL2_TERR() == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR2().TERR == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && EffectiveSCR_EL3_TERR() == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_AArch32SystemAccessTrap(EL3, 0x03);
        end;
    elsif IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && IsFeatureImplemented(FEAT_RASv2) && EffectiveSCR_EL3_TWERR() == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_AArch32SystemAccessTrap(EL3, 0x03);
        end;
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) && PSTATE.M != M32_Monitor && SCR().TERR == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch32_TakeMonitorTrapException();
        end;
    else
        ERRCTLR(UInt(ERRSELR().SEL))[63:32] = R(t);
    end;
elsif PSTATE.EL == EL2 then
    if !ELUsingAArch32(EL3) && EffectiveSCR_EL3_TERR() == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_AArch32SystemAccessTrap(EL3, 0x03);
        end;
    elsif !ELUsingAArch32(EL3) && IsFeatureImplemented(FEAT_RASv2) && EffectiveSCR_EL3_TWERR() == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_AArch32SystemAccessTrap(EL3, 0x03);
        end;
    elsif HaveEL(EL3) && ELUsingAArch32(EL3) && SCR().TERR == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch32_TakeMonitorTrapException();
        end;
    else
        ERRCTLR(UInt(ERRSELR().SEL))[63:32] = R(t);
    end;
elsif PSTATE.EL == EL3 then
    if PSTATE.M != M32_Monitor && SCR().TERR == '1' then
        AArch32_TakeMonitorTrapException();
    else
        ERRCTLR(UInt(ERRSELR().SEL))[63:32] = R(t);
    end;
end;
```
