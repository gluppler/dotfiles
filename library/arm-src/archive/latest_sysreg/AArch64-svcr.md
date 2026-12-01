# SVCR — Streaming Vector Control Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-svcr.html)

Allows access to the Streaming SVE mode in PSTATE.SM, and the SME storage enable in PSTATE.ZA.

### Configuration

This register is present only when FEAT_SME is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to SVCR are **UNDEFINED**.

This register is a Special-purpose register.

### Attributes

SVCR is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:2]` | RES0 |
| `[1]` | ZA |
| `[0]` | SM |

#### Bits [63:2]

Reserved, **RES0**.

#### ZA, bit [1]

Access to PSTATE.ZA, SME storage enable.

When this storage is disabled, execution of an instruction which can access it is trapped. The exception is reported using an ESR_ELx.{EC, SMTC} value of {`0x1D`, `0x3`}.

The possible values of this bit are:

| ZA | Meaning |
| --- | --- |
| 0b0 | SME ZA storage and, if implemented, ZT0 storage are invalid and not accessible.<br>This control causes execution at any Exception level of instructions that can access this storage to be trapped. |
| 0b1 | SME ZA storage and, if implemented, ZT0 storage are valid and accessible.<br>This control does not cause execution of any instructions to be trapped. |

When a write to SVCR.ZA changes the value of PSTATE.ZA from 0 to 1, all implemented bits of the storage are set to zero.

Changes to this field do not have an effect on the SVE vector and predicate registers and [FPSR](AArch64-fpsr.md).

A direct or indirect read of ZA appears to occur in program order relative to a direct write of SVCR, and to `MSR SVCRZA` and `MSR SVCRSMZA` instructions, without the need for explicit synchronization.

The reset behavior of this field is:

- On a Warm reset, PSTATE.ZA resets to '0'.

#### SM, bit [0]

Access to PSTATE.SM, Streaming SVE mode.

When the PE is in Streaming SVE mode, the Streaming SVE vector length (SVL) applies to SVE instructions, and execution at any Exception level of an instruction which is illegal in that mode is trapped. The exception is reported using an ESR_ELx.{EC, SMTC} value of {`0x1D`, `0x1`}.

When the PE is not in Streaming SVE mode, the SVE vector length (VL) applies to SVE instructions, and execution at any Exception level of an instruction which is only legal in that mode is trapped. The exception is reported using an ESR_ELx.{EC, SMTC} value of {`0x1D`, `0x2`}.

The possible values of this bit are:

| SM | Meaning |
| --- | --- |
| 0b0 | The PE is not in Streaming SVE mode. |
| 0b1 | The PE is in Streaming SVE mode. |

When a write to SVCR.SM changes the value of PSTATE.SM, the following applies:

- When changed from 0 to 1, an entry to Streaming SVE mode is performed.
- When changed from 1 to 0, an exit from Streaming SVE mode is performed.
- All implemented bits of the SVE registers Z0-Z31, P0-P15, and FFR in the new mode are set to zero.
- All bits in [FPMR](AArch64-fpmr.md) are set to zero.
- [FPSR](AArch64-fpsr.md) in the new mode is set to 0x0000_0000_0800_009f, in which all cumulative status bits are set to 1.

Changes to this field do not have an effect on SME ZA storage or, if implemented, ZT0 storage.

A direct or indirect read of SM appears to occur in program order relative to a direct write of SVCR, and to `MSR SVCRSM` and `MSR SVCRSMZA` instructions, without the need for explicit synchronization.

The reset behavior of this field is:

- On a Warm reset, PSTATE.SM resets to '0'.

## Access Instructions

SVCR is read/write and can be accessed from any Exception level.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, SVCR
```

Encoding: `(op0 = 0b11, op1 = 0b011, CRn = 0b0100, CRm = 0b0010, op2 = 0b010)`

```asl
if !(IsFeatureImplemented(FEAT_SME) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && CPTR_EL3().ESM == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    if EffectivelyAtEL0NotInHost() && CPACR_EL1().SMEN != '11' then
        AArch64_SystemAccessTraptoEL1orEL2(0x1D);
    elsif EffectivelyAtEL0InHost() && CPTR_EL2().SMEN != '11' then
        AArch64_SystemAccessTrap(EL2, 0x1D);
    elsif ELIsInHost(EL2) && CPTR_EL2().SMEN IN {'x0'} then
        AArch64_SystemAccessTrap(EL2, 0x1D);
    elsif EL2Enabled() && !ELIsInHost(EL2) && CPTR_EL2().TSM == '1' then
        AArch64_SystemAccessTrap(EL2, 0x1D);
    elsif HaveEL(EL3) && CPTR_EL3().ESM == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x1D);
        end;
    else
        X{64}(t) = SVCR();
    end;
elsif PSTATE.EL == EL1 then
    if CPACR_EL1().SMEN IN {'x0'} then
        AArch64_SystemAccessTrap(EL1, 0x1D);
    elsif EL2Enabled() && !ELIsInHost(EL2) && CPTR_EL2().TSM == '1' then
        AArch64_SystemAccessTrap(EL2, 0x1D);
    elsif ELIsInHost(EL2) && CPTR_EL2().SMEN IN {'x0'} then
        AArch64_SystemAccessTrap(EL2, 0x1D);
    elsif HaveEL(EL3) && CPTR_EL3().ESM == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x1D);
        end;
    else
        X{64}(t) = SVCR();
    end;
elsif PSTATE.EL == EL2 then
    if !ELIsInHost(EL2) && CPTR_EL2().TSM == '1' then
        AArch64_SystemAccessTrap(EL2, 0x1D);
    elsif ELIsInHost(EL2) && CPTR_EL2().SMEN IN {'x0'} then
        AArch64_SystemAccessTrap(EL2, 0x1D);
    elsif HaveEL(EL3) && CPTR_EL3().ESM == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x1D);
        end;
    else
        X{64}(t) = SVCR();
    end;
elsif PSTATE.EL == EL3 then
    if CPTR_EL3().ESM == '0' then
        AArch64_SystemAccessTrap(EL3, 0x1D);
    else
        X{64}(t) = SVCR();
    end;
end;
```

```asm
MSR SVCR, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b011, CRn = 0b0100, CRm = 0b0010, op2 = 0b010)`

```asl
if !(IsFeatureImplemented(FEAT_SME) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && CPTR_EL3().ESM == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    if EffectivelyAtEL0NotInHost() && CPACR_EL1().SMEN != '11' then
        AArch64_SystemAccessTraptoEL1orEL2(0x1D);
    elsif EffectivelyAtEL0InHost() && CPTR_EL2().SMEN != '11' then
        AArch64_SystemAccessTrap(EL2, 0x1D);
    elsif ELIsInHost(EL2) && CPTR_EL2().SMEN IN {'x0'} then
        AArch64_SystemAccessTrap(EL2, 0x1D);
    elsif EL2Enabled() && !ELIsInHost(EL2) && CPTR_EL2().TSM == '1' then
        AArch64_SystemAccessTrap(EL2, 0x1D);
    elsif HaveEL(EL3) && CPTR_EL3().ESM == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x1D);
        end;
    else
        SVCR() = X{64}(t);
    end;
elsif PSTATE.EL == EL1 then
    if CPACR_EL1().SMEN IN {'x0'} then
        AArch64_SystemAccessTrap(EL1, 0x1D);
    elsif EL2Enabled() && !ELIsInHost(EL2) && CPTR_EL2().TSM == '1' then
        AArch64_SystemAccessTrap(EL2, 0x1D);
    elsif ELIsInHost(EL2) && CPTR_EL2().SMEN IN {'x0'} then
        AArch64_SystemAccessTrap(EL2, 0x1D);
    elsif HaveEL(EL3) && CPTR_EL3().ESM == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x1D);
        end;
    else
        SVCR() = X{64}(t);
    end;
elsif PSTATE.EL == EL2 then
    if !ELIsInHost(EL2) && CPTR_EL2().TSM == '1' then
        AArch64_SystemAccessTrap(EL2, 0x1D);
    elsif ELIsInHost(EL2) && CPTR_EL2().SMEN IN {'x0'} then
        AArch64_SystemAccessTrap(EL2, 0x1D);
    elsif HaveEL(EL3) && CPTR_EL3().ESM == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x1D);
        end;
    else
        SVCR() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    if CPTR_EL3().ESM == '0' then
        AArch64_SystemAccessTrap(EL3, 0x1D);
    else
        SVCR() = X{64}(t);
    end;
end;
```

```asm
MSR SVCRSM, #<imm>
```

Encoding: `(op0 = 0b00, op1 = 0b011, CRn = 0b0100, CRm = 0b001x, op2 = 0b011)`

```asm
MSR SVCRZA, #<imm>
```

Encoding: `(op0 = 0b00, op1 = 0b011, CRn = 0b0100, CRm = 0b010x, op2 = 0b011)`

```asm
MSR SVCRSMZA, #<imm>
```

Encoding: `(op0 = 0b00, op1 = 0b011, CRn = 0b0100, CRm = 0b011x, op2 = 0b011)`
