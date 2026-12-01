# OSECCR_EL1 — OS Lock Exception Catch Control Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-oseccr_el1.html)

Provides a mechanism for an operating system to access the contents of [EDECCR](ext-edeccr.md) that are otherwise invisible to software, so it can save/restore the contents of [EDECCR](ext-edeccr.md) over powerdown on behalf of the external debugger.

### Configuration

AArch64 System register OSECCR_EL1 bits [31:0] are architecturally mapped to AArch32 System register [DBGOSECCR[31:0]](AArch32-dbgoseccr.md).

AArch64 System register OSECCR_EL1 bits [31:0] are architecturally mapped to External register [EDECCR[31:0]](ext-edeccr.md).

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to OSECCR_EL1 are **UNDEFINED**.

If [OSLSR_EL1](AArch64-oslsr_el1.md).OSLK == 0, then OSECCR_EL1 returns an **UNKNOWN** value on reads and ignores writes.

### Attributes

OSECCR_EL1 is a 64-bit register.

## Field descriptions

### When OSLSR_EL1.OSLK == '1':

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:0]` | EDECCR |

#### Bits [63:32]

Reserved, **RES0**.

#### EDECCR, bits [31:0]

Used for save/restore to [EDECCR](ext-edeccr.md) over powerdown.

Reads or writes to this field are indirect accesses to [EDECCR](ext-edeccr.md).

The reset behavior of this field is:

- On a Cold reset, this field resets to the expression `0x00`.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, OSECCR_EL1
```

Encoding: `(op0 = 0b10, op1 = 0b000, CRn = 0b0000, CRm = 0b0110, op2 = 0b010)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().TDA == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGRTR_EL2().OSECCR_EL1 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && MDCR_EL2().[TDE,TDA] != '00' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && MDCR_EL3().TDA == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif OSLSR_EL1().OSLK == '0' then
        X{64}(t) = ARBITRARY:bits(64);
    else
        X{64}(t) = OSECCR_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && MDCR_EL3().TDA == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif OSLSR_EL1().OSLK == '0' then
        X{64}(t) = ARBITRARY:bits(64);
    else
        X{64}(t) = OSECCR_EL1();
    end;
elsif PSTATE.EL == EL3 then
    if OSLSR_EL1().OSLK == '0' then
        X{64}(t) = ARBITRARY:bits(64);
    else
        X{64}(t) = OSECCR_EL1();
    end;
end;
```

```asm
MSR OSECCR_EL1, <Xt>
```

Encoding: `(op0 = 0b10, op1 = 0b000, CRn = 0b0000, CRm = 0b0110, op2 = 0b010)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().TDA == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGWTR_EL2().OSECCR_EL1 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && MDCR_EL2().[TDE,TDA] != '00' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && MDCR_EL3().TDA == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif OSLSR_EL1().OSLK == '0' then
        return;
    else
        OSECCR_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && MDCR_EL3().TDA == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif OSLSR_EL1().OSLK == '0' then
        return;
    else
        OSECCR_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    if OSLSR_EL1().OSLK == '0' then
        return;
    else
        OSECCR_EL1() = X{64}(t);
    end;
end;
```
