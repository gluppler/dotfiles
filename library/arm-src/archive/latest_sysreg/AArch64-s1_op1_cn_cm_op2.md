# SYS S1_<op1>_<Cn>_<Cm>_<op2>, SYSL S1_<op1>_<Cn>_<Cm>_<op2>, SYSP S1_<op1>_<Cn>_<Cm>_<op2> — IMPLEMENTATION DEFINED System instructions

[Archive index](../README.md) · [AArch64 system instructions](AArch64-sysindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-s1_op1_cn_cm_op2.html)

This area of the System instruction encoding space is reserved for **IMPLEMENTATION DEFINED** System instructions.

### Configuration

This instruction is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to SYS S1_\<op1\>_\<Cn\>_\<Cm\>_\<op2\>, SYSL S1_\<op1\>_\<Cn\>_\<Cm\>_\<op2\>, SYSP S1_\<op1\>_\<Cn\>_\<Cm\>_\<op2\> are **UNDEFINED**.

### Attributes

SYS S1_\<op1\>_\<Cn\>_\<Cm\>_\<op2\>, SYSL S1_\<op1\>_\<Cn\>_\<Cm\>_\<op2\>, SYSP S1_\<op1\>_\<Cn\>_\<Cm\>_\<op2\> is a:

- 128-bit System instruction when FEAT_SYSINSTR128 is implemented
- 64-bit System instruction otherwise

## Field descriptions

### When FEAT_SYSINSTR128 is implemented:

| Bits | Field |
| --- | --- |
| `[127:0]` | IMPLEMENTATION DEFINED |

#### IMPLEMENTATION DEFINED, bits [127:0]

**IMPLEMENTATION DEFINED**.

### Otherwise:

| Bits | Field |
| --- | --- |
| `[63:0]` | IMPLEMENTATION DEFINED |

#### IMPLEMENTATION DEFINED, bits [63:0]

**IMPLEMENTATION DEFINED**.

## Executing SYS S1_<op1>_<Cn>_<Cm>_<op2>, SYSL S1_<op1>_<Cn>_<Cm>_<op2>, SYSP S1_<op1>_<Cn>_<Cm>_<op2>

Accesses to this instruction use the following encodings in the System instruction encoding space:

```asm
SYS #<op1>, <Cn>, <Cm>, #<op2>{, <Xt>}
```

Encoding: `(op0 = 0b01, op1 = op1[2:0], CRn = 0b1x11, CRm = Cm[3:0], op2 = op2[2:0])`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif EffectivelyAtEL0NotInHost() then
    if SCTLR_EL1().TIDCP == '1' then
        AArch64_SystemAccessTraptoEL1orEL2(0x18);
    else
        AArch64_ImpDefSysInstr(op0, op1, CRn, CRm, op2, t);
    end;
elsif EffectivelyAtEL0InHost() then
    if SCTLR_EL2().TIDCP == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        AArch64_ImpDefSysInstr(op0, op1, CRn, CRm, op2, t);
    end;
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && HCR_EL2().TIDCP == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        AArch64_ImpDefSysInstr(op0, op1, CRn, CRm, op2, t);
    end;
elsif PSTATE.EL == EL2 then
    AArch64_ImpDefSysInstr(op0, op1, CRn, CRm, op2, t);
elsif PSTATE.EL == EL3 then
    AArch64_ImpDefSysInstr(op0, op1, CRn, CRm, op2, t);
end;
```

```asm
SYSL <Xt>, #<op1>, <Cn>, <Cm>, #<op2>
```

Encoding: `(op0 = 0b01, op1 = op1[2:0], CRn = 0b1x11, CRm = Cm[3:0], op2 = op2[2:0])`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif EffectivelyAtEL0NotInHost() then
    if SCTLR_EL1().TIDCP == '1' then
        AArch64_SystemAccessTraptoEL1orEL2(0x18);
    else
        AArch64_ImpDefSysInstrWithResult(op0, op1, CRn, CRm, op2, t);
    end;
elsif EffectivelyAtEL0InHost() then
    if SCTLR_EL2().TIDCP == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        AArch64_ImpDefSysInstrWithResult(op0, op1, CRn, CRm, op2, t);
    end;
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && HCR_EL2().TIDCP == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        AArch64_ImpDefSysInstrWithResult(op0, op1, CRn, CRm, op2, t);
    end;
elsif PSTATE.EL == EL2 then
    AArch64_ImpDefSysInstrWithResult(op0, op1, CRn, CRm, op2, t);
elsif PSTATE.EL == EL3 then
    AArch64_ImpDefSysInstrWithResult(op0, op1, CRn, CRm, op2, t);
end;
```

#### When FEAT_SYSINSTR128 is implemented

```asm
SYSP #<op1>, <Cn>, <Cm>, #<op2>{, <Xt>, <Xt2>}
```

Encoding: `(op0 = 0b01, op1 = op1[2:0], CRn = 0b1x11, CRm = Cm[3:0], op2 = op2[2:0])`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif EffectivelyAtEL0NotInHost() then
    if SCTLR_EL1().TIDCP == '1' then
        AArch64_SystemAccessTraptoEL1orEL2(0x14);
    else
        AArch64_ImpDefSysInstr128(op0, op1, CRn, CRm, op2, t, t2);
    end;
elsif EffectivelyAtEL0InHost() then
    if SCTLR_EL2().TIDCP == '1' then
        AArch64_SystemAccessTrap(EL2, 0x14);
    else
        AArch64_ImpDefSysInstr128(op0, op1, CRn, CRm, op2, t, t2);
    end;
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && HCR_EL2().TIDCP == '1' then
        AArch64_SystemAccessTrap(EL2, 0x14);
    else
        AArch64_ImpDefSysInstr128(op0, op1, CRn, CRm, op2, t, t2);
    end;
elsif PSTATE.EL == EL2 then
    AArch64_ImpDefSysInstr128(op0, op1, CRn, CRm, op2, t, t2);
elsif PSTATE.EL == EL3 then
    AArch64_ImpDefSysInstr128(op0, op1, CRn, CRm, op2, t, t2);
end;
```
