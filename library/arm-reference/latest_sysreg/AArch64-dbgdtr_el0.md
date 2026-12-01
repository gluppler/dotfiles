# DBGDTR_EL0 — Debug Data Transfer Register, half-duplex

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-dbgdtr_el0.html)

Transfers 64 bits of data between the PE and an external debugger. Can transfer both ways using only a single register.

### Configuration

AArch64 System register DBGDTR_EL0 bits [63:32] are architecturally mapped to AArch32 System register [DBGDTRRXint[31:0]](AArch32-dbgdtrrxint.md) when written.

AArch64 System register DBGDTR_EL0 bits [63:32] are architecturally mapped to External register [DBGDTRRX_EL0[31:0]](ext-dbgdtrrx_el0.md) when written.

AArch64 System register DBGDTR_EL0 bits [63:32] are architecturally mapped to AArch64 System register [DBGDTRRX_EL0[31:0]](AArch64-dbgdtrrx_el0.md) when written.

AArch64 System register DBGDTR_EL0 bits [31:0] are architecturally mapped to AArch32 System register [DBGDTRTXint[31:0]](AArch32-dbgdtrtxint.md) when written.

AArch64 System register DBGDTR_EL0 bits [31:0] are architecturally mapped to External register [DBGDTRTX_EL0[31:0]](ext-dbgdtrtx_el0.md) when written.

AArch64 System register DBGDTR_EL0 bits [31:0] are architecturally mapped to AArch64 System register [DBGDTRTX_EL0[31:0]](AArch64-dbgdtrtx_el0.md) when written.

AArch64 System register DBGDTR_EL0 bits [63:32] are architecturally mapped to AArch32 System register [DBGDTRTXint[31:0]](AArch32-dbgdtrtxint.md) when read.

AArch64 System register DBGDTR_EL0 bits [63:32] are architecturally mapped to External register [DBGDTRTX_EL0[31:0]](ext-dbgdtrtx_el0.md) when read.

AArch64 System register DBGDTR_EL0 bits [63:32] are architecturally mapped to AArch64 System register [DBGDTRTX_EL0[31:0]](AArch64-dbgdtrtx_el0.md) when read.

AArch64 System register DBGDTR_EL0 bits [31:0] are architecturally mapped to AArch32 System register [DBGDTRRXint[31:0]](AArch32-dbgdtrrxint.md) when read.

AArch64 System register DBGDTR_EL0 bits [31:0] are architecturally mapped to External register [DBGDTRRX_EL0[31:0]](ext-dbgdtrrx_el0.md) when read.

AArch64 System register DBGDTR_EL0 bits [31:0] are architecturally mapped to AArch64 System register [DBGDTRRX_EL0[31:0]](AArch64-dbgdtrrx_el0.md) when read.

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to DBGDTR_EL0 are **UNDEFINED**.

### Attributes

DBGDTR_EL0 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | HighWord |
| `[31:0]` | LowWord |

#### HighWord, bits [63:32]

If TXfull is 1, then writes to this register set DTRRX to an **UNKNOWN** value. Otherwise, writes to this register set DTRRX to the value in this field. Writes to this register do not change RXfull.

Reads of this register:

- If RXfull is 1, return the last value written to DTRTX.
- If RXfull is 0, return an **UNKNOWN** value.

After the read, RXfull is cleared to 0.

#### LowWord, bits [31:0]

If TXfull is 1, then writes to this register set DTRTX to an **UNKNOWN** value. Otherwise, writes to this register set DTRTX to the value in this field and set TXfull to 1.

Reads of this register:

- If RXfull is 1, return the last value written to DTRRX.
- If RXfull is 0, return an **UNKNOWN** value.

After the read, RXfull is cleared to 0.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, DBGDTR_EL0
```

Encoding: `(op0 = 0b10, op1 = 0b011, CRn = 0b0000, CRm = 0b0100, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif Halted() then
    X{64}(t) = Read_DBGDTR_EL0{64}();
elsif PSTATE.EL == EL0 then
    if MDSCR_EL1().TDCC == '1' then
        AArch64_SystemAccessTraptoEL1orEL2(0x18);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && MDCR_EL2().TDCC == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && (EffectiveTGEforEL0Traps() == '1' || MDCR_EL2().[TDE,TDA] != '00') then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_FGT) && MDCR_EL3().TDCC == '1' then
        AArch64_SystemAccessTrap(EL3, 0x18);
    elsif HaveEL(EL3) && MDCR_EL3().TDA == '1' then
        AArch64_SystemAccessTrap(EL3, 0x18);
    else
        X{64}(t) = Read_DBGDTR_EL0{64}();
    end;
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && MDCR_EL2().TDCC == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && MDCR_EL2().[TDE,TDA] != '00' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_FGT) && MDCR_EL3().TDCC == '1' then
        AArch64_SystemAccessTrap(EL3, 0x18);
    elsif HaveEL(EL3) && MDCR_EL3().TDA == '1' then
        AArch64_SystemAccessTrap(EL3, 0x18);
    else
        X{64}(t) = Read_DBGDTR_EL0{64}();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && IsFeatureImplemented(FEAT_FGT) && MDCR_EL3().TDCC == '1' then
        AArch64_SystemAccessTrap(EL3, 0x18);
    elsif HaveEL(EL3) && MDCR_EL3().TDA == '1' then
        AArch64_SystemAccessTrap(EL3, 0x18);
    else
        X{64}(t) = Read_DBGDTR_EL0{64}();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = Read_DBGDTR_EL0{64}();
end;
```

```asm
MSR DBGDTR_EL0, <Xt>
```

Encoding: `(op0 = 0b10, op1 = 0b011, CRn = 0b0000, CRm = 0b0100, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif Halted() then
    Write_DBGDTR_EL0{64}(X{64}(t));
elsif PSTATE.EL == EL0 then
    if MDSCR_EL1().TDCC == '1' then
        AArch64_SystemAccessTraptoEL1orEL2(0x18);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && MDCR_EL2().TDCC == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && (EffectiveTGEforEL0Traps() == '1' || MDCR_EL2().[TDE,TDA] != '00') then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_FGT) && MDCR_EL3().TDCC == '1' then
        AArch64_SystemAccessTrap(EL3, 0x18);
    elsif HaveEL(EL3) && MDCR_EL3().TDA == '1' then
        AArch64_SystemAccessTrap(EL3, 0x18);
    else
        Write_DBGDTR_EL0{64}(X{64}(t));
    end;
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && MDCR_EL2().TDCC == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && MDCR_EL2().[TDE,TDA] != '00' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_FGT) && MDCR_EL3().TDCC == '1' then
        AArch64_SystemAccessTrap(EL3, 0x18);
    elsif HaveEL(EL3) && MDCR_EL3().TDA == '1' then
        AArch64_SystemAccessTrap(EL3, 0x18);
    else
        Write_DBGDTR_EL0{64}(X{64}(t));
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && IsFeatureImplemented(FEAT_FGT) && MDCR_EL3().TDCC == '1' then
        AArch64_SystemAccessTrap(EL3, 0x18);
    elsif HaveEL(EL3) && MDCR_EL3().TDA == '1' then
        AArch64_SystemAccessTrap(EL3, 0x18);
    else
        Write_DBGDTR_EL0{64}(X{64}(t));
    end;
elsif PSTATE.EL == EL3 then
    Write_DBGDTR_EL0{64}(X{64}(t));
end;
```
