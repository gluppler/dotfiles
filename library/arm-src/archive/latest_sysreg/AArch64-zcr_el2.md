# ZCR_EL2 — SVE Control Register (EL2)

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-zcr_el2.html)

This register controls aspects of SVE visible at Exception levels EL2, EL1, and EL0.

### Configuration

This register is present only when FEAT_SVE is implemented. Otherwise, direct accesses to ZCR_EL2 are **UNDEFINED**.

This register has no effect when EL2 is not enabled in the current Security state, or when FEAT_SME is implemented and the PE is in Streaming SVE mode.

### Attributes

ZCR_EL2 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:9]` | RES0 |
| `[8:4]` | RAZ/WI |
| `[3:0]` | LEN |

#### Bits [63:9]

Reserved, **RES0**.

#### Bits [8:4]

Reserved, RAZ/WI.

#### LEN, bits [3:0]

Requests an Effective Non-streaming SVE vector length at EL2 of (LEN+1)*128 bits. This field also defines the Effective Non-streaming SVE vector length at EL0 when the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is {1, 1}.

The Non-streaming SVE vector length can be any power of two from 128 bits to 2048 bits inclusive. An implementation can support a subset of the architecturally permitted lengths. An implementation is required to support all lengths that are powers of two, from 128 bits up to its maximum implemented Non-streaming SVE vector length.

When FEAT_SME is not implemented, or the PE is not in Streaming SVE mode, the Effective SVE vector length (VL) is equal to the Effective Non-streaming SVE vector length.

When FEAT_SME is implemented and the PE is in Streaming SVE mode, VL is equal to the Effective Streaming SVE vector length. See [SMCR_EL2](AArch64-smcr_el2.md).

For all purposes other than returning the result of a direct read of ZCR_EL2, the PE selects the Effective Non-streaming SVE vector length by performing checks in the following order:

1. If EL3 is implemented and the requested length is greater than the Effective length at EL3, then the Effective length at EL3 is used.
2. Otherwise, the Effective length is the highest supported Non-streaming SVE vector length that is less than or equal to the requested length.

An indirect read of ZCR_EL2.LEN appears to occur in program order relative to a direct write of the same register, without the need for explicit synchronization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

When the Effective value of [HCR_EL2](AArch64-hcr_el2.md).E2H is 1, without explicit synchronization, accesses from EL2 using the accessor name ZCR_EL2 or ZCR_EL1 are not guaranteed to be ordered with respect to accesses using the other accessor name.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ZCR_EL2
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0001, CRm = 0b0010, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_SVE) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && CPTR_EL3().EZ == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if !ELIsInHost(EL2) && CPTR_EL2().TZ == '1' then
        AArch64_SystemAccessTrap(EL2, 0x19);
    elsif ELIsInHost(EL2) && CPTR_EL2().ZEN IN {'x0'} then
        AArch64_SystemAccessTrap(EL2, 0x19);
    elsif HaveEL(EL3) && CPTR_EL3().EZ == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x19);
        end;
    else
        X{64}(t) = ZCR_EL2();
    end;
elsif PSTATE.EL == EL3 then
    if CPTR_EL3().EZ == '0' then
        AArch64_SystemAccessTrap(EL3, 0x19);
    else
        X{64}(t) = ZCR_EL2();
    end;
end;
```

```asm
MSR ZCR_EL2, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0001, CRm = 0b0010, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_SVE) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && CPTR_EL3().EZ == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if !ELIsInHost(EL2) && CPTR_EL2().TZ == '1' then
        AArch64_SystemAccessTrap(EL2, 0x19);
    elsif ELIsInHost(EL2) && CPTR_EL2().ZEN IN {'x0'} then
        AArch64_SystemAccessTrap(EL2, 0x19);
    elsif HaveEL(EL3) && CPTR_EL3().EZ == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x19);
        end;
    else
        ZCR_EL2() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    if CPTR_EL3().EZ == '0' then
        AArch64_SystemAccessTrap(EL3, 0x19);
    else
        ZCR_EL2() = X{64}(t);
    end;
end;
```

```asm
MRS <Xt>, ZCR_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0001, CRm = 0b0010, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_SVE) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && CPTR_EL3().EZ == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if CPACR_EL1().ZEN IN {'x0'} then
        AArch64_SystemAccessTrap(EL1, 0x19);
    elsif EL2Enabled() && !ELIsInHost(EL2) && CPTR_EL2().TZ == '1' then
        AArch64_SystemAccessTrap(EL2, 0x19);
    elsif ELIsInHost(EL2) && CPTR_EL2().ZEN IN {'x0'} then
        AArch64_SystemAccessTrap(EL2, 0x19);
    elsif HaveEL(EL3) && CPTR_EL3().EZ == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x19);
        end;
    elsif EffectiveHCR_EL2_NVx() IN {'111'} then
        X{64}(t) = NVMem(0x1E0);
    else
        X{64}(t) = ZCR_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if !ELIsInHost(EL2) && CPTR_EL2().TZ == '1' then
        AArch64_SystemAccessTrap(EL2, 0x19);
    elsif ELIsInHost(EL2) && CPTR_EL2().ZEN IN {'x0'} then
        AArch64_SystemAccessTrap(EL2, 0x19);
    elsif HaveEL(EL3) && CPTR_EL3().EZ == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x19);
        end;
    elsif ELIsInHost(EL2) then
        X{64}(t) = ZCR_EL2();
    else
        X{64}(t) = ZCR_EL1();
    end;
elsif PSTATE.EL == EL3 then
    if CPTR_EL3().EZ == '0' then
        AArch64_SystemAccessTrap(EL3, 0x19);
    else
        X{64}(t) = ZCR_EL1();
    end;
end;
```

```asm
MSR ZCR_EL1, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0001, CRm = 0b0010, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_SVE) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && CPTR_EL3().EZ == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if CPACR_EL1().ZEN IN {'x0'} then
        AArch64_SystemAccessTrap(EL1, 0x19);
    elsif EL2Enabled() && !ELIsInHost(EL2) && CPTR_EL2().TZ == '1' then
        AArch64_SystemAccessTrap(EL2, 0x19);
    elsif ELIsInHost(EL2) && CPTR_EL2().ZEN IN {'x0'} then
        AArch64_SystemAccessTrap(EL2, 0x19);
    elsif HaveEL(EL3) && CPTR_EL3().EZ == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x19);
        end;
    elsif EffectiveHCR_EL2_NVx() IN {'111'} then
        NVMem(0x1E0) = X{64}(t);
    else
        ZCR_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL2 then
    if !ELIsInHost(EL2) && CPTR_EL2().TZ == '1' then
        AArch64_SystemAccessTrap(EL2, 0x19);
    elsif ELIsInHost(EL2) && CPTR_EL2().ZEN IN {'x0'} then
        AArch64_SystemAccessTrap(EL2, 0x19);
    elsif HaveEL(EL3) && CPTR_EL3().EZ == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x19);
        end;
    elsif ELIsInHost(EL2) then
        ZCR_EL2() = X{64}(t);
    else
        ZCR_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    if CPTR_EL3().EZ == '0' then
        AArch64_SystemAccessTrap(EL3, 0x19);
    else
        ZCR_EL1() = X{64}(t);
    end;
end;
```
