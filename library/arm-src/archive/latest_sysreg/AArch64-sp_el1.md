# SP_EL1 — Stack Pointer (EL1)

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-sp_el1.html)

Holds the stack pointer associated with EL1. The value of [SPSel](AArch64-spsel.md).SP determines the current stack pointer.

### Configuration

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to SP_EL1 are **UNDEFINED**.

This register is a Special-purpose register.

### Attributes

SP_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:0]` | StackPointer |

#### StackPointer, bits [63:0]

Stack pointer.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

This accessibility information only applies to accesses using the MRS or MSR instructions.

When the value of [SPSel](AArch64-spsel.md).SP is 1, this register is also accessible at EL1 as the current stack pointer.

> When the value of [SPSel](AArch64-spsel.md).SP is 0, [SP_EL0](AArch64-sp_el0.md) is used as the current stack pointer at all Exception levels.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, SP_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0100, CRm = 0b0001, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} then
        X{64}(t) = NVMem(0x240);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    X{64}(t) = SP_EL1();
elsif PSTATE.EL == EL3 then
    X{64}(t) = SP_EL1();
end;
```

```asm
MSR SP_EL1, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0100, CRm = 0b0001, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} then
        NVMem(0x240) = X{64}(t);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    SP_EL1() = X{64}(t);
elsif PSTATE.EL == EL3 then
    SP_EL1() = X{64}(t);
end;
```
