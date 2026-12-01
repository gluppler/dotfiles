# DBGOSECCR — Debug OS Lock Exception Catch Control Register

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-dbgoseccr.html)

Provides a mechanism for an operating system to access the contents of [EDECCR](ext-edeccr.md) that are otherwise invisible to software, so it can save/restore the contents of [EDECCR](ext-edeccr.md) over powerdown on behalf of the external debugger.

### Configuration

AArch32 System register DBGOSECCR bits [31:0] are architecturally mapped to AArch64 System register [OSECCR_EL1[31:0]](AArch64-oseccr_el1.md).

AArch32 System register DBGOSECCR bits [31:0] are architecturally mapped to External register [EDECCR[31:0]](ext-edeccr.md).

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to DBGOSECCR are **UNDEFINED**.

If [DBGOSLSR](AArch32-dbgoslsr.md).OSLK == 0 then DBGOSECCR returns an **UNKNOWN** value on reads and ignores writes.

### Attributes

DBGOSECCR is a 32-bit register.

## Field descriptions

### When DBGOSLSR.OSLK == '1':

| Bits | Field |
| --- | --- |
| `[31:0]` | EDECCR |

#### EDECCR, bits [31:0]

Used for save/restore to [EDECCR](ext-edeccr.md) over powerdown.

Reads or writes to this field are indirect accesses to [EDECCR](ext-edeccr.md).

The reset behavior of this field is:

- On a Cold reset, this field resets to the expression `0x00`.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1110, opc1 = 0b000, CRn = 0b0000, CRm = 0b0110, opc2 = 0b010)`

```asl
if !IsFeatureImplemented(FEAT_AA32EL1) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL IN {EL1, EL2} && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && MDCR_EL2().[TDE,TDA] != '00' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x05);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HDCR().[TDE,TDA] != '00' then
        AArch32_TakeHypTrapException(0x05);
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_AArch32SystemAccessTrap(EL3, 0x05);
        end;
    elsif DBGOSLSR().OSLK == '0' then
        R(t) = ARBITRARY:bits(32);
    else
        R(t) = DBGOSECCR();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_AArch32SystemAccessTrap(EL3, 0x05);
        end;
    elsif DBGOSLSR().OSLK == '0' then
        R(t) = ARBITRARY:bits(32);
    else
        R(t) = DBGOSECCR();
    end;
elsif PSTATE.EL == EL3 then
    if DBGOSLSR().OSLK == '0' then
        R(t) = ARBITRARY:bits(32);
    else
        R(t) = DBGOSECCR();
    end;
end;
```

```asm
MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1110, opc1 = 0b000, CRn = 0b0000, CRm = 0b0110, opc2 = 0b010)`

```asl
if !IsFeatureImplemented(FEAT_AA32EL1) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL IN {EL1, EL2} && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && MDCR_EL2().[TDE,TDA] != '00' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x05);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HDCR().[TDE,TDA] != '00' then
        AArch32_TakeHypTrapException(0x05);
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_AArch32SystemAccessTrap(EL3, 0x05);
        end;
    elsif DBGOSLSR().OSLK == '0' then
        return;
    else
        DBGOSECCR() = R(t);
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_AArch32SystemAccessTrap(EL3, 0x05);
        end;
    elsif DBGOSLSR().OSLK == '0' then
        return;
    else
        DBGOSECCR() = R(t);
    end;
elsif PSTATE.EL == EL3 then
    if DBGOSLSR().OSLK == '0' then
        return;
    else
        DBGOSECCR() = R(t);
    end;
end;
```
