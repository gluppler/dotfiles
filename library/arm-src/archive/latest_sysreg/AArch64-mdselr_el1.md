# MDSELR_EL1 — Breakpoint and Watchpoint Selection Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-mdselr_el1.html)

Selects the current breakpoints or watchpoints accessed by System register instructions.

### Configuration

This register is present only when FEAT_Debugv8p9 is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to MDSELR_EL1 are **UNDEFINED**.

### Attributes

MDSELR_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:6]` | RES0 |
| `[5:4]` | BANK |
| `[3:0]` | RES0 |

#### Bits [63:6]

Reserved, **RES0**.

#### BANK, bits [5:4]

Breakpoint and watchpoint bank select.

| BANK | Meaning | Applies when |
| --- | --- | --- |
| 0b00 | Select 0 to 15. |  |
| 0b01 | Select 16 to 31. | When NUM_BREAKPOINTS > 16 or NUM_WATCHPOINTS > 16 |
| 0b10 | Select 32 to 47. | When NUM_BREAKPOINTS > 32 or NUM_WATCHPOINTS > 32 |
| 0b11 | Select 48 to 63. | When NUM_BREAKPOINTS > 48 or NUM_WATCHPOINTS > 48 |

Each of the following register names accesses a register for breakpoint or watchpoint \<n\>, where n = UInt(MDSELR_EL1.BANK::m[3:0]):

- [DBGBCR\<m\>_EL1](AArch64-dbgbcrn_el1.md).
- [DBGBVR\<m\>_EL1](AArch64-dbgbvrn_el1.md).
- [DBGWCR\<m\>_EL1](AArch64-dbgwcrn_el1.md).
- [DBGWVR\<m\>_EL1](AArch64-dbgwvrn_el1.md).

This field is ignored by the PE and treated as zeros when any of the following are true:

- Executing at EL3 and [MDCR_EL3](AArch64-mdcr_el3.md).EBWE is 0.
- Executing at EL2 and the Effective value of [MDCR_EL2](AArch64-mdcr_el2.md).EBWE is 0.
- Executing at EL1 and the Effective value of [MDSCR_EL1](AArch64-mdscr_el1.md).EMBWE is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is ****RES0**** if all the following are true:
  - NUM_BREAKPOINTS <= 16.
  - NUM_WATCHPOINTS <= 16.
- Otherwise, access to this field is **RW**.

#### Bits [3:0]

Reserved, **RES0**.

## Access Instructions

When 16 or fewer breakpoints are implemented, 16 or fewer watchpoints are implemented, and MDSELR_EL1 is implemented as RAZ/WI, it is **IMPLEMENTATION DEFINED** whether these trap controls have any effect on accesses to MDSELR_EL1.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, MDSELR_EL1
```

Encoding: `(op0 = 0b10, op1 = 0b000, CRn = 0b0000, CRm = 0b0100, op2 = 0b010)`

```asl
if !(IsFeatureImplemented(FEAT_Debugv8p9) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().EBWE == '0' then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().TDA == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT2) && ((HaveEL(EL3) && SCR_EL3().FGTEn2 == '0') || HDFGRTR2_EL2().nMDSELR_EL1 == '0') then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && MDCR_EL2().[TDE,TDA] != '00' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && MDCR_EL3().EBWE == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif HaveEL(EL3) && MDCR_EL3().TDA == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = MDSELR_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && MDCR_EL3().EBWE == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif HaveEL(EL3) && MDCR_EL3().TDA == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = MDSELR_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = MDSELR_EL1();
end;
```

```asm
MSR MDSELR_EL1, <Xt>
```

Encoding: `(op0 = 0b10, op1 = 0b000, CRn = 0b0000, CRm = 0b0100, op2 = 0b010)`

```asl
if !(IsFeatureImplemented(FEAT_Debugv8p9) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().EBWE == '0' then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().TDA == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT2) && ((HaveEL(EL3) && SCR_EL3().FGTEn2 == '0') || HDFGWTR2_EL2().nMDSELR_EL1 == '0') then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && MDCR_EL2().[TDE,TDA] != '00' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && MDCR_EL3().EBWE == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif HaveEL(EL3) && MDCR_EL3().TDA == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        MDSELR_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && MDCR_EL3().EBWE == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif HaveEL(EL3) && MDCR_EL3().TDA == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        MDSELR_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    MDSELR_EL1() = X{64}(t);
end;
```
