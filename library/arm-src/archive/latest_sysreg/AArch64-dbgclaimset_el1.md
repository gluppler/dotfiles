# DBGCLAIMSET_EL1 — Debug CLAIM Tag Set Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-dbgclaimset_el1.html)

Used by software to set the CLAIM tag bits to 1.

The architecture does not define any functionality for the CLAIM tag bits.

> CLAIM tags are typically used for communication between the debugger and target software.

Used in conjunction with the [DBGCLAIMCLR_EL1](AArch64-dbgclaimclr_el1.md) register.

### Configuration

AArch64 System register DBGCLAIMSET_EL1 bits [63:0] are architecturally mapped to AArch64 System register [DBGCLAIMCLR_EL1[63:0]](AArch64-dbgclaimclr_el1.md).

AArch64 System register DBGCLAIMSET_EL1 bits [31:0] are architecturally mapped to AArch32 System register [DBGCLAIMSET[31:0]](AArch32-dbgclaimset.md).

AArch64 System register DBGCLAIMSET_EL1 bits [31:0] are architecturally mapped to AArch32 System register [DBGCLAIMCLR[31:0]](AArch32-dbgclaimclr.md).

AArch64 System register DBGCLAIMSET_EL1 bits [31:0] are architecturally mapped to External register [DBGCLAIMSET_EL1[31:0]](ext-dbgclaimset_el1.md).

AArch64 System register DBGCLAIMSET_EL1 bits [31:0] are architecturally mapped to External register [DBGCLAIMCLR_EL1[31:0]](ext-dbgclaimclr_el1.md).

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to DBGCLAIMSET_EL1 are **UNDEFINED**.

An implementation must include eight CLAIM tag bits.

### Attributes

DBGCLAIMSET_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:8]` | RAZ/WI |
| `[7]` | CLAIM7 |
| `[6]` | CLAIM6 |
| `[5]` | CLAIM5 |
| `[4]` | CLAIM4 |
| `[3]` | CLAIM3 |
| `[2]` | CLAIM2 |
| `[1]` | CLAIM1 |
| `[0]` | CLAIM0 |

#### Bits [63:32]

Reserved, **RES0**.

#### Bits [31:8]

Reserved, RAZ/WI.

#### CLAIM<m>, bit [m], for m = 7 to 0

Claim Tag Set. Used to set Claim Tag bit \<m\> to 1.

| CLAIM\<m\> | Meaning |
| --- | --- |
| 0b0 | On a write: Ignored. |
| 0b1 | On a write: Set Claim Tag bit \<m\> to 1. |

Access to this field is **RAO/W1S**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, DBGCLAIMSET_EL1
```

Encoding: `(op0 = 0b10, op1 = 0b000, CRn = 0b0111, CRm = 0b1000, op2 = 0b110)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().TDA == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGRTR_EL2().DBGCLAIM == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && MDCR_EL2().[TDE,TDA] != '00' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && MDCR_EL3().TDA == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = DBGCLAIMSET_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && MDCR_EL3().TDA == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = DBGCLAIMSET_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = DBGCLAIMSET_EL1();
end;
```

```asm
MSR DBGCLAIMSET_EL1, <Xt>
```

Encoding: `(op0 = 0b10, op1 = 0b000, CRn = 0b0111, CRm = 0b1000, op2 = 0b110)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().TDA == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGWTR_EL2().DBGCLAIM == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && MDCR_EL2().[TDE,TDA] != '00' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && MDCR_EL3().TDA == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        Write_DBGCLAIMSET_EL1(X{64}(t));
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && MDCR_EL3().TDA == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        Write_DBGCLAIMSET_EL1(X{64}(t));
    end;
elsif PSTATE.EL == EL3 then
    Write_DBGCLAIMSET_EL1(X{64}(t));
end;
```
