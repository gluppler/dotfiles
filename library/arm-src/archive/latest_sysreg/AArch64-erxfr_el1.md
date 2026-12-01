# ERXFR_EL1 — Selected Error Record Feature Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-erxfr_el1.html)

Accesses [ERR\<n\>FR](ext-errnfr.md) for the error record \<n\> selected by [ERRSELR_EL1](AArch64-errselr_el1.md).SEL.

### Configuration

AArch64 System register ERXFR_EL1 bits [31:0] are architecturally mapped to AArch32 System register [ERXFR[31:0]](AArch32-erxfr.md).

AArch64 System register ERXFR_EL1 bits [63:32] are architecturally mapped to AArch32 System register [ERXFR2[31:0]](AArch32-erxfr2.md).

This register is present only when FEAT_RAS is implemented. Otherwise, direct accesses to ERXFR_EL1 are **UNDEFINED**.

### Attributes

ERXFR_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:0]` | ERRnFR |

#### ERRnFR, bits [63:0]

ERXFR_EL1 accesses [ERR\<n\>FR](ext-errnfr.md), where \<n\> is the value in [ERRSELR_EL1](AArch64-errselr_el1.md).SEL.

## Access Instructions

If [ERRIDR_EL1](AArch64-erridr_el1.md).NUM is `0x0000` or [ERRSELR_EL1](AArch64-errselr_el1.md).SEL is greater than or equal to [ERRIDR_EL1](AArch64-erridr_el1.md).NUM, then one of the following occurs:

- An **UNKNOWN** error record is selected.
- ERXFR_EL1 is RAZ.
- Direct reads of ERXFR_EL1 are NOPs.
- Direct reads of ERXFR_EL1 are **UNDEFINED**.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ERXFR_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0101, CRm = 0b0100, op2 = 0b000)`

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
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().ERXFR_EL1 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EffectiveSCR_EL3_TERR() == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = ERRFR(UInt(ERRSELR_EL1().SEL));
    end;
elsif PSTATE.EL == EL2 then
    if EffectiveSCR_EL3_TERR() == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = ERRFR(UInt(ERRSELR_EL1().SEL));
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = ERRFR(UInt(ERRSELR_EL1().SEL));
end;
```
