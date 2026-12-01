# MDCCSR_EL0 — Monitor DCC Status Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-mdccsr_el0.html)

Read-only register containing control status flags for the DCC.

### Configuration

AArch64 System register MDCCSR_EL0 bits [30:29] are architecturally mapped to External register [EDSCR[30:29]](ext-edscr.md) when FEAT_AA64 is implemented.

AArch64 System register MDCCSR_EL0 bits [30:29] are architecturally mapped to AArch32 System register [DBGDSCRint[30:29]](AArch32-dbgdscrint.md).

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to MDCCSR_EL0 are **UNDEFINED**.

### Attributes

MDCCSR_EL0 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31]` | RES0 |
| `[30]` | RXfull |
| `[29]` | TXfull |
| `[28:19]` | RES0 |
| `[18:15]` | RAZ |
| `[14:13]` | RES0 |
| `[12]` | RAZ |
| `[11:6]` | RES0 |
| `[5:2]` | RAZ |
| `[1:0]` | RES0 |

#### Bits [63:31]

Reserved, **RES0**.

#### RXfull, bit [30]

DTRRX full. Read-only view of the equivalent bit in the [EDSCR](ext-edscr.md).

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

#### TXfull, bit [29]

DTRTX full. Read-only view of the equivalent bit in the [EDSCR](ext-edscr.md).

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

#### Bits [28:19]

Reserved, **RES0**.

#### Bits [18:15]

Reserved, RAZ.

#### Bits [14:13]

Reserved, **RES0**.

#### Bit [12]

Reserved, RAZ.

#### Bits [11:6]

Reserved, **RES0**.

#### Bits [5:2]

Reserved, RAZ.

#### Bits [1:0]

Reserved, **RES0**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, MDCCSR_EL0
```

Encoding: `(op0 = 0b10, op1 = 0b011, CRn = 0b0000, CRm = 0b0001, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif Halted() && ConstrainUnpredictableBool(Unpredictable_IGNORETRAPINDEBUG) then
    X{64}(t) = MDCCSR_EL0();
elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_FGT) && MDCR_EL3().TDCC == '1' then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && MDCR_EL3().TDA == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    if MDSCR_EL1().TDCC == '1' then
        AArch64_SystemAccessTraptoEL1orEL2(0x18);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && MDCR_EL2().TDCC == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && (EffectiveTGEforEL0Traps() == '1' || MDCR_EL2().[TDE,TDA] != '00') then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_FGT) && MDCR_EL3().TDCC == '1' then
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
        X{64}(t) = MDCCSR_EL0();
    end;
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && MDCR_EL2().TDCC == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && MDCR_EL2().[TDE,TDA] != '00' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_FGT) && MDCR_EL3().TDCC == '1' then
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
        X{64}(t) = MDCCSR_EL0();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && IsFeatureImplemented(FEAT_FGT) && MDCR_EL3().TDCC == '1' then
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
        X{64}(t) = MDCCSR_EL0();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = MDCCSR_EL0();
end;
```
