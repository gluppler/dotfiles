# SP_EL0 — Stack Pointer (EL0)

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-sp_el0.html)

Holds the stack pointer associated with EL0. At higher Exception levels, this is used as the current stack pointer when the value of [SPSel](AArch64-spsel.md).SP is 0.

### Configuration

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to SP_EL0 are **UNDEFINED**.

This register is a Special-purpose register.

### Attributes

SP_EL0 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:0]` | StackPointer |

#### StackPointer, bits [63:0]

Stack pointer.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

When the value of PSTATE.SP is 0, this register is accessible at all Exception levels as the current stack pointer.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, SP_EL0
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0100, CRm = 0b0001, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if PSTATE.SP == '0' then
        Undefined();
    else
        X{64}(t) = SP_EL0();
    end;
elsif PSTATE.EL == EL2 then
    if PSTATE.SP == '0' then
        Undefined();
    else
        X{64}(t) = SP_EL0();
    end;
elsif PSTATE.EL == EL3 then
    if PSTATE.SP == '0' then
        Undefined();
    else
        X{64}(t) = SP_EL0();
    end;
end;
```

```asm
MSR SP_EL0, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0100, CRm = 0b0001, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if PSTATE.SP == '0' then
        Undefined();
    else
        SP_EL0() = X{64}(t);
    end;
elsif PSTATE.EL == EL2 then
    if PSTATE.SP == '0' then
        Undefined();
    else
        SP_EL0() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    if PSTATE.SP == '0' then
        Undefined();
    else
        SP_EL0() = X{64}(t);
    end;
end;
```
