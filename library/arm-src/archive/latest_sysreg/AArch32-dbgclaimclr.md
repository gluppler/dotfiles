# DBGCLAIMCLR — Debug CLAIM Tag Clear register

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-dbgclaimclr.html)

Used by software to read the values of the CLAIM tag bits, and to clear CLAIM tag bits to 0.

The architecture does not define any functionality for the CLAIM tag bits.

> CLAIM tags are typically used for communication between the debugger and target software.

Used in conjunction with the [DBGCLAIMSET](AArch32-dbgclaimset.md) register.

### Configuration

AArch32 System register DBGCLAIMCLR bits [31:0] are architecturally mapped to AArch64 System register [DBGCLAIMCLR_EL1[31:0]](AArch64-dbgclaimclr_el1.md).

AArch32 System register DBGCLAIMCLR bits [31:0] are architecturally mapped to AArch64 System register [DBGCLAIMSET_EL1[31:0]](AArch64-dbgclaimset_el1.md).

AArch32 System register DBGCLAIMCLR bits [31:0] are architecturally mapped to AArch32 System register [DBGCLAIMSET[31:0]](AArch32-dbgclaimset.md).

AArch32 System register DBGCLAIMCLR bits [31:0] are architecturally mapped to External register [DBGCLAIMCLR_EL1[31:0]](ext-dbgclaimclr_el1.md).

AArch32 System register DBGCLAIMCLR bits [31:0] are architecturally mapped to External register [DBGCLAIMSET_EL1[31:0]](ext-dbgclaimset_el1.md).

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to DBGCLAIMCLR are **UNDEFINED**.

An implementation must include eight CLAIM tag bits.

### Attributes

DBGCLAIMCLR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:8]` | RAZ/WI |
| `[7]` | CLAIM7 |
| `[6]` | CLAIM6 |
| `[5]` | CLAIM5 |
| `[4]` | CLAIM4 |
| `[3]` | CLAIM3 |
| `[2]` | CLAIM2 |
| `[1]` | CLAIM1 |
| `[0]` | CLAIM0 |

#### Bits [31:8]

Reserved, RAZ/WI.

#### CLAIM<m>, bit [m], for m = 7 to 0

Claim Tag Clear. Indicates the current status of Claim Tag bit \<m\>, and is used to clear Claim Tag bit \<m\> to 0.

| CLAIM\<m\> | Meaning |
| --- | --- |
| 0b0 | On a read: Claim Tag bit \<m\> is not set.<br>On a write: Ignored. |
| 0b1 | On a read: Claim Tag bit \<m\> is set.<br>On a write: Clear Claim tag bit \<m\> to 0. |

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

Access to this field is **W1C**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1110, opc1 = 0b000, CRn = 0b0111, CRm = 0b1001, opc2 = 0b110)`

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
    else
        R(t) = DBGCLAIMCLR();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_AArch32SystemAccessTrap(EL3, 0x05);
        end;
    else
        R(t) = DBGCLAIMCLR();
    end;
elsif PSTATE.EL == EL3 then
    R(t) = DBGCLAIMCLR();
end;
```

```asm
MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1110, opc1 = 0b000, CRn = 0b0111, CRm = 0b1001, opc2 = 0b110)`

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
    else
        Write_DBGCLAIMCLR(R(t));
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_AArch32SystemAccessTrap(EL3, 0x05);
        end;
    else
        Write_DBGCLAIMCLR(R(t));
    end;
elsif PSTATE.EL == EL3 then
    Write_DBGCLAIMCLR(R(t));
end;
```
