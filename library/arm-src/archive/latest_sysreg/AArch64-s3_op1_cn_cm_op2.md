# S3_<op1>_<Cn>_<Cm>_<op2> — IMPLEMENTATION DEFINED Registers

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-s3_op1_cn_cm_op2.html)

This area of the instruction set space is reserved for **IMPLEMENTATION DEFINED** registers.

### Configuration

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to S3_\<op1\>_\<Cn\>_\<Cm\>_\<op2\> are **UNDEFINED**.

When FEAT_SYSREG128 is implemented, each register in this space is a 128-bit register that can also be accessed as a 64-bit value. If it is accessed as a 64-bit register, accesses read and write bits [63:0] and do not modify bits [127:64].

### Attributes

S3_\<op1\>_\<Cn\>_\<Cm\>_\<op2\> is a:

- 128-bit register when FEAT_SYSREG128 is implemented
- 64-bit register otherwise

## Field descriptions

### When FEAT_SYSREG128 is implemented:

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

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, S3_<op1>_C<Cn>_C<Cm>_<op2>
```

Encoding: `(op0 = 0b11, op1 = op1[2:0], CRn = 0b1x11, CRm = Cm[3:0], op2 = op2[2:0])`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif PSTATE.EL == EL0 then
    if EffectivelyAtEL0NotInHost() && SCTLR_EL1().TIDCP == '1' then
        AArch64_SystemAccessTraptoEL1orEL2(0x18);
    elsif EffectivelyAtEL0InHost() && SCTLR_EL2().TIDCP == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        AArch64_ImpDefSysRegRead(op0, op1, CRn, CRm, op2, t);
    end;
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && HCR_EL2().TIDCP == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        AArch64_ImpDefSysRegRead(op0, op1, CRn, CRm, op2, t);
    end;
elsif PSTATE.EL == EL2 then
    AArch64_ImpDefSysRegRead(op0, op1, CRn, CRm, op2, t);
elsif PSTATE.EL == EL3 then
    AArch64_ImpDefSysRegRead(op0, op1, CRn, CRm, op2, t);
end;
```

```asm
MSR S3_<op1>_C<Cn>_C<Cm>_<op2>, <Xt>
```

Encoding: `(op0 = 0b11, op1 = op1[2:0], CRn = 0b1x11, CRm = Cm[3:0], op2 = op2[2:0])`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif PSTATE.EL == EL0 then
    if EffectivelyAtEL0NotInHost() && SCTLR_EL1().TIDCP == '1' then
        AArch64_SystemAccessTraptoEL1orEL2(0x18);
    elsif EffectivelyAtEL0InHost() && SCTLR_EL2().TIDCP == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        AArch64_ImpDefSysRegWrite(op0, op1, CRn, CRm, op2, t);
    end;
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && HCR_EL2().TIDCP == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        AArch64_ImpDefSysRegWrite(op0, op1, CRn, CRm, op2, t);
    end;
elsif PSTATE.EL == EL2 then
    AArch64_ImpDefSysRegWrite(op0, op1, CRn, CRm, op2, t);
elsif PSTATE.EL == EL3 then
    AArch64_ImpDefSysRegWrite(op0, op1, CRn, CRm, op2, t);
end;
```

#### When FEAT_SYSREG128 is implemented

```asm
MRRS <Xt>, <Xt+1>, S3_<op1>_C<Cn>_C<Cm>_<op2>
```

Encoding: `(op0 = 0b11, op1 = op1[2:0], CRn = 0b1x11, CRm = Cm[3:0], op2 = op2[2:0])`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && SCR_EL3().EnIDCP128 == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    if EffectivelyAtEL0NotInHost() && SCTLR_EL1().TIDCP == '1' then
        AArch64_SystemAccessTraptoEL1orEL2(0x14);
    elsif EffectivelyAtEL0InHost() && SCTLR_EL2().TIDCP == '1' then
        AArch64_SystemAccessTrap(EL2, 0x14);
    elsif EffectivelyAtEL0NotInHost() && (!IsSCTLR2EL1Enabled() || SCTLR2_EL1().EnIDCP128 == '0') then
        AArch64_SystemAccessTraptoEL1orEL2(0x14);
    elsif EffectivelyAtEL0InHost() && (!IsSCTLR2EL2Enabled() || SCTLR2_EL2().EnIDCP128 == '0') then
        AArch64_SystemAccessTrap(EL2, 0x14);
    elsif EL2Enabled() && EffectivelyAtEL0NotInHost() && (!IsHCRXEL2Enabled() || HCRX_EL2().EnIDCP128 == '0') then
        AArch64_SystemAccessTrap(EL2, 0x14);
    elsif HaveEL(EL3) && SCR_EL3().EnIDCP128 == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x14);
        end;
    else
        AArch64_ImpDefSysRegRead128(op0, op1, CRn, CRm, op2, t, t2);
    end;
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && HCR_EL2().TIDCP == '1' then
        AArch64_SystemAccessTrap(EL2, 0x14);
    elsif EL2Enabled() && (!IsHCRXEL2Enabled() || HCRX_EL2().EnIDCP128 == '0') then
        AArch64_SystemAccessTrap(EL2, 0x14);
    elsif HaveEL(EL3) && SCR_EL3().EnIDCP128 == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x14);
        end;
    else
        AArch64_ImpDefSysRegRead128(op0, op1, CRn, CRm, op2, t, t2);
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && SCR_EL3().EnIDCP128 == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x14);
        end;
    else
        AArch64_ImpDefSysRegRead128(op0, op1, CRn, CRm, op2, t, t2);
    end;
elsif PSTATE.EL == EL3 then
    AArch64_ImpDefSysRegRead128(op0, op1, CRn, CRm, op2, t, t2);
end;
```

#### When FEAT_SYSREG128 is implemented

```asm
MSRR S3_<op1>_C<Cn>_C<Cm>_<op2>, <Xt>, <Xt+1>
```

Encoding: `(op0 = 0b11, op1 = op1[2:0], CRn = 0b1x11, CRm = Cm[3:0], op2 = op2[2:0])`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && SCR_EL3().EnIDCP128 == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    if EffectivelyAtEL0NotInHost() && SCTLR_EL1().TIDCP == '1' then
        AArch64_SystemAccessTraptoEL1orEL2(0x14);
    elsif EffectivelyAtEL0InHost() && SCTLR_EL2().TIDCP == '1' then
        AArch64_SystemAccessTrap(EL2, 0x14);
    elsif EffectivelyAtEL0NotInHost() && (!IsSCTLR2EL1Enabled() || SCTLR2_EL1().EnIDCP128 == '0') then
        AArch64_SystemAccessTraptoEL1orEL2(0x14);
    elsif EffectivelyAtEL0InHost() && (!IsSCTLR2EL2Enabled() || SCTLR2_EL2().EnIDCP128 == '0') then
        AArch64_SystemAccessTrap(EL2, 0x14);
    elsif EL2Enabled() && EffectivelyAtEL0NotInHost() && (!IsHCRXEL2Enabled() || HCRX_EL2().EnIDCP128 == '0') then
        AArch64_SystemAccessTrap(EL2, 0x14);
    elsif HaveEL(EL3) && SCR_EL3().EnIDCP128 == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x14);
        end;
    else
        AArch64_ImpDefSysRegWrite128(op0, op1, CRn, CRm, op2, t, t2);
    end;
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && HCR_EL2().TIDCP == '1' then
        AArch64_SystemAccessTrap(EL2, 0x14);
    elsif EL2Enabled() && (!IsHCRXEL2Enabled() || HCRX_EL2().EnIDCP128 == '0') then
        AArch64_SystemAccessTrap(EL2, 0x14);
    elsif HaveEL(EL3) && SCR_EL3().EnIDCP128 == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x14);
        end;
    else
        AArch64_ImpDefSysRegWrite128(op0, op1, CRn, CRm, op2, t, t2);
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && SCR_EL3().EnIDCP128 == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x14);
        end;
    else
        AArch64_ImpDefSysRegWrite128(op0, op1, CRn, CRm, op2, t, t2);
    end;
elsif PSTATE.EL == EL3 then
    AArch64_ImpDefSysRegWrite128(op0, op1, CRn, CRm, op2, t, t2);
end;
```
